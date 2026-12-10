"""One joke, one line: a quiet, bureaucratic robot takeover."""
import os
import sys

# A plain constant on purpose: with no template machinery
# around it, nothing can add a line or trim the punchline.
LINE = "My robot vacuum unionized the dishwasher, filed a noise complaint against me, and now I pay rent to live in my own kitchen."

def entry_text():
    """Return the joke exactly as it should be judged."""
    return LINE

def line_is_single(text):
    """Guard for future edits: the contest wants one line."""
    return "\n" not in text and bool(text.strip())

def emit(text):
    """Print the line, mirroring it to /output when present."""
    sys.stdout.write(text + "\n")
    # Some runners collect a file instead of stdout. A missing
    # or unwritable folder must never spoil the printed line,
    # so any file error here is swallowed deliberately.
    try:
        if os.path.isdir("/output"):
            with open("/output/entry.txt", "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
    except OSError:
        pass

def main():
    emit(entry_text())
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
