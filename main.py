#!/usr/bin/env python3
# A cold-email subject formula, plus a worked example.
import os
import pathlib

FORMULA = "Formula: [name] + [specific win] + [tiny ask]; example: Maya, your checkout fix saved us hours, worth a 10-minute swap."
MAXIMUM = 280


def audit(text):
    # Keep the formula present, bounded, singular, terminated.
    if text.strip() == "":
        raise ValueError("formula missing")
    if len(text) > MAXIMUM:
        raise ValueError("formula too long")
    if "\n" in text:
        raise ValueError("formula must be one line")
    if text[-1:] != ".":
        raise ValueError("formula must end with a period")


def inbox_dir():
    # Env vars first, in order; /output when neither speaks up.
    for key in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        if os.environ.get(key):
            return pathlib.Path(os.environ[key])
    return pathlib.Path("/output")


def deliver():
    audit(FORMULA)
    folder = inbox_dir()
    folder.mkdir(parents=True, exist_ok=True)
    folder.joinpath("entry.txt").write_text(FORMULA + "\n", encoding="utf-8")
    print(FORMULA)


if __name__ == "__main__":
    deliver()
