"""Write the funniest excuse for forgetting a birthday to /output/entry.txt.

The excuse works in three beats. First it sounds like a real,
responsible plan: the sender meant to be the first to wish happy
birthday. Then the plan escalates absurdly -- being first meant
wishing it a year early. The final clause lands the cost: that early
wish already happened, last year, so this year's silence is framed
as punctuality rather than forgetfulness. Nothing after the punchline
explains it.
"""

import os

# Beat one: a responsible-sounding plan to wish first.
_PLAN = "I wanted to be the very first to wish you happy birthday, "
# Beat two: the plan escalates to wishing a whole year early.
_ESCALATION = "so I wished it a year early. "
# Beat three: the early wish was last year's, so silence is punctuality.
_CLOSE = "You got it last year. I am not late, I am prepaid."

LINE = _PLAN + _ESCALATION + _CLOSE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
