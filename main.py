"""Smoke Detector Restaurant Review: one-line entry, round 2.

Judge: comedy editor + food critic, pairwise. Funniest and most
relatable wins. Gate: one UTF-8 line, 1-180 characters, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Round 1 scored 825/1660 (50.2%, paid is top 10, paid cutoff for
one-liners ~69-70%) with:

    One star: I screamed at the charred garlic bread; he fanned
    me with a pizza menu, ordered from it for his date, called
    it homemade.                                    (131 chars)

Its flaws: the causal chain is neat but flat, there is no laugh
in the first beat, and once "ordered" appears the final word
"homemade" is already predictable, so the punch arrives spent.
Round 2 therefore needs a laugh in the opening image, then a
second turn that exposes the cook's habit or shame, closed by a
personal punch in the last words. Stock "dinner bell" and
cremated/charcoal gags were excluded up front.

Candidates (scored /50: fast laugh, detector+review voice,
vivid scene, relatability, second turn ending on the punch):

 1. "One star: he put a gym sock over me, burnt the salmon, and
    his date said the sock smelled better." (97)  38/50
    Fast, vivid, short; but one gross-out joke, no habit exposed,
    and "smelled better" is a familiar insult shape.
 2. "One star: third date, I screamed, and she calmly set the
    table--at his place, that's how she knows his salmon is
    done." (117)  37/50
    Clean rhythm, but it is the dinner-bell meme in a new coat.
 3. "One star: he stuffed me in a drawer with the takeout menus,
    burnt the salmon anyway, and told his date the screaming
    was 'just the neighbors.'" (142)  38/50
    Drawer-plus-menus shows habit; the closing lie is guessable
    and the line spends words getting to it.
 4. "One star: I screamed so long the neighbor knocked with a
    fire extinguisher; his date asked the neighbor for his
    number."  34/50
    Detector fades out; the date-flirts punch is a stock turn.
 5. "One star: he pointed at me and told his date I 'ruin every
    romantic dinner'--sir, the salmon was on fire before I said
    a word."  39/50
    Good detector sass and blame-shift, but "sir" setups like
    this are common and the scene is argued, not shown.
 6. "One star: he waved a dish towel at me for ten minutes, then
    asked his date if she liked her salmon 'well done or
    emergency?'"  35/50
    Towel-waving is the most-seen image in this premise; the
    closing menu joke does not expose anything about him.
 7. "One star: his date arrived with wine and a fire
    extinguisher; he burnt the salmon and asked which she wanted
    opened first."  36/50
    Funny prop, but the detector never speaks or acts.
 8. "One star: he apologized to me, not her--third burnt salmon
    this month, and I'm the only one he still tries to keep."
    37/50
    Personal ending, but wistful rather than a laugh, and the
    apology beat is slower than the premise allows.
 9. "One star: he took my battery out, burnt the salmon, and the
    neighbor's detector told on him through the wall--his date
    applauded it, not him."  39/50
    Betrayal-by-neighbor is fresh; two detectors plus applause
    is one mechanism too many for one line.
10. "One star: he cooked with every window open in January, I
    screamed anyway, and his date ate salmon in her coat."
    34/50
    Relatable pre-emptive ventilation, no second turn; the coat
    is a picture, not a punch.
11. "One star: he ignored my low-battery chirp for months, then
    blamed me when the salmon smoked and his date left."
    31/50
    True to detector life, but chirp-neglect is a different
    bounty and "she left" ends flat.
12. "One star: he served the salmon 'blackened,' I screamed
    through dessert, and she asked if the smoke was a course."
    35/50
    "Blackened" denial is well-worn; smoke-as-course restates
    the burn instead of revealing the cook.
13. "One star: he fanned me with her coat, burnt the salmon, and
    she walked home smelling like his cooking."  34/50
    Coat detail is specific, but the ending is a consequence,
    not a revelation, and she carries the joke instead of him.
14. "One star: five years together and she still flinches when
    I chirp; tonight he burnt her toast at 7 p.m."  33/50
    Sweet history, weak dinner disaster, punch needs decoding.
15. "One star: he hid the takeout boxes in the oven, served
    'his' pasta, and I screamed when the boxes caught fire."
    38/50
    Boxes-in-oven is a strong visual, but it is the round-1
    fake-homemade joke again with the lie exposed by fire.
16. "One star: he yanked my battery before lighting the stove,
    burnt the salmon, and she said, 'Third date--I ordered
    pizza from the driveway.'" (137)  44/50
    Near-winner: pre-emptive silencing exposes his habit, her
    driveway order exposes that she expected it. Only flaw is
    length; "before lighting the stove" is explanatory filler.
17. "One star: he yanked my battery, lit the stove, burnt
    salmon again--and she said, 'Third date. I ordered pizza
    from the driveway.'" (128)  46/50  <-- shipped

Pairwise, the finalists: 17 beats 1 because the sock line is a
single insult while 17 escalates twice (he silences the witness
in advance; she has already ordered rescue food before entering
the house). 17 beats 2 because alarm-equals-dinner is the meme
every entrant reaches for, while battery-yanking is behaviour
only this narrator can report. 17 beats 3 and 15 because their
endings (a lie, a fake-homemade reveal) can be guessed midway,
whereas "from the driveway" cannot: until the last word she
might have ordered from the table like anyone else. 17 beats 16
on rhythm alone: three clipped verbs (yanked, lit, burnt) do
the work of the longer clause, and "again" plus "Third date"
state the repeat offence twice without a wasted word.

Against the round-1 line: the laugh now starts at "yanked my
battery" (he planned to burn dinner and removed the witness
first), the second turn is hers rather than a restated lie, and
the personal punch is the final word, "driveway" -- she did not
even come inside before giving up on his cooking. It is also
shorter (128 vs 131 characters) with every clause escalating
instead of explaining.
"""

import os

LINE = (
    "One star: he yanked my battery, lit the stove, burnt "
    "salmon again\u2014and she said, 'Third date. I ordered "
    "pizza from the driveway.'"
)


def output_dir() -> str:
    """Judge's output folder, with the documented /output fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    entry_path = os.path.join(directory, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
