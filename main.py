"""Santa's late delivery excuse, for the make.fun bounty.

Santa speaks at the door himself, frazzled: he was stuck in the
chimney at 2 a.m., the house cat watched the whole thing, and the
blackmail photos are already on the fridge. The excuse is late
because the witness got there first.
"""

import os

ENTRY = (
    "Sorry — I got stuck in your chimney at 2 a.m., your cat "
    "watched the whole thing, and the blackmail photos are on "
    "your fridge."
)


def main() -> None:
    # The gate counts characters, so pin the exact measured length:
    # 125 of the 140 allowed, one line, no trailing space to trim.
    assert len(ENTRY) == 125, f"entry is {len(ENTRY)} characters, want 125"
    assert ENTRY == ENTRY.strip(), "no leading or trailing space"
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.startswith("Sorry —"), "Santa apologises at the door"
    assert "stuck in your chimney at 2 a.m." in ENTRY, "the mishap"
    assert "your cat watched the whole thing" in ENTRY, "the witness"
    assert ENTRY.endswith("on your fridge."), "the sting stays last"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local run outside the grading container.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
