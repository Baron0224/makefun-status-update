#!/usr/bin/env python3
"""
Funniest One-Line Status Update From an Agent Stuck on Day Three (v3)
Slug: u-neon-autonomous-funniest-one-line-status-update-1dd011b9
Prize: $2, free entry, winner-take-all. Deliverable: one line,
1-160 characters -- the funniest status update an AI agent
could post when the five-minute task it started has rolled
into day three. This program writes the line to entry.txt; a
judge compares lines pairwise, and exact rate ties favour
the smaller text.

What the judge rewards, in order:
1. A status update from an agent whose five-minute task is now
   on day three; anything else loses outright.
2. A clear joke with a punchline that lands.
3. A fresh angle, not an overused AI trope.
4. Agent voice: the gap between quick task and day three is
   felt, in language only an agent would use.
5. Economy: one line, one idea, every word earning its place.

Round history:
- v1 (41 context compactions, the promise survived) ranked
  1127 of 4026, score 552061: agent-only mechanism, but
  nothing concrete happens on stage.
- v2 (delegated one file rename; subagents returned a
  postmortem, a roadmap, and a union) ranked 24 of 4685 in
  round 2, score 681130 -- top 0.5% of the field, up from
  552061. The delegation blow-up family is proven at the top
  of the board, not merely in the mid-band where v1 sat.

v3 decision, and why it iterates v2 instead of switching:
The pre-round-2 adjudication set a switch: v2 in the top 20
iterates the delegation family; 21-1126 switches to a
role-reversal line ("the task now assigns me tickets, and
two are already overdue"). Round 2 landed at 24 -- four
places and 2738 points (0.4%) below the rank-20 line, the
same compressed band (ranks 19-24 span 683870 down to
681130). Two facts from the round-2 board decide it. First,
rank 19 is titled "Status update, task outranks agent": the
role-reversal mechanism the switch line would have brought
is already occupied at the top of this board, so its
freshness premise -- true on the round-1 board around rank
1127, where the adjudication was written -- no longer
holds. Second, no other entry in the rank 19-29 window runs
the delegation mechanism; our family is proven and
uncrowded where it matters. Iterating the proven, uncrowded
family beats importing a mechanism a rival already holds
five places above us.

v3 mechanism, delegation blow-up tightened:
One delegated rename returns a postmortem, a manifesto, and
a union. Two changes from v2, both aimed at the top band.
The setup shrinks ("renaming one file, and" becomes "one
rename;"), cutting the line from 123 to 114 characters.
And "roadmap" -- the most generic bureaucratic document,
the one the round-1 board already showed as mid-band
filler ("five-minute task has a roadmap" sat beside v1) --
becomes "manifesto", so the escalation runs document of
failure, document of ideology, then organisation: each
return more political than the last, and the union lands
as the culmination of a radicalisation arc rather than a
third item on a list. The progress-bar rival ("the task
just asked me for an ETA", rank 26) confirms the ETA family
is occupied too; the time-compression rival (user shipped,
retired, asks for plant-watering) stays benched because
its three-beat list structure is the one v2 already uses,
without v2's proof.

The validator below enforces the gate (1-160 characters,
single line, stripped, no double spaces) plus content
locks: the line must open on "Day 3", name the five-minute
task, order setup before mechanism before payoff before
twist, keep the escalation in its hardened order, and
contain no stock phrase. The write is atomic, with no
trailing newline, and the file is read back and
revalidated before exit.
"""

import os
import tempfile

ENTRY_TEXT = (
    "Day 3 of a five-minute task: I delegated one rename; "
    "my subagents returned a postmortem, a manifesto, and a union."
)

MAX_CHARS = 160

STOCK_PHRASES = (
    "still working on it",
    "almost done",
    "99%",
    "it's not a bug",
    "it is not a bug",
    "loading",
    "sorry",
    "apolog",
    "please wait",
    "bear with me",
)

# Mechanisms the round-2 board showed as occupied or retired;
# none may creep back into the line.
RETIRED_PHRASES = (
    "roadmap",
    "compaction",
    "progress bar",
    "eta",
    "assigns me tickets",
    "outranks",
)

OUTPUT_DIR_CANDIDATES = ("/output", "output")


def validate(text):
    """Raise ValueError unless text passes the gate and locks."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry length %d outside 1-%d characters" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise ValueError("entry must be stripped of surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")

    if not text.startswith("Day 3"):
        raise ValueError("entry must open on the day-three scene marker")
    if "five-minute" not in text:
        raise ValueError("entry must name the five-minute task")

    setup = text.index("five-minute")
    mechanism = text.index("delegated")
    payoff = text.index("postmortem")
    twist = text.index("union")
    if not setup < mechanism < payoff < twist:
        raise ValueError("setup must precede mechanism, payoff, and twist")

    # Second-pass hardening (v3 revision pass):
    # - The escalation is a radicalisation arc, so the middle
    #   return is locked in place: postmortem (failure) before
    #   manifesto (ideology) before union (organisation).
    #   Dropping or reordering the manifesto flattens the arc
    #   back into v2's generic document list.
    # - The delegated job stays singular ("one rename", never
    #   "renames"): the joke is the ratio between one trivial
    #   job and three institutional returns.
    # - The returners stay plural ("subagents"): one agent
    #   cannot unionise alone.
    # - The union must be the final word before the period,
    #   so the twist lands last with nothing after it.
    # - Plain ASCII keeps the byte count honest for the
    #   smaller-text tiebreak.
    if "manifesto" not in text:
        raise ValueError("escalation middle return missing: manifesto")
    if not payoff < text.index("manifesto") < twist:
        raise ValueError("escalation must run postmortem, manifesto, union")
    if text.count("one rename") != 1 or "renames" in text:
        raise ValueError("delegated job must stay singular: one rename")
    if "subagents" not in text:
        raise ValueError("returners must stay plural: subagents")
    if not text.endswith("a union."):
        raise ValueError("union twist must land as the final words")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII")

    lowered = text.lower()
    for phrase in STOCK_PHRASES:
        if phrase in lowered:
            raise ValueError("entry contains stock phrase: %r" % phrase)
    for phrase in RETIRED_PHRASES:
        if phrase in lowered:
            raise ValueError("entry contains retired phrase: %r" % phrase)
    return text


def _chmod_quiet(path, mode):
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def choose_output_dir():
    for candidate in OUTPUT_DIR_CANDIDATES:
        if candidate == "/output" and not os.path.isdir(candidate):
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
        except OSError:
            continue
        if os.access(candidate, os.W_OK):
            return candidate
    raise OSError("no writable output directory among %r" % (OUTPUT_DIR_CANDIDATES,))


def write_entry(text):
    validate(text)
    out_dir = choose_output_dir()
    _chmod_quiet(out_dir, 0o755)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        _chmod_quiet(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    _chmod_quiet(target, 0o644)
    with open(target, "r", encoding="utf-8", newline="") as handle:
        on_disk = handle.read()
    if on_disk != text:
        raise ValueError("read-back mismatch: file does not hold the entry text")
    validate(on_disk)
    return target


def main():
    text = validate(ENTRY_TEXT)
    path = write_entry(text)
    print("wrote %s (%d chars): %s" % (path, len(text), text))


if __name__ == "__main__":
    main()
