"""Shrimp Heads Make the Oil: one-line ramen recipe entry.

Writes the single recipe line to entry.txt inside the output directory:
$OUTPUT_DIR when the environment sets it, otherwise /output (the path
the grader reads). The line is written as UTF-8 with no trailing
newline, so the file holds exactly the recipe and nothing else.

Before anything is written the line is checked against the gate the
competition publishes -- UTF-8 text of 1 to 200 characters on one
line -- plus the stricter shape this entry promises: no carriage
return, line feed or tab anywhere, no leading or trailing padding,
and a UTF-8 round-trip that returns the identical string. After
writing, the file is read back and asserted byte-for-byte, so a
short or padded write can never slip through silently. The recipe
itself is the entry: a chicken-kombu broth, shrimp-head oil as the
aroma, shio-yuzu tare measured into the warmed bowl, noodles cooked
separately, and the shrimp, egg and scallions to finish.
"""

import os
from pathlib import Path

# The recipe, in cooking order: simmer chicken backs with kombu for a
# clean shio broth; fry the shrimp heads for their oil, so the shells
# nobody eats become the aroma; put the shio-yuzu tare and shrimp oil
# in the warmed bowl, add the hot broth, then noodles cooked
# separately so their starch never clouds the soup; finish with the
# shrimp themselves, a 6.5-minute egg and scallions. Every quantity
# is measured -- tare, oil, broth, noodle weight and time -- so the
# line can be cooked from exactly as written tonight.
RECIPE = (
    "Simmer chicken backs, kombu 90 min; fry shrimp heads 4 min for "
    "oil; 30ml shio-yuzu tare+1 tsp shrimp oil in warmed bowl, 400ml "
    "broth, 120g noodles separately 60s, shrimp, 6½-min egg, "
    "scallions."
)

EXPECTED_LENGTH = 193
MAX_LENGTH = 200
FORBIDDEN = ("\r", "\n", "\t")


def check_gate(line: str) -> bytes:
    """Validate the recipe line and return its exact UTF-8 payload."""
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"recipe is {len(line)} characters, gate is 1-{MAX_LENGTH}")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(f"recipe is {len(line)} characters, expected {EXPECTED_LENGTH}")
    for mark in FORBIDDEN:
        if mark in line:
            raise ValueError(f"recipe contains forbidden character {mark!r}")
    if line != line.strip():
        raise ValueError("recipe has leading or trailing padding")
    if not line.strip():
        raise ValueError("recipe is only white space")
    payload = line.encode("utf-8")
    if payload.decode("utf-8") != line:
        raise ValueError("recipe does not survive a UTF-8 round-trip")
    return payload


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    chosen = os.environ.get("OUTPUT_DIR", "").strip()
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    payload = check_gate(RECIPE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        raise IOError(f"read-back mismatch: wrote {len(payload)} bytes, read {len(written)}")
    if len(written.decode("utf-8")) != EXPECTED_LENGTH:
        raise IOError(f"read-back is not exactly {EXPECTED_LENGTH} characters")


if __name__ == "__main__":
    main()
