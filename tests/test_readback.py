"""Read-back verification: the second pass fetching its record from the
target system itself (failloud#1 — Linkrra's launch-thread critique).

Through 0.6.0 the caller handed FailLoud the record snapshot, which could
inherit the agent's own blind spot. These tests pin the read-back routes:
an HTTP(S) endpoint on the target system, a command querying it, and the
original file route — plus the rule that a fetch failure is a tool error,
never a silent pass.
"""

import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from failloud import (
    RecordSourceError,
    fetch_record,
    fetch_record_from_command,
    recheck_with_readback,
)
from failloud.cli import main

ORIGINAL = {
    "status": "done",
    "generated_at": "2026-11-14T09:00:00Z",
    "claims": [
        {"action": "email_sent", "target": "a@x.com", "evidence": {"message_id": "m1"}},
        {"action": "email_sent", "target": "b@x.com", "evidence": {"message_id": "m2"}},
        {"action": "email_sent", "target": "c@x.com", "evidence": {"message_id": "m3"}},
    ],
    "counts": {"sent": 3, "delivered": 3},
    "items": {"sent": ["a@x.com", "b@x.com", "c@x.com"],
              "delivered": ["a@x.com", "b@x.com", "c@x.com"]},
    "output": {"body": "Real deliverable body."},
}

BOUNCE_RECORD = {
    "delivered": [{"message_id": "m1"}, {"message_id": "m2"}],
    "bounced": [{"message_id": "m3", "reason": "mailbox not found"}],
    "counts": {"delivered": 2, "bounced": 1},
}


def _serve(payload, status=200):
    body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_port}/record"


# -- fetch routes --------------------------------------------------------------


def test_fetch_record_from_file(tmp_path):
    path = tmp_path / "record.json"
    path.write_text(json.dumps(BOUNCE_RECORD))
    assert fetch_record(str(path)) == BOUNCE_RECORD


def test_fetch_record_from_url():
    server, url = _serve(BOUNCE_RECORD)
    try:
        assert fetch_record(url) == BOUNCE_RECORD
    finally:
        server.shutdown()


def test_fetch_record_from_command():
    code = f"import json; print(json.dumps({BOUNCE_RECORD!r}))"
    assert fetch_record_from_command(f'{sys.executable} -c "{code}"') == BOUNCE_RECORD


# -- fetch failures are tool errors, never passes -------------------------------


def test_fetch_missing_file_is_an_error(tmp_path):
    with pytest.raises(RecordSourceError):
        fetch_record(str(tmp_path / "nope.json"))


def test_fetch_http_500_is_an_error():
    server, url = _serve(b"boom", status=500)
    try:
        with pytest.raises(RecordSourceError):
            fetch_record(url)
    finally:
        server.shutdown()


def test_fetch_non_json_url_is_an_error():
    server, url = _serve(b"<html>not json</html>")
    try:
        with pytest.raises(RecordSourceError):
            fetch_record(url)
    finally:
        server.shutdown()


def test_fetch_command_nonzero_exit_is_an_error():
    with pytest.raises(RecordSourceError):
        fetch_record_from_command(f'{sys.executable} -c "import sys; sys.exit(3)"')


def test_fetch_command_non_json_stdout_is_an_error():
    with pytest.raises(RecordSourceError):
        fetch_record_from_command(f"{sys.executable} -c \"print('hello')\"")


def test_readback_requires_exactly_one_source():
    with pytest.raises(RecordSourceError):
        recheck_with_readback(ORIGINAL)
    with pytest.raises(RecordSourceError):
        recheck_with_readback(ORIGINAL, source="x.json", command="true")


# -- the verdict itself ----------------------------------------------------------


def test_readback_url_contradicts_the_bounced_claim():
    server, url = _serve(BOUNCE_RECORD)
    try:
        result = recheck_with_readback(ORIGINAL, source=url)
    finally:
        server.shutdown()
    assert result.verdict == "CONTRADICTED"
    bounced = [c for c in result.claims if c.evidence == ["m3"]]
    assert bounced and bounced[0].status == "contradicted"


def test_readback_command_confirms_a_clean_record(tmp_path):
    record = {
        "delivered": [{"message_id": "m1"}, {"message_id": "m2"},
                      {"message_id": "m3"}],
        "counts": {"sent": 3, "delivered": 3},
    }
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record))
    code = f"import pathlib; print(pathlib.Path({str(path)!r}).read_text())"
    result = recheck_with_readback(
        ORIGINAL, command=f'{sys.executable} -c "{code}"'
    )
    assert result.verdict == "CONFIRMED"


# -- CLI --------------------------------------------------------------------------


def _write(tmp_path, name, doc):
    path = tmp_path / name
    path.write_text(json.dumps(doc))
    return str(path)


def test_cli_recheck_record_url(tmp_path, capsys):
    server, url = _serve(BOUNCE_RECORD)
    try:
        code = main(["recheck", _write(tmp_path, "out.json", ORIGINAL),
                     "--record-url", url])
    finally:
        server.shutdown()
    assert code == 1  # contradicted is not a pass
    assert "CONTRADICTED" in capsys.readouterr().out


def test_cli_recheck_two_sources_is_a_tool_error(tmp_path, capsys):
    out = _write(tmp_path, "out.json", ORIGINAL)
    record = _write(tmp_path, "record.json", BOUNCE_RECORD)
    assert main(["recheck", out, record, "--record-url", "http://x/y"]) == 2


def test_cli_recheck_no_source_is_a_tool_error(tmp_path):
    out = _write(tmp_path, "out.json", ORIGINAL)
    assert main(["recheck", out]) == 2


def test_cli_recheck_file_route_still_works(tmp_path, capsys):
    out = _write(tmp_path, "out.json", ORIGINAL)
    record = _write(tmp_path, "record.json", BOUNCE_RECORD)
    assert main(["recheck", out, record]) == 1
    assert "CONTRADICTED" in capsys.readouterr().out
