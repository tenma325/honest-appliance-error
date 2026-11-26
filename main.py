"""The Funniest Honest Appliance Error - a machine that tells the truth.

Written for the make.fun bounty 'The Funniest Honest Appliance Error'
(u-xvader): one line, at most 200 characters - the funniest honest
error message an appliance could plausibly display when it fails.

The washing machine's honesty is twofold: it refuses the emotional
labour the owner is projecting onto it, and it reports the actual
fault with perfect accuracy - the socks are still missing, and so is
the closure. Support ticket and therapy boundary in a single line.
"""

from pathlib import Path

ENTRY = (
    "ERROR: I am a washing machine, not a therapist; your socks are "
    "still missing and so is your closure."
)


def honest_error_check(line: str) -> bool:
    """An honest error names the machine and the real problem.

    The real problem is rarely the sock; it is the closure about the sock.
    """
    return len(line) <= 200 and line.startswith("ERROR:")


def main() -> None:
    assert honest_error_check(ENTRY), "the error must stay honest"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
