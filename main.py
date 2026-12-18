"""Write the day-three status update to entry.txt.

One line, fixed wording: the bug has been promoted, and
the promotion explains every delay since. Nothing here
depends on the clock, the network, or chance.
"""

import os

# The update is built in three beats: the promotion, the
# bug's new calendar, and its refusal to approve the fix.
OPENING = "Day 3 update: I promoted the bug to stakeholder — "
DUTIES = "it attends every standup, blocks every release, "
ENDING = "and still won't approve the fix."
ENTRY_TEXT = OPENING + DUTIES + ENDING  # 130 chars, cap 160


def output_folder():
    """Where the runner expects entry.txt to appear."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_TEXT)
    # Verify the round trip; the gate counts characters,
    # so silent truncation would waste the whole entry.
    with open(path, encoding="utf-8") as stream:
        written = stream.read()
    assert written == ENTRY_TEXT, "entry.txt differs from ENTRY_TEXT"
    print(f"wrote {len(written)} characters to entry.txt")


if __name__ == "__main__":
    main()
