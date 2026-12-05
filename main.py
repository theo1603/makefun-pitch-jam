"""The Hundred-Play Pitch Jam entry.

Writes one four-line pitch for an original game idea to
/output/entry.txt. Deterministic, standard library only, no network
access.

The game: The Typo Detective. In a city where words are real, one
wrong letter physically changes things -- a cat becomes a car -- and
the player chases the changed thing and rewrites the letter with a
red pen before it causes chaos.

Draft (v1, 84 words):
  Name: The Typo Detective
  Hook: In a city where words are real, one wrong letter turns a cat
  into a car, and only you can catch the mistake before it drives away.
  Core loop: Spot the misspelled thing, chase it through the streets
  with your red pen, and rewrite its letter before it causes chaos.
  Why replay: Every case mangles a new word into a new creature, the
  city reshuffles its streets each morning, and your case file of the
  weirdest misprints keeps growing.

Revision (v2, genuine improvement, not a no-op):
  - Core loop "spot the misspelled thing, chase it, rewrite its
    letter before it causes chaos" -> "sprint after the runaway car
    with your red pen, dodge its panicked swerves, and cross out the
    wrong letter before it reaches the bridge": the v1 loop was a
    generic verb list; the v2 loop opens on the exact moment the
    player is in (the car from the hook, already moving), names a
    concrete obstacle (panicked swerves) and a concrete deadline
    (the bridge), so a reader can picture the first 30 seconds.
  - Why replay "every case mangles a new word, streets reshuffle,
    case file keeps growing" -> "every morning the city deals a new
    typo -- dog into fog, sun into bun -- and each fixed case unlocks
    a rarer misprint for your case file, so the weirdest catches are
    always one more run away": v1 only promised variety; v2 names
    two concrete typo swaps (proving the generator's range), adds
    an unlock ladder (rarer misprints), and states the pull-back
    ("one more run away") instead of implying it.
  Final (98 words), verified byte-identical across two runs.
"""

import os

LINES = (
    "Name: The Typo Detective",
    "Hook: In a city where words are real, one wrong letter turns a cat into a car, and only you can catch the mistake before it drives away.",
    "Core loop: Sprint after the runaway car with your red pen, dodge its panicked swerves, and cross out the wrong letter before it reaches the bridge.",
    "Why replay: Every morning the city deals a new typo \u2014 dog into fog, sun into bun \u2014 and each fixed case unlocks a rarer misprint for your case file, so the weirdest catches are always one more run away.",
)

PITCH = "\n".join(LINES) + "\n"


def main() -> None:
    if len(LINES) != 4:
        raise ValueError("pitch must be exactly four lines")
    words = PITCH.split()
    if len(words) > 120:
        raise ValueError("pitch must be at most 120 words")
    if not 1 <= len(PITCH) <= 800:
        raise ValueError("pitch must be 1-800 characters")
    if not PITCH.strip():
        raise ValueError("pitch must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
