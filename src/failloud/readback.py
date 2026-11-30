"""Read-back verification: fetch the record from the target system itself.

The second pass (``recheck``) re-judges an output against a system-of-record
snapshot — but through 0.6.0 the caller had to *hand* FailLoud that snapshot.
A launch-thread reviewer (Linkrra, Nov 12, 2026; filed as failloud#1) named
the gap exactly: an output-only check can pass an agent whose result is wrong
in the target system, and a receipt check has to resolve against the target
system itself, not against what the agent says about the target system. If
the caller assembles the "record" from the agent's own reporting, the second
pass inherits the first pass's blind spot.

This module closes that gap: FailLoud fetches the record itself, from the
target system, at check time —

- an HTTP(S) URL returning JSON (a provider status/delivery endpoint, an
  internal read-back API),
- a shell-free command whose stdout is the record JSON (a ``psql`` /
  ``kubectl`` / provider-CLI query the operator already trusts), or
- a local file (an export the target system wrote — kept for parity with
  the original snapshot route).

The fetched document is then judged by :func:`failloud.recheck.recheck_output`
exactly like a hand-supplied snapshot: a claim whose evidence sits in a
failure context in the fetched record is CONTRADICTED — a failure, never a
warning. Fetch and parse problems raise :class:`RecordSourceError`; they are
tool errors (CLI exit 2), never silent passes.
"""

from __future__ import annotations

import json
import shlex
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from .models import CheckConfig, CheckResult
from .recheck import SecondPassResult, recheck_output

#: Default ceiling on a read-back fetch / command, in seconds.
DEFAULT_TIMEOUT = 15.0

#: Default ceiling on a fetched record's size, in bytes (16 MiB).
MAX_RECORD_BYTES = 16 * 1024 * 1024


class RecordSourceError(ValueError):
    """The record could not be fetched or parsed from its source."""


def _parse_record(text: str, source: str) -> Any:
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise RecordSourceError(
            f"record from {source} is not valid JSON: {exc}"
        ) from exc


def fetch_record(
    source: str,
    *,
    timeout: float = DEFAULT_TIMEOUT,
    headers: dict[str, str] | None = None,
) -> Any:
    """Fetch the system-of-record document from *source* and parse it.

    *source* is an ``http://`` / ``https://`` URL or a local file path —
    the two snapshot routes. For a command route use
    :func:`fetch_record_from_command`. Raises :class:`RecordSourceError`
    on any transport, HTTP, size, or JSON failure.
    """
    if source.startswith(("http://", "https://")):
        request = urllib.request.Request(
            source, headers={"Accept": "application/json", **(headers or {})}
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                body = response.read(MAX_RECORD_BYTES + 1)
        except (urllib.error.URLError, OSError) as exc:
            raise RecordSourceError(
                f"cannot fetch record from {source}: {exc}"
            ) from exc
        if len(body) > MAX_RECORD_BYTES:
            raise RecordSourceError(
                f"record from {source} exceeds {MAX_RECORD_BYTES} bytes"
            )
        return _parse_record(body.decode("utf-8", errors="replace"), source)
    try:
        text = Path(source).read_text(encoding="utf-8")
    except OSError as exc:
        raise RecordSourceError(f"cannot read record file {source}: {exc}") from exc
    return _parse_record(text, source)


def fetch_record_from_command(
    command: str, *, timeout: float = DEFAULT_TIMEOUT
) -> Any:
    """Run *command* (no shell) and parse its stdout as the record JSON.

    This is the database / provider-CLI route: the operator's own query
    against the target system — e.g. ``psql -tAc "SELECT …"`` shaped to
    emit JSON, or a provider CLI's ``--output json`` mode. A non-zero
    exit, a timeout, or non-JSON stdout is a :class:`RecordSourceError`.
    """
    argv = shlex.split(command)
    if not argv:
        raise RecordSourceError("record command is empty")
    try:
        completed = subprocess.run(
            argv, capture_output=True, text=True, timeout=timeout, check=False
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise RecordSourceError(f"record command failed to run: {exc}") from exc
    if completed.returncode != 0:
        detail = completed.stderr.strip()[:200]
        raise RecordSourceError(
            f"record command exited {completed.returncode}"
            + (f": {detail}" if detail else "")
        )
    if len(completed.stdout.encode("utf-8", errors="replace")) > MAX_RECORD_BYTES:
        raise RecordSourceError("record command output exceeds the size limit")
    return _parse_record(completed.stdout, f"command {argv[0]!r}")


def recheck_with_readback(
    original: Any,
    *,
    source: str | None = None,
    command: str | None = None,
    config: CheckConfig | None = None,
    first_result: CheckResult | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> SecondPassResult:
    """Second pass with the record read back from the target system.

    Exactly one of *source* (URL or file path) or *command* names where
    the record comes from; the record is fetched at call time and judged
    by :func:`failloud.recheck.recheck_output`. Fetch failures raise
    :class:`RecordSourceError` — the verdict is never guessed.
    """
    if (source is None) == (command is None):
        raise RecordSourceError("give exactly one of source= or command=")
    record = (
        fetch_record(source, timeout=timeout)
        if source is not None
        else fetch_record_from_command(command or "", timeout=timeout)
    )
    return recheck_output(
        original, record, config=config, first_result=first_result
    )
