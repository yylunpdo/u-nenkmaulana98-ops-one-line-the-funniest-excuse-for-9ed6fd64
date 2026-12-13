"""One Line: The Funniest Excuse for Being Late.

The whole entry is one deadpan sentence: a social trap, a needle,
and a man too polite to escape either. Written to
/output/entry.txt, exactly as it would be said at the door.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I joined the wrong line and got a flu shot "
    "because leaving felt ruder than the needle."
)


def main():
    # Gate from RULES.txt: UTF-8, 1 to 200 characters, not only
    # white space. One line means no newline anywhere in the file.
    assert 1 <= len(EXCUSE) <= 200
    assert EXCUSE.strip() == EXCUSE
    assert "\n" not in EXCUSE and "\r" not in EXCUSE

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)

    # Read back byte for byte: the excuse on disk is the excuse
    # above, ending on "needle." with no trailing newline after it.
    # Politeness caused the delay; it does not get the last word.
    with open(entry_path, "rb") as handle:
        assert handle.read() == EXCUSE.encode("utf-8")


if __name__ == "__main__":
    main()
