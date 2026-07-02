#imports
from collections import Counter
from itertools import permutations

from calculate_roll import calculate_points

#functions
def _validate_dice(dice):
    if not isinstance(dice, (list, tuple)):
        raise TypeError("dice must be a list/tuple of ints")
    if len(dice) == 0 or len(dice) > 6:
        raise ValueError("a roll must contain between 1 and 6 dice")
    for d in dice:
        if not isinstance(d, int) or d < 1 or d > 6:
            raise ValueError(f"invalid die value: {d!r} (must be an int 1-6)")


def is_playable(dice):
    """
    Given the dice a player just rolled, return True if at least one scoring
    die or combination exists (i.e. the player has *something* they could
    keep), and False if the roll is a Zilch (no points possible at all).

    `dice` can be any number of dice from 1 to 6 (you re-roll only the dice
    you didn't keep, so this needs to work for partial rolls too).
    """
    _validate_dice(dice)
    counts = Counter(dice)

    # A single 1 or 5 always scores on its own.
    if counts[1] > 0 or counts[5] > 0:
        return True

    # Any three-of-a-kind (or better) always scores. This also covers
    # "two triples" and "four of a kind + a pair", since both contain a
    # group of 3+ of the same face.
    if any(c >= 3 for c in counts.values()):
        return True

    # The only remaining scoring shape that involves no 1s, no 5s, and no
    # triple is "three pairs" using all 6 dice, e.g. 2 2 3 3 6 6.
    if len(dice) == 6 and len(counts) == 3 and all(c == 2 for c in counts.values()):
        return True

    # Note: a straight (1-2-3-4-5-6) always contains a 1, so it's already
    # caught by the first check above.

    return False