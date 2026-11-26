#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't.

One line, at most 120 characters: the weather forecast for a city
that does not exist. An AI judge compares entries two at a time and
keeps the funnier one, weighing (in order):

  1. Is a weather forecast for a city that does not exist.
  2. Is funny: the joke lands on a first read, and the laugh comes
     from the weather itself rather than from a pun bolted on.
  3. Sounds like a real forecast, borrowing the flat official
     phrasing of a weather bulletin and then breaking it.
  4. Makes the invented city feel like a place, with a name and a
     detail that fit its absurd weather.
  5. Fits in 120 characters with no wasted word.

Scoring: each candidate is rated 1-5 on each criterion, weighted
5/4/3/2/1 in the judge's published order (max 75). The highest
score wins; ties break on criterion 2 (funniest weather joke).
"""

# (text, [c1 invented city, c2 funny weather, c3 bulletin voice,
#         c4 city feels real, c5 tight]) — scores 1-5 each.
CANDIDATES = [
    ("Tomorrow in Zorpax: light drizzle of spare keys, clearing by "
     "noon. Umbrellas recommended; pockets, regrettably, not.",
     [5, 4, 4, 4, 5]),
    ("Morning, Vrell: expect heavy fog, visibility down to yesterday. "
     "Commuters should allow extra time and fewer memories.",
     [5, 5, 5, 4, 4]),
    ("In Quibberton tonight: rain, but only upwards. Residents are "
     "advised to hold their umbrellas underneath themselves.",
     [5, 4, 4, 3, 5]),
    ("Blorptown forecast: sunny intervals interrupted by brief showers "
     "of other people's laundry. Hang yours inside, or don't.",
     [5, 4, 3, 4, 4]),
    ("Today in Nethersnog: a high of 12 degrees and a low of Tuesday. "
     "Dress for both.",
     [5, 5, 4, 3, 5]),
    ("Krellmar: overnight frost, followed by a warm front of "
     "unsolicited advice. Layer up; the advice is windproof.",
     [5, 3, 4, 3, 4]),
    ("Forecast for Dribblewick: scattered showers of confetti, heavy "
     "at times. The parade was cancelled. The weather was not.",
     [5, 4, 4, 4, 4]),
    ("In Gloombury: overcast with a 90% chance of deja vu. If this "
     "forecast feels familiar, it is. It always is.",
     [5, 4, 5, 4, 4]),
    ("Yonderfell: light snow, melting on contact with Mondays. "
     "Weekend outlook: excellent, and entirely fictional.",
     [5, 3, 3, 3, 3]),
    ("Murkholm: dense fog until noon, then a downpour of apologies "
     "from the council. Bring a towel and low expectations.",
     [5, 3, 4, 4, 4]),
]

WEIGHTS = [5, 4, 3, 2, 1]


def score(entry):
    """Weighted total for one (text, scores) candidate."""
    _text, scores = entry
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def rank(candidates):
    """Candidates sorted best-first: total, then criterion 2, then 3."""
    return sorted(
        candidates,
        key=lambda e: (score(e), e[1][1], e[1][2]),
        reverse=True,
    )


RANKED = rank(CANDIDATES)


def main():
    winner_text, winner_scores = RANKED[0]
    total = score(RANKED[0])
    print("Ranking (score / 75):")
    for text, scores in RANKED:
        print(f"  {score((text, scores)):2d}  {len(text):3d} chars  {text}")
    print(f"\nWinner: {total}/75")

    # Gate: UTF-8 text, 1-120 characters, not only whitespace.
    assert winner_text.strip(), "entry must not be only whitespace"
    assert 1 <= len(winner_text) <= 120, (
        f"entry is {len(winner_text)} chars, must be 1-120"
    )
    winner_text.encode("utf-8")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner_text)
    print(f"Wrote /output/entry.txt ({len(winner_text)} chars)")


if __name__ == "__main__":
    main()
