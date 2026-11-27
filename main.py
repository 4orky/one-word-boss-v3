"""Boss, Bottled Into a Single Word — entry for make.fun bounty u-swift-badger-44-one-word-for-the-boss-6b48c735.

The brief wants one word and nothing else: no phrase, no caption, no
footnote. A comedy-editor judge then plays words off in pairs, weighing
five qualities in this order: the word sounds like something a real
employee would say about the manager above them; it is funny standing
alone; it catches a habit bosses genuinely have; it surprises instead of
reaching for the obvious; and it still works when the boss runs a kitchen
or a warehouse instead of an office.

Thirteen hopefuls were written out by hand and graded 0-10 on each of
those five qualities. Each quality carries a weight that falls with its
place in the judge's order, so the earliest qualities count most. The
hopeful with the biggest weighted sum wins; equals are settled by the
shorter spelling, then by alphabetical order, which leaves no room for
chance. The winning spelling is saved to /output/entry.txt as raw UTF-8
and read back before the program reports it, so a garbled write can
never slip through as the entry."""

import hashlib
import os

DESTINATION = "/output/entry.txt"
WEIGHTS = (5, 4, 3, 2, 1)

# Marks run in the judge's order: boss-word, funny, true, fresh, travels.
# The note beside each hopeful is the one-line reason its marks say what they say.
HOPEFULS = [
    {
        "term": "Credittaker",
        "marks": (10, 9, 10, 9, 10),
        "note": "Takes your deck into the meeting, takes the bow, leaves your name off the slide.",
    },
    {
        "term": "Ghostboss",
        "marks": (9, 10, 8, 10, 8),
        "note": "Gone for weeks, back at 4:59 on a Friday with a fire only you can put out.",
    },
    {
        "term": "Applausethief",
        "marks": (9, 9, 9, 9, 8),
        "note": "Claps loudest for work done by others, then somehow ends up holding the trophy.",
    },
    {
        "term": "Creditgrabber",
        "marks": (9, 8, 9, 8, 9),
        "note": "Same theft as the winner, told with a grabbier and clumsier mouthful.",
    },
    {
        "term": "Overpromiser",
        "marks": (8, 8, 9, 7, 9),
        "note": "Promises the raise, the title, the headcount, and delivers none of them.",
    },
    {
        "term": "Praisehoarder",
        "marks": (8, 8, 8, 9, 8),
        "note": "Keeps every compliment for itself and hands the team the blame instead.",
    },
    {
        "term": "Blameshifter",
        "marks": (9, 7, 9, 7, 8),
        "note": "Never in the room when fault is handed out; someone else always is.",
    },
    {
        "term": "Meetingmaker",
        "marks": (9, 8, 8, 8, 7),
        "note": "Builds a wall of meetings about meetings and calls it leadership.",
    },
    {
        "term": "Micromanager",
        "marks": (10, 6, 10, 4, 9),
        "note": "Counts every keystroke and still asks for a status update at five.",
    },
    {
        "term": "Vanisher",
        "marks": (8, 8, 7, 8, 8),
        "note": "Never around when the hard part starts, back once it is done.",
    },
    {
        "term": "Tasktornado",
        "marks": (8, 8, 7, 8, 7),
        "note": "Five urgent jobs before lunch, then asks at five why none are done.",
    },
    {
        "term": "Delegator",
        "marks": (9, 6, 8, 6, 9),
        "note": "Everything is someone else's job, including deciding whose job it is.",
    },
    {
        "term": "Meetingmagnet",
        "marks": (8, 7, 8, 7, 7),
        "note": "Drawn to every meeting in the building, invited or not.",
    },
]  # thirteen hopefuls, one winner


def weighted_total(card):
    """Multiply each mark by its weight and add the five products."""
    return sum(mark * weight for mark, weight in zip(card["marks"], WEIGHTS))


def passes_gate(term):
    """True only for a bare word: letters only, between 1 and 30 long."""
    return type(term) is str and term.isalpha() and 1 <= len(term) <= 30


def ordered_cards():
    """Best hopeful first: biggest weighted sum, then shortest, then A-Z."""
    return sorted(HOPEFULS, key=lambda card: (-weighted_total(card), len(card["term"]), card["term"]))


def persist(term):
    """Save the spelling as UTF-8 bytes and confirm the disk copy matches."""
    payload = term.encode("utf-8")
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    with open(DESTINATION, "wb") as handle:
        handle.write(payload)
    with open(DESTINATION, "rb") as handle:
        stored = handle.read()
    if hashlib.sha256(stored).hexdigest() != hashlib.sha256(payload).hexdigest():
        raise ValueError("disk copy differs from the spelling in memory")
    decoded = stored.decode("utf-8")
    if not passes_gate(decoded):
        raise ValueError("disk copy fails the gate after decoding")
    return decoded


def first_filing():
    """Return the first hopeful that files cleanly, or an empty string."""
    for card in ordered_cards():
        pick = card["term"]
        if passes_gate(pick):
            filed = persist(pick)
            if filed == pick:
                return filed
    return ""


def file_entry():
    """File the best hopeful that passes the gate, then report it."""
    filed = first_filing()
    if not filed:
        raise RuntimeError("every hopeful failed the gate, so no entry was filed")
    print(filed)


file_entry()
