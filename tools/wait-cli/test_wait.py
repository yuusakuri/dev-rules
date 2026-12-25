"""Tests for the wait CLI."""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

import wait

SCRIPT = Path(__file__).with_name("wait.py")


class WaitCliTests(unittest.TestCase):
    """Verify command completion and timeout behavior."""

    def invoke(self, timeout: float, *command: str) -> subprocess.CompletedProcess[str]:
        """Run wait.py as a child process."""
        return subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--timeout",
                str(timeout),
                "--termination-grace",
                "0.2",
                "--",
                *command,
            ],
            capture_output=True,
            check=False,
            text=True,
            timeout=5,
        )

    def test_returns_child_exit_code(self) -> None:
        result = self.invoke(2, sys.executable, "-c", "raise SystemExit(7)")

        self.assertEqual(7, result.returncode)
        self.assertEqual("", result.stderr)

    def test_times_out_and_terminates_child(self) -> None:
        result = self.invoke(0.1, sys.executable, "-c", "import time; time.sleep(10)")

        self.assertEqual(124, result.returncode)
        self.assertIn("タイムアウト", result.stderr)

    @unittest.skipIf(os.name == "nt", "Windows does not support POSIX process groups.")
    def test_timeout_terminates_descendants_that_ignore_sigterm(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            marker = Path(directory) / "survived"
            child = (
                "import pathlib, signal, sys, time; "
                "signal.signal(signal.SIGTERM, signal.SIG_IGN); "
                "time.sleep(1); pathlib.Path(sys.argv[1]).touch()"
            )
            parent = (
                "import subprocess, sys, time; "
                "subprocess.Popen([sys.executable, '-c', sys.argv[1], sys.argv[2]]); "
                "time.sleep(10)"
            )

            result = self.invoke(0.5, sys.executable, "-c", parent, child, str(marker))
            time.sleep(1.1)

            self.assertEqual(124, result.returncode)
            self.assertFalse(marker.exists())

    @unittest.skipIf(os.name == "nt", "Windows does not support POSIX process groups.")
    def test_stops_a_command_that_exited_but_is_not_reaped(self) -> None:
        # macOS raises PermissionError for such a command.
        process = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(10)"], start_new_session=True)
        killpg = os.killpg

        def raise_after_sigterm(group: int, number: int) -> None:
            if number != signal.SIGTERM:
                raise PermissionError
            killpg(group, number)

        with mock.patch.object(wait.os, "killpg", raise_after_sigterm):
            wait.stop_process(process, 2)

        self.assertEqual(-signal.SIGTERM, process.returncode)

    def test_rejects_missing_command(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--timeout", "1", "--"],
            capture_output=True,
            check=False,
            text=True,
            timeout=5,
        )

        self.assertEqual(2, result.returncode)
        self.assertIn("コマンドを指定", result.stderr)


if __name__ == "__main__":
    unittest.main()
