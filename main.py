"""47 Tabs, One Typo — make.fun entry.

Writes one funny one-line reason an AI agent gives for opening 47
browser tabs to fix a single typo, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python standard library only. Deterministic: two runs produce
byte-identical output. Writes only to the output directory given
by the environment (never beside this script).
"""

import os

JOKE = (
    "Tab 4 flagged the typo as load-bearing, so I opened 43 more "
    "tabs to confirm the sentence wouldn't collapse without it."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    assert "\n" not in text and 1 <= len(text) <= 200
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
