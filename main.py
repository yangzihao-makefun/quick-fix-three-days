import os

# Quick Fix, Three Days Later entry.
# The voice: cheerful agent, status-post confidence,
# reporting a three-day rewrite as if the calendar
# were a minor implementation detail. The joke is
# the gap between "quick" and the evidence, closed
# by promoting the bug instead of fixing it.
# Revision: "promoting" over "renaming" -- the bug
# got a title, which is funnier than a new label.
LINE = (
    "Status update: the quick fix is done \u2014 it just took "
    "three days, two rewrites, and promoting the bug to "
    "a feature with seniority."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
