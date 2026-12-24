"""Validate fictional classroom records only. No identity verification."""
from pathlib import Path
import re
import sys


def issues(record):
    fields, errors = {}, []
    for token in record.split():
        key, sep, value = token.partition(":")
        if not sep or key in fields:
            errors.append("malformed or duplicate field")
        fields[key] = value
    for name, pattern in {"pid": r"[0-9]{9}", "issue": r"20[0-9]{2}",
                          "expiry": r"20[0-9]{2}", "country": r"[A-Z]{3}"}.items():
        if not re.fullmatch(pattern, fields.get(name, "")):
            errors.append(name)
    if not errors and fields["issue"] >= fields["expiry"]:
        errors.append("expiry must follow issue")
    return errors


if __name__ == "__main__":
    file = Path(sys.argv[1] if len(sys.argv)>1 else "fictional.txt")
    for i, row in enumerate(file.read_text().splitlines(), 1):
        print(i, ", ".join(issues(row)) or "valid")
