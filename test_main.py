"""Tests for the 47 Tabs, One Typo entry."""

import io
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main as entry


class TestValidateLine(unittest.TestCase):
    def test_line_is_valid(self):
        self.assertEqual(entry.validate_line(entry.LINE), entry.LINE)
        self.assertEqual(len(entry.LINE), 90)

    def test_rejects_multiline(self):
        with self.assertRaises(ValueError):
            entry.validate_line("two\nlines")

    def test_rejects_empty(self):
        with self.assertRaises(ValueError):
            entry.validate_line("")

    def test_rejects_whitespace_only(self):
        with self.assertRaises(ValueError):
            entry.validate_line("   ")

    def test_rejects_over_200_chars(self):
        with self.assertRaises(ValueError):
            entry.validate_line("x" * 201)

    def test_rejects_edge_whitespace(self):
        with self.assertRaises(ValueError):
            entry.validate_line(" padded ")


class TestWriteOutput(unittest.TestCase):
    def test_round_trip_and_mode(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = os.path.join(tmp, "out")
            with mock.patch.object(entry, "OUTPUT_DIR", out_dir):
                out_path = entry.write_output(entry.LINE)
                self.assertEqual(entry.read_back(out_path), entry.LINE)
                mode = stat.S_IMODE(os.stat(out_path).st_mode)
                self.assertEqual(mode, 0o644)

    def test_read_back_tolerates_bom_and_crlf(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "entry.txt")
            with open(path, "wb") as handle:
                handle.write(b"\xef\xbb\xbfline one\r\n")
            self.assertEqual(entry.read_back(path), "line one\n")


class TestMain(unittest.TestCase):
    def test_main_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.object(entry, "OUTPUT_DIR", tmp):
                self.assertEqual(entry.main(), 0)
                with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as handle:
                    self.assertEqual(handle.read(), entry.LINE)

    def test_main_bad_line_exits_2(self):
        with mock.patch.object(entry, "LINE", "bad\nline"):
            err = io.StringIO()
            with redirect_stderr(err):
                self.assertEqual(entry.main(), 2)
            self.assertIn("error:", err.getvalue())

    def test_script_end_to_end(self):
        proc = subprocess.run(
            [sys.executable, "main.py"],
            cwd=os.path.dirname(os.path.abspath(__file__)),
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn(entry.LINE, proc.stdout)
        self.assertEqual(proc.stderr, "")


if __name__ == "__main__":
    unittest.main()
