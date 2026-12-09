"""Late again: the funniest one-line excuse, a free make.fun bounty entry.

The line this program writes:

    Sorry I'm late: my alarm went off right on time, I just negotiated a peace treaty with it and we agreed on forty more minutes.

The excuse admits everything except fault: the alarm performed
flawlessly, the failure was diplomatic. Forty minutes was not
oversleeping; it was the negotiated settlement, signed by both
parties, one of whom was asleep for the signing.

Writes the line to /output/entry.txt (or ./output/entry.txt outside
the grader), creating the directory when needed.
"""

import os

LINE = "Sorry I'm late: my alarm went off right on time, I just negotiated a peace treaty with it and we agreed on forty more minutes."


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {out} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
