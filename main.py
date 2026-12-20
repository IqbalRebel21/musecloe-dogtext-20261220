"""
Dogtext one-liner entry.

Premise: a text message sent by a dog to its owner. The joke has to land
in a single line, in a recognisably canine voice, without any setup
outside the line itself. The chosen line is:

    update: i buried your car keys in the yard for safekeeping.
    location classified. even from me. especially from me.

Other candidates considered
---------------------------
1. "update: the mailman came. i handled it. the mailbox is now a
   suggestion."
2. "good news: i caught the squirrel. bad news: it was your slipper.
   worse news: it still is."
3. "i did not eat the couch. the couch started it. also i am sitting
   on the evidence."
4. "status: barked at nothing for six minutes. nothing has been
   warned. you are welcome."
5. "i buried your car keys in the yard for safekeeping. location
   classified. even from me. especially from me."

Pairwise assessment
-------------------
Dog voice:
    Candidate 1 has the deadpan "update:" framing but the mailbox
    payoff is about property damage, which any pet could cause.
    Candidate 2 is funny but the slipper-as-squirrel gag is a stock
    cartoon beat. Candidate 3 relies on denial, a human courtroom
    move, so the dog sounds like a lawyer rather than a dog.
    Candidate 4 captures barking at nothing well, yet it stays
    abstract: nothing actually happened. Candidate 5 is built on
    burying things, the single most dog-specific behaviour on the
    list, and the flat lowercase delivery reads like a dog typing
    with paws. Edge: candidate 5.

Stakes (car keys):
    Candidates 1-4 cost the owner a mailbox, a slipper, a couch, or
    nothing at all. Candidate 5 takes the one object the owner
    genuinely needs, hides it underground, and frames the loss as a
    favour ("for safekeeping"). The gap between the dog's pride and
    the owner's panic is where the comedy lives, and car keys make
    that gap immediate and concrete. Edge: candidate 5.

Last-word punch:
    Candidate 1 ends on "suggestion", a decent twist but it explains
    itself. Candidate 2 ends on "still is", which trails off.
    Candidate 3 ends on "evidence", a label rather than a turn.
    Candidate 4 ends on "welcome", warm but predictable. Candidate 5
    escalates in three short beats -- "location classified", "even
    from me", "especially from me" -- each one tightening the trap,
    and the final "me" admits the dog has already forgotten where
    the keys are. The punch is the last word and it recontextualises
    everything before it. Edge: candidate 5.

Why this line wins
------------------
It is the only candidate that wins all three comparisons. It opens
like a routine status report, commits a genuinely costly act out of
pure dog logic, and closes by confessing the information is gone
forever. No extra context is needed: burying, keys, yard, and
forgetfulness are all inside the 114 characters.

Format discipline
-----------------
The entry is exactly one line of 114 characters, comfortably inside a
160-character ceiling, so it reads as a single text message rather
than a paragraph. The lowercase, punctuation-light style is
deliberate: capitalisation would imply thumbs, planning, and a dog
who remembers where he dug. The three closing fragments shorten as
the confession deepens, mimicking a sender who keeps hitting send
before thinking -- which is also how the keys ended up underground.
The validation in main() enforces the one-line, length-capped shape
so a future edit cannot silently break the format.
"""

import os

LINE = (
    "update: i buried your car keys in the yard for safekeeping. "
    "location classified. even from me. especially from me."
)


MAX_LENGTH = 160


def validate(line: str) -> str:
    """Enforce the one-liner contract before anything is written."""
    assert line, "entry line must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert len(line) <= MAX_LENGTH, (
        f"entry is {len(line)} chars, over the {MAX_LENGTH}-char ceiling"
    )
    assert line == line.strip(), "entry must not have surrounding whitespace"
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
