#!/usr/bin/env python3
"""Run a command and wait for it with a finite timeout."""

from __future__ import annotations

import argparse
import math
import os
import signal
import subprocess
import sys
import time
from collections.abc import Sequence


def positive_seconds(value: str) -> float:
    """Parse a positive duration in seconds."""
    try:
        seconds = float(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("秒数には正の数を指定してください。") from exc
    if not math.isfinite(seconds) or seconds <= 0:
        raise argparse.ArgumentTypeError("秒数には正の数を指定してください。")
    return seconds


def parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    result = argparse.ArgumentParser(
        description="コマンドを起動し、終了又はタイムアウトまで待ちます。"
    )
    result.add_argument(
        "--timeout",
        required=True,
        type=positive_seconds,
        metavar="秒",
        help="待機時間の上限。超過時は子プロセスを終了します。",
    )
    result.add_argument(
        "--termination-grace",
        default=5.0,
        type=positive_seconds,
        metavar="秒",
        help="タイムアウト後に終了シグナルを待つ時間（既定値: 5秒）。",
    )
    result.add_argument(
        "command",
        nargs=argparse.REMAINDER,
        help="-- の後に実行するコマンドと引数を指定します。",
    )
    return result


def stop_process(process: subprocess.Popen[bytes], grace_seconds: float) -> None:
    """Stop the command, including its descendants on POSIX systems."""
    if process.poll() is not None:
        return

    try:
        if os.name == "nt":
            process.terminate()
        else:
            os.killpg(process.pid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        # macOS raises PermissionError while the group has only exited processes that are not reaped yet.
        pass

    if os.name == "nt":
        try:
            process.wait(timeout=grace_seconds)
            return
        except subprocess.TimeoutExpired:
            pass
    else:
        deadline = time.monotonic() + grace_seconds
        while time.monotonic() < deadline:
            process.poll()
            try:
                os.killpg(process.pid, 0)
            except ProcessLookupError:
                process.wait()
                return
            except PermissionError:
                pass
            time.sleep(min(0.05, deadline - time.monotonic()))

    try:
        if os.name == "nt":
            process.kill()
        else:
            os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    except PermissionError:
        # The command is still running if it really cannot be signalled, so do not wait forever.
        process.wait(timeout=grace_seconds)
        return
    process.wait()


def exit_status(return_code: int) -> int:
    """Return shell-compatible status for normal exits and signals."""
    return return_code if return_code >= 0 else 128 + abs(return_code)


def run(arguments: Sequence[str]) -> int:
    """Run the requested command and wait for its completion."""
    options = parser().parse_args(arguments)
    command = list(options.command)
    if command and command[0] == "--":
        command.pop(0)
    if not command:
        parser().error("-- の後に実行するコマンドを指定してください。")

    try:
        process = subprocess.Popen(command, start_new_session=os.name != "nt")
    except OSError as exc:
        print(f"コマンドを起動できません: {exc}", file=sys.stderr)
        return 127

    try:
        return exit_status(process.wait(timeout=options.timeout))
    except subprocess.TimeoutExpired:
        print(
            f"タイムアウト: {options.timeout:g}秒でコマンドを終了します。",
            file=sys.stderr,
        )
        stop_process(process, options.termination_grace)
        return 124
    except KeyboardInterrupt:
        stop_process(process, options.termination_grace)
        return 130


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
