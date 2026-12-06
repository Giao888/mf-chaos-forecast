"""The 2027 Chaos Forecast Open -- one line, 140 characters or fewer.

The forecast is a concrete scene with a number and a thing a person
would say out loud: a $14 coffee, a tip screen suggesting 40%, and a
barista apologizing from her second job. The program writes the line
to entry.txt under the output directory the harness provides, and
refuses to write anything that breaks the 140-character gate or spans
more than one line.
"""

import os

LIMIT = 140

# The forecast, as one tight scene: the price, the tip screen, and the
# apology delivered from a second job.
LINE = (
    "In 2027 a coffee will cost $14, the tip screen will suggest 40%, "
    "and the barista will apologize from her second job."
)


def validate(line):
    """Refuse anything the gate would refuse, before writing it."""
    if not line.strip():
        raise SystemExit("refusing to write a blank entry")
    if line != line.strip():
        raise SystemExit("entry must not carry leading or trailing space")
    if len(line) > LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(line), LIMIT)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if "2027" not in line:
        raise SystemExit("entry must forecast 2027")


def describe(line):
    """One line of diagnostics for the local run: length and subject."""
    words = len(line.split())
    beats = sum(
        cue in line
        for cue in ("$14", "40%", "second job")
    )
    return "entry: %d chars, %d words, %d forecast beats, subject: 2027 chaos forecast" % (
        len(line),
        words,
        beats,
    )


def main():
    validate(LINE)
    print(describe(LINE))
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
