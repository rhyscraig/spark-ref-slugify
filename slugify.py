"""slugify — convert a string to a URL-safe slug.

Reference software delivery for Spark's software production line (Cohort 3).
Function generated + self-corrected by Spark inference over 2 revise cycles; the CLI
`main()` was restored by senior correction after the model regressed it (see DELIVERY.md).
"""
from __future__ import annotations

import re
import sys


def slugify(value: object) -> str:
    """Lowercase; every run of non-alphanumerics -> one hyphen; trim; '' for empty."""
    value = re.sub(r"[^a-z0-9]+", "-", str(value).lower())
    return value.strip("-")


def main() -> int:
    if len(sys.argv) > 1:
        print(slugify(sys.argv[1]))
        return 0
    print("usage: python -m slugify <text>", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
