#!/usr/bin/env python3
"""Write a cat's one-line review of its human's life choices.

The program assembles candidate reviews from a star rating, three
observations (home, work/food, relationships) and an optional closing
turn, then scores every candidate the way the brief weighs them:
cat voice first (sleep, sun, food, territory), then coverage of the
human's career/hours/money/relationships, then a turn that lands at
the end, then economy of words. Stock cat memes are penalised.
The best line, at most 199 characters, goes to /output/entry.txt.
"""

import itertools
import os

MAX_CHARS = 199

# Each observation: (text, domains covered, cat-voice weight)
# Domains: home/money, work/hours, food, relationships.
HOME = [
    ("he rents a sun patch he never naps in", {"home", "money"}, 5),
    ("he pays monthly for a home he only sleeps in badly", {"home", "money"}, 3),
    ("he bought a bigger bed and sleeps on its cold edge", {"home", "money"}, 4),
    ("he chose a flat with no sun worth sitting in", {"home"}, 4),
    ("he keeps the warm laundry folded where I cannot lie", {"home"}, 3),
]
WORK = [
    ("works to fund my salmon", {"work", "food"}, 5),
    ("leaves the warm house daily to earn my food", {"work", "food"}, 4),
    ("traded sixteen sleeping hours for a job", {"work", "hours"}, 5),
    ("works all week and eats standing over the sink", {"work", "hours"}, 3),
    ("calls the job temporary, three years in", {"work"}, 2),
]
LOVE = [
    ("begs a stranger on an app to ignore him slower", {"love"}, 4),
    ("dates people who move me off the sofa", {"love"}, 4),
    ("apologises to a woman who left in March", {"love"}, 3),
    ("keeps dating people allergic to me", {"love"}, 4),
    ("begs strangers to text back, then naps through replies", {"love"}, 3),
]
RATINGS = ["Two stars:", "Three stars:", "Review:", "One star, plus salmon:"]
CLOSINGS = ["", "; I have taken the middle of the bed, as is law",
            "; I am the only one here who chose him"]

# Phrases a judge has read a thousand times: heavy penalty.
STOCK = ["servant", "food bowl", "zoomies", "knock", "box", "owner",
         "staff", "litter", "3am", "red dot", "cucumber"]


def candidates():
    for rating, home, work, love, closing in itertools.product(
            RATINGS, HOME, WORK, LOVE, CLOSINGS):
        line = f"{rating} {home[0]}, {work[0]}, and {love[0]}{closing}."
        yield line, home, work, love, closing


def score(line, home, work, love, closing):
    if not 1 <= len(line) <= MAX_CHARS:
        return -10_000
    domains = home[1] | work[1] | love[1]
    cat_voice = home[2] + work[2] + love[2]
    points = cat_voice * 10
    points += len(domains) * 6          # career, hours, money, love
    points += 8 if line.endswith("ignore him slower.") else 0  # turn stops the line
    points += 3 if line.startswith("Two stars:") else 0        # a review, rated
    points -= sum(25 for word in STOCK if word in line.lower())
    points -= len(line) / 6.0           # economy: a second beat must pay rent
    return points


def best_line():
    ranked = sorted(
        ((score(line, h, w, l, c), line) for line, h, w, l, c in candidates()),
        reverse=True,
    )
    return ranked[0][1]


def main():
    line = best_line()
    assert 1 <= len(line) <= MAX_CHARS and line.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"{len(line)} chars: {line}")


if __name__ == "__main__":
    main()
