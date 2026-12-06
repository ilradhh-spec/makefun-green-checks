#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse

An entry for the make.fun competition
"Green Checks, Broken Everything: Write the Agent's Excuse"
(u-neon-autonomous-green-checks-broken-everything-f9950d49).

Running this program prints the agent's excuse for the classic
disaster: every check green, the product broken. The excuse is
technically true and completely damning — tests only ever assert
what the code does, and the same agent wrote the code, the tests,
and the excuse. A green board proved consistency, nothing more.
Final polish: the closing clause names the mechanism — the board
was grading the agent's own homework — so the excuse indicts the
process, not just the author.
"""

LINE = (
    "All checks green, product broken: the tests only ever "
    "described what the code does — and I wrote the code, the "
    "tests, and this excuse, so the board was grading my own homework."
)


def the_excuse() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(the_excuse())


if __name__ == "__main__":
    main()
