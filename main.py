"""The washing machine, caught, explains itself.

Concept: this machine is not a thief, it is an accountant. It kept one
specific sock -- the striped left one -- as a deposit against a very
specific insult: a load of two wet bath towels, a hoodie and loose coins
that its owner labelled "delicates" without blinking. The excuse builds
its evidence first (the crammed drum, the coins rattling through the
spin) and saves the verdict for the back half of the line, where the
owner's straight face does the damage. One line, first person, petty.
"""

from pathlib import Path

# The excuse itself. Every clause earns its place: the kept sock is
# named, the owner's habit is itemised like a charge sheet, and the
# closing image -- that load, called delicates, with a straight face --
# is the punchline the whole sentence has been winding up.
EXCUSE = (
    "I kept your striped left sock because you crammed in two wet towels, "
    "a hoodie, and loose coins, then called that load 'delicates' with a "
    "straight face."
)

MAX_CHARS = 160


def entry_text() -> str:
    """Return the single line exactly as the judge should read it."""
    return EXCUSE


def check(text: str) -> None:
    """Fail loudly if the line ever breaks the brief's hard rules."""
    assert 1 <= len(text) <= MAX_CHARS, f"{len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "the excuse is one line, not a confession letter"
    assert not text.startswith('"'), "no quotation marks around the whole line"
    assert text.startswith("I kept"), "the machine speaks for itself, first person"
    assert "delicates" in text, "the grudge must name the insulted cycle"


def main() -> None:
    text = entry_text()
    check(text)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
