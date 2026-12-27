"""Smoke Detector Restaurant Review: one-line entry.

The judge is briefed as a comedy editor and food critic and weighs,
in order: (1) one line of restaurant review in the voice of a kitchen
smoke detector reacting to a dinner cooked into disaster, (2) a real
laugh fast, from the first few words, (3) a vivid picture of the
kitchen scene or ruined meal, (4) universal relatability, and
(5) crisp specificity with no filler or restated joke. The gate
accepts UTF-8 text of 1 to 180 characters in /output/entry.txt.

Drafts considered, with the flaw that killed each:

- "One star: the chicken was cremated and the chef called it dinner."
  Generic cremation joke; no detector-specific behaviour, and the
  punch is a stock word rather than a personal turn.
- "In this house I am not a smoke detector, I am the dinner bell."
  The familiar meme version of the premise; no ruined dish, no
  second turn, nothing a hundred other entries will not say.
- "I screamed, he waved a tea towel at me, and dinner was charcoal."
  Recognisable, but the towel-waving is the whole joke and the last
  word only restates that the food burnt.
- "One star: he climbed a chair to hush me with a broom while the
  garlic bread burned, then told his date 'charred' was the recipe."
  Vivid and specific, but the chair-and-broom image and the recipe
  lie compete; the line spends its words on two separate scenes.
- "One star: I screamed, he fanned me with a cookbook he'd never
  opened, then served his date charred garlic bread as 'rustic.'"
  Two stacked jokes (the unread cookbook, the rustic denial) that
  do not cause each other, so each dilutes the other.

The shipped line keeps one causal chain instead of stacked jokes:
the detector screams at a specific burnt dish, the owner fans the
detector with a pizza menu, orders from that same menu for his
date, and the final word is the lie he tells her about where the
food came from. Every image earns the next one: the charred
garlic bread explains the screaming, the menu explains both the
fanning and the rescue order, and the date explains the lie.
The review voice is set by the opening rating in the first two
words, the detector's voice by "I screamed" and "fanned me", and
the personal punch lands on the very last word, so nothing after
the laugh dilutes it. It also stays family-friendly and reads
clearly on a second pass, when the menu's double duty is the
detail that gets funnier rather than staler.
"""

import os

LINE = (
    "One star: I screamed at the charred garlic bread; he fanned "
    "me with a pizza menu, ordered from it for his date, "
    "called it homemade."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
