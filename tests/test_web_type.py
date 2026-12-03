"""scripts/web/type.py: literal text keeps working, --env reads a variable and never prints it."""

import contextlib
import importlib.util
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

WEB = Path(__file__).resolve().parent.parent / "scripts" / "web"
sys.path.insert(0, str(WEB))
spec = importlib.util.spec_from_file_location("web_type", WEB / "type.py")
web_type = importlib.util.module_from_spec(spec)
spec.loader.exec_module(web_type)

SECRET = "S3cret-Pa55 w0rd!"


def run(argv, environ=None, reply=None):
    out, err = io.StringIO(), io.StringIO()
    with mock.patch.object(web_type, "call", return_value=reply or {"focused": True}) as c:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = web_type.main(["type.py", *argv], environ if environ is not None else {})
    return code, out.getvalue() + err.getvalue(), c


class TypeTool(unittest.TestCase):
    def test_literal_text_unchanged(self):
        code, out, c = run(["zoë@example.com"])
        c.assert_called_once_with("type", "zoë@example.com")
        self.assertEqual((code, out), (0, "typed: check it on the next screenshot\n"))

    def test_empty_literal_clears_field(self):
        _, _, c = run([""])
        c.assert_called_once_with("type", "")

    def test_env_types_value_and_hides_it(self):
        code, out, c = run(["--env", "PMK_LOGIN_PASSWORD"], {"PMK_LOGIN_PASSWORD": SECRET})
        c.assert_called_once_with("type", SECRET)
        self.assertEqual(code, 0)
        self.assertIn(f"typed {len(SECRET)} characters", out)
        self.assertNotIn(SECRET, out)

    def test_env_missing_or_empty_is_clear_error_without_call(self):
        for environ in ({}, {"PMK_LOGIN_PASSWORD": ""}):
            code, out, c = run(["--env", "PMK_LOGIN_PASSWORD"], environ)
            c.assert_not_called()
            self.assertEqual(code, 1)
            self.assertIn("PMK_LOGIN_PASSWORD is not set", out)

    def test_env_rejects_a_value_given_as_name(self):
        code, out, c = run(["--env", SECRET], {SECRET: "x"})
        c.assert_not_called()
        self.assertEqual(code, 1)
        self.assertNotIn(SECRET, out)

    def test_env_browser_error_never_leaks_value(self):
        _, out, _ = run(["--env", "P"], {"P": SECRET}, {"error": f"bad {SECRET}"})
        self.assertNotIn(SECRET, out)
        self.assertIn("failed", out)

    def test_env_no_focus(self):
        _, out, _ = run(["--env", "P"], {"P": SECRET}, {"focused": False})
        self.assertIn("no field has the focus", out)
        self.assertNotIn(SECRET, out)


if __name__ == "__main__":
    unittest.main()
