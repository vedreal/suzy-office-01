#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes one original one-line office joke to /output/entry.txt.

The judge compares entries two at a time, weighing in this order:
  1. really a one-line office joke about work life
  2. real laugh, sharp and surprising punchline
  3. clear on one read, no setup that needs explaining
  4. fresh, avoiding the office cliches everyone has heard
  5. tight wording, every word earning its place

Rubric weights follow that order: 5 / 4 / 3 / 2 / 1 (max 75).
"""

CANDIDATES = [
    "In standup I say 'no blockers' with the confidence of a man whose entire project is on fire.",
    "He said 'quick question' at 4:55 on a Friday, and I am still answering it on Monday.",
    "We agreed to circle back, which is office for 'let's both pretend this never happened'.",
    "I wrote 'per my last email' today, which is office for 'I already told you, read it'.",
    "Our shared drive has a folder called Final, and inside it, Final_v2, Final_FINAL, and Final_FINAL_use_this_one.",
    "I spent the first five minutes of the call on mute, nodding along to a meeting I was not actually in.",
    "The office thermostat is set by whoever complains loudest, which is why I now work in a sauna run by Dave from accounting.",
    "My calendar is so full of meetings about meetings that I had to schedule time to do the work the meetings were about.",
    "HR said we're a family here, which is why I can't take a day off without a guilt trip and a group hug.",
    "The meeting room is called Innovation, which is where good ideas go to be scheduled for next quarter.",
]

# Scores 1-5 per criterion, in the judge's order:
# (one-line office joke, laugh/punchline, clarity, freshness, tightness)
SCORES = {
    0: (5, 5, 5, 4, 5),  # standup / no blockers: real ritual, turn lands at the end
    1: (5, 4, 5, 4, 5),  # quick question on Friday: tight, true, punch in the last word
    2: (5, 4, 5, 4, 5),  # circle back: clean translation joke, lands instantly
    3: (5, 4, 5, 3, 5),  # per my last email: funny, but the phrase itself is well worn
    4: (5, 3, 4, 3, 3),  # Final_v2: relatable, but a list, not a punchline
    5: (5, 4, 5, 4, 4),  # on mute: true and visual, slightly loose in the middle
    6: (5, 4, 4, 4, 3),  # thermostat: specific and funny, runs a little long
    7: (5, 3, 4, 3, 3),  # meetings about meetings: true, but the joke is the cliche itself
    8: (5, 3, 4, 3, 4),  # we're a family: known trope, turn is only okay
    9: (5, 4, 4, 4, 4),  # Innovation room: neat irony, punch is a touch soft
}

WEIGHTS = (5, 4, 3, 2, 1)


def score(idx):
    """Weighted rubric score for candidate idx (max 75)."""
    return sum(w * s for w, s in zip(WEIGHTS, SCORES[idx]))


def rank():
    """Candidates ranked best-first; ties break to the shorter line."""
    return sorted(range(len(CANDIDATES)), key=lambda i: (-score(i), len(CANDIDATES[i])))


def show_ranking():
    for pos, idx in enumerate(rank(), 1):
        print(f"{pos:2d}. [{score(idx):2d}/75] {CANDIDATES[idx]}")


def validate(text):
    """Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, not only whitespace."""
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text.strip(), "entry must be a single line"
    text.encode("utf-8")
    return True


def main():
    show_ranking()
    winner_idx = rank()[0]
    winner = CANDIDATES[winner_idx]
    validate(winner)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner)
    print(f"\nWinner [{score(winner_idx)}/75, {len(winner)} chars]: {winner}")


if __name__ == "__main__":
    main()
