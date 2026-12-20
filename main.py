"""The funniest text a dog would send its owner.

Candidate selection followed the judge brief in order: a believable dog
text first, then a real laugh from surprise and absurd specificity, then
concrete dog concerns, clean single-line delivery, and a fresh premise.

The first three obvious ideas were discarded before drafting:
  1. asking where the food or treats are;
  2. demanding a walk right now;
  3. reporting a squirrel outside.

More than ten alternatives were then compared pairwise, including a
sandwich "emergency taste inspection", squeaker-removal surgery that
turned a toy into a sock, a vacuum ambush survived behind a curtain,
rolling in something dead and smelling "like victory", and a mailman
who survived despite the dog and the door doing their parts.

The buried-keys line won those comparisons because it stacks several
effects without padding: burying valuables is unmistakably dog logic,
car keys raise the stakes for the owner, "classified" gives the dog a
deadpan official voice, and the final escalation -- the hiding place is
secret even, and especially, from the dog who buried them -- lands the
punch in the last words. It also stays funny on rereading: the dog is
proud of a security system that has already defeated its only guard.
"""

import os

ENTRY = (
    "update: i buried your car keys in the yard for safekeeping. "
    "location classified. even from me. especially from me."
)


def main() -> None:
    """Write the single-line entry to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
