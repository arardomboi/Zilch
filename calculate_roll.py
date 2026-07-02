#imports
from typing import Counter

import check_roll

#help
"""
Zilch dice-scoring helpers.

Scoring summary used below:
    - single 1                          = 100
    - single 5                          = 50
    - three 1's                         = 1000   (exception to "number x 100")
    - three of any other number N       = N x 100
    - four of a kind                    = triple score x 2
    - five of a kind                    = four-of-a-kind score x 2
    - six of a kind                     = five-of-a-kind score x 2  (extrapolated;
      the article doesn't cover 6-of-a-kind explicitly, but this follows the
      stated doubling pattern)
    - four of a kind + a pair (6 dice)  = 500
    - three pairs (6 dice)              = 500
    - two triples (6 dice)              = 1000
    - a straight, 1-2-3-4-5-6           = 2000

A "roll" is represented as a list of ints, e.g. [1, 2, 2, 5, 5, 6].
"""

#functions
def calculate_points(kept_dice):
    """
    Given the dice a player has chosen to set aside as their score, return
    the number of points they're worth.

    Dice that don't contribute to any scoring combo (e.g. a lone 3, or a
    pair of 4's) are simply worth 0 -- they don't raise an error, they just
    don't add anything. This matches examples like 2-2-2-1-3-5 = 350, where
    the 3 is "worth nothing on its own" but doesn't invalidate the rest.

    When more than one valid interpretation exists (e.g. four 2's plus a
    pair of 3's can be scored as "500 for quad+pair" OR as separate groups),
    this returns the highest-scoring interpretation, matching the rule that
    lets a player choose the better option.
    """
    check_roll._validate_dice(kept_dice)
    counts = Counter(kept_dice)
    n = len(kept_dice)

    candidates = []

    # --- Special whole-set combos (only possible with exactly 6 dice) ---
    if n == 6:
        if sorted(kept_dice) == [1, 2, 3, 4, 5, 6]:
            candidates.append(2000)  # straight

        if len(counts) == 3 and all(c == 2 for c in counts.values()):
            candidates.append(500)  # three pairs

        if len(counts) == 2 and sorted(counts.values()) == [2, 4]:
            candidates.append(500)  # four of a kind + a pair

        if len(counts) == 2 and sorted(counts.values()) == [3, 3]:
            candidates.append(1000)  # two triples

    # --- Generic per-face scoring ---
    # For each face, decide its score based on how many of it we have.
    # If every face's dice are fully accounted for (no leftover dice that
    # can't score), this generic total is itself a valid candidate.
    generic_total = 0

    for face, c in counts.items():
        if c >= 3:
            base = 1000 if face == 1 else face * 100
            base *= 2 ** (c - 3)  # each die beyond the triple doubles it
            generic_total += base
        elif face in (1, 5):
            # 1's and 5's always score individually even without a triple.
            generic_total += c * (100 if face == 1 else 50)
        # else: a pair/single of anything else scores 0 and is skipped.

    candidates.append(generic_total)

    return max(candidates)