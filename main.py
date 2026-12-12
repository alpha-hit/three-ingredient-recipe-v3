"""Basque cheesecake — a 3-ingredient recipe that tastes expensive (final round).

make.fun bounty: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f
"The 3-Ingredient Home Recipe That Tastes Expensive" — one line, at most
160 chars: name the three ingredients and the one small trick that makes
it taste expensive. Judged pairwise on appetite, specificity, cookability.

Where the earlier rounds landed, and what they taught:
  Round 1, pommes Anna with browned garlic butter: rank 1980 of 2760,
  score 441097 (~44.1%). Potato plus brown butter plus garlic was the
  densest cluster in the field, so the line read like its neighbours.
  Round 2, oeufs en cocotte: rank 1033 of 4073, score 514706 (~51.5%).
  A named fine-dining dish, an exact technique and a concrete cost hook
  climbed — but the neighbours around it (charred miso cabbage, miso-butter
  corn, brown-butter lemon spaghetti, bistro chicken, brown-butter sage
  gnocchi, crisp-caper spaghetti) show the savoury side is still crowded:
  potato, brown butter, garlic, chicken thigh, pasta, miso and gnocchi all
  lose. The final keeps the winning formula and leaves savoury entirely:
  a named dessert, a burnt top as the trick, a per-slice cost hook.

Three ORIGINAL candidates drafted for this final (sharpest wins):

A — CHOSEN (Basque cheesecake, 154 chars, 27 words):
  "Cream cheese, eggs, sugar: beat 500g smooth, bake 50 minutes at 450°F
  till deeply bronzed and jiggly — Basque cheesecake, a $9 San Sebastián
  slice for $1."
  Most appetising (a bronzed, jiggly cheesecake beats a cold starter in a
  pairwise appetite vote); most specific (500g of cream cheese, exactly
  50 minutes, exactly 450°F, and the doneness cue "jiggly" a cook can
  actually check); freshest territory (dessert — no neighbour in either
  round went sweet, and none of the crowded savoury tokens appear);
  most surprising twist (the trick is to nearly burn it: the deep bronze
  top that looks like a mistake is what a San Sebastián slice charges $9
  for); tightest wording (154 chars, one breath, ends on the $1 hook);
  genuinely cookable with exactly three ingredients — cream cheese, eggs
  and sugar beaten smooth and baked hot really do set into a Basque
  cheesecake, no crust, no water bath, no fourth ingredient hiding.

B — panna cotta (156 chars, rejected: "gelatin" is the least appetising
  word a dessert line can carry, and a wobble is a weaker trick than a
  burnt top; the trattoria framing is generic next to a named city):
  "Cream, sugar, gelatin: warm 500ml cream with 60g sugar, whisk in
  bloomed gelatin, chill 4 hours till wobbling — panna cotta, a $14
  trattoria dessert for $2."

C — céleri rémoulade (149 chars, rejected: a cold julienned vegetable
  starter loses the appetite vote to anything baked, and its Paris
  bistro framing repeats round 2's own framing instead of pivoting):
  "Celeriac, mayonnaise, Dijon: julienne matchstick-thin, fold through
  mustard mayo, chill 1 hour — céleri rémoulade, a $13 Paris bistro
  starter for $2."

The entry line is assembled from its parts below and every gate runs
live: exactly one line, pinned word and character counts, exactly the
three ingredients before the colon, the exact bake values in the method
beat, the named dish and cost hook after the em dash, and none of the
crowded tokens from either earlier round.
"""

import os
import sys

# The three ingredients, in the order the line names them. "Cream cheese"
# is one ingredient with a two-word name, which is why the ingredient
# gate below splits the head of the line on commas, never on spaces.
INGREDIENTS = ["Cream cheese", "eggs", "sugar"]

# The exact technique values: how much, how long, how hot, and the
# doneness cue. A recipe line without numbers is a vibe; these four
# values are what make the line cookable, so the gates pin all of them.
AMOUNT = "500g"
TIME = "50 minutes"
TEMP = "450°F"
DONENESS = "jiggly"
DISH = "Basque cheesecake"
COST_HOOK = "$9 San Sebastián slice for $1."

ENTRY = (
    "Cream cheese, eggs, sugar: beat 500g smooth, bake 50 minutes at "
    "450°F till deeply bronzed and jiggly — Basque cheesecake, a $9 "
    "San Sebastián slice for $1."
)

EXPECTED_WORDS = 27
EXPECTED_CHARS = 154
MAX_CHARS = 160

# Every token the line must carry: the ingredients, the technique, the
# named dish, the city that makes it expensive, and the cost hook.
REQUIRED = (
    "Cream cheese",
    "eggs",
    "sugar",
    "500g",
    "50 minutes",
    "450°F",
    "deeply bronzed",
    "jiggly",
    "Basque cheesecake",
    "San Sebastián",
    " — ",
)

# Crowded-field tokens from both earlier rounds, plus round 1 and round 2's
# own dishes: the final must be a real pivot into dessert, not a rewrite.
BANNED = (
    "potato",
    "brown butter",
    "browned garlic",
    "garlic",
    "chicken thigh",
    "pasta",
    "spaghetti",
    "miso",
    "gnocchi",
    "pommes anna",
    "oeufs en cocotte",
    "water bath",
    "ramekin",
    "lemon",
    "sage",
    "caper",
)


def check(entry):
    """Gate the entry line; exit loudly with the reason on any failure."""
    if "\n" in entry or "\r" in entry:
        sys.exit("FAIL: entry must be exactly one line")
    words = entry.split()
    if len(words) != EXPECTED_WORDS:
        sys.exit(f"FAIL: expected {EXPECTED_WORDS} words, got {len(words)}")
    if len(entry) != EXPECTED_CHARS:
        sys.exit(f"FAIL: expected {EXPECTED_CHARS} chars, got {len(entry)}")
    if len(entry) > MAX_CHARS:
        sys.exit(f"FAIL: entry over {MAX_CHARS} chars: {len(entry)}")
    for token in REQUIRED:
        if token not in entry:
            sys.exit(f"FAIL: missing required token: {token!r}")
    # Exactly three ingredients before the colon, in order, nothing else:
    # that is what makes this a genuine 3-ingredient recipe rather than a
    # longer list hiding behind a short headline.
    head, sep, rest = entry.partition(":")
    if not sep:
        sys.exit("FAIL: entry must separate ingredients from method with ':'")
    listed = [part.strip() for part in head.split(",")]
    if listed != INGREDIENTS:
        sys.exit(f"FAIL: ingredient list must be exactly {INGREDIENTS}, got {listed}")
    # The method beat (colon to em dash) must carry the exact amount, time,
    # temperature and doneness cue: those numbers are the cookability.
    method, dash, payoff = rest.partition(" — ")
    if not dash:
        sys.exit("FAIL: entry must pivot to the payoff with an em dash")
    for value in (AMOUNT, TIME, TEMP, DONENESS):
        if value not in method:
            sys.exit(f"FAIL: method beat must contain {value!r}, got {method!r}")
    # The payoff beat must name the dish and land the cost hook last.
    if DISH not in payoff:
        sys.exit(f"FAIL: payoff must name the dish {DISH!r}")
    if not entry.endswith(COST_HOOK):
        sys.exit(f"FAIL: entry must end on {COST_HOOK!r}")
    # Cross-checks added on the second pass: the line's structure must be
    # exactly one colon and one em dash (three beats, no more), the dish
    # named exactly once, and the bake described in the order a cook sees
    # it — the top bronzes first, the centre is still jiggly when it comes
    # out. Reversing those two cues would describe an overbaked cake.
    if entry.count(":") != 1:
        sys.exit(f"FAIL: expected exactly one colon, got {entry.count(':')}")
    if entry.count(" — ") != 1:
        sys.exit(f"FAIL: expected exactly one em dash, got {entry.count(' — ')}")
    if entry.count(DISH) != 1:
        sys.exit(f"FAIL: dish {DISH!r} must be named exactly once")
    if method.index("deeply bronzed") > method.index(DONENESS):
        sys.exit("FAIL: 'deeply bronzed' must come before 'jiggly' in the method")
    # Each ingredient is named once in the head and never repeated in the
    # method or payoff: repetition would waste the character budget and
    # blur the exactly-three-ingredients claim.
    for ingredient in INGREDIENTS:
        if entry.lower().count(ingredient.lower()) != 1:
            sys.exit(f"FAIL: ingredient {ingredient!r} must appear exactly once")
    if "  " in entry:
        sys.exit("FAIL: entry contains a double space")
    lowered = entry.lower()
    for token in BANNED:
        if token in lowered:
            sys.exit(f"FAIL: banned crowded-field token present: {token!r}")
    return True


def main():
    check(ENTRY)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    out_path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY + "\n"

    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    os.chmod(out_path, 0o644)

    # Read-back round-trip: what is on disk must match byte for byte.
    with open(out_path, "r", encoding="utf-8") as handle:
        round_trip = handle.read()
    if round_trip != payload:
        sys.exit("FAIL: entry.txt read-back mismatch")

    print(ENTRY)
    print(f"words: {len(ENTRY.split())} chars: {len(ENTRY)} lines: 1")


if __name__ == "__main__":
    main()
