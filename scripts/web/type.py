"""Replaces the focused field's content in the mobile browser: tap the field first.
The text is inserted as is, so accents and symbols survive. "" empties the field.
Usage: python3 scripts/web/type.py "text"
       python3 scripts/web/type.py --env NAME
With --env the text is read from the environment variable NAME by this script, so a secret never
appears in the command line (no shell expansion needed). Its value is never printed."""

import os
import re
import sys

from browser import call

NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def main(argv, environ=None):
    environ = os.environ if environ is None else environ
    secret = False
    if len(argv) == 3 and argv[1] == "--env":
        name = argv[2]
        if not NAME_RE.fullmatch(name):
            print("failed: --env takes a variable NAME (letters, digits, underscore), not a value")
            return 1
        if name not in environ or environ[name] == "":
            print(f"failed: environment variable {name} is not set or empty")
            return 1
        text, secret = environ[name], True
    elif len(argv) == 2:
        text = argv[1]
    else:
        print('usage: type.py "text"  |  type.py --env NAME')
        return 1
    r = call("type", text)
    if r.get("error"):
        msg = str(r["error"])
        if secret:
            msg = msg.replace(text, "[hidden]")
        print("failed: " + msg)
    elif not r.get("focused"):
        print("failed: no field has the focus, tap the field first")
    elif secret:
        print(f"typed {len(text)} characters from {argv[2]}: check it on the next screenshot")
    else:
        print("typed: check it on the next screenshot")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
