#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to entry.txt.

make.fun bounty: u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010
Runs with no arguments, exits 0, and is fully deterministic.
"""

import os

EXCUSE = (
    "My GPS rerouted me through a parade, a road closure, and one very slow "
    "duck crossing \u2014 the duck sends its regards."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
