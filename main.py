"""Empty Mug, 3 PM: One Text, 160 Characters.

Candidate lines drafted and sparred internally (specific, concrete,
one sharp image, surprising turn, instantly recognizable 3 p.m. slump):

1. "3pm. Mug empty. I have licked the coffee ring and now I am
   negotiating with the kettle like it owes me rent."
   Vivid, but the kettle negotiation is a second joke competing
   with the first.
2. "It's 3 p.m. My mug is empty, my brain has left the meeting,
   and I'm Googling whether staring at it counts as a refill."
   Relatable, but Googling is the expected move and it sprawls.
3. "3:00 PM: mug empty, deadline alive, and I just whispered
   'you were supposed to save me' to a teaspoon."
   Sweet personification; the teaspoon never pays off.
4. "My mug ran dry at 3pm, so I refilled it with hot water and
   called it 'decaf' to keep the lie going."
   Strong self-deception gag; needs a scene around it to land.
5. "3pm, empty mug. I carried it to the kitchen like a tiny bucket
   brigade and came back with someone else's oat latte. No regrets."
   Funny theft, but it makes the narrator the villain, not the
   slump the victim.
6. "It's 3pm and my mug is empty, so I'm sipping hot water from
   it with both hands like it's soup at a very sad bistro."
   Sharp image, gentle rather than laugh-out-loud.

Winner: candidate 4 rebuilt inside a live meeting. The empty mug,
the meeting that will not die, the hot-water refill rebranded as
decaf, and the confident nod of someone with no answers left.
Specific, visual, and every clause escalates the lie.
"""

import os

LINE = (
    "3 p.m. Mug empty, meeting immortal. "
    "I refilled it with hot water, called it decaf, "
    "and nodded like I still had answers."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
