"""Write the one-line recipe entry for the make.fun bounty.

Three ordinary ingredients, one small trick: torn mushrooms seared
undisturbed until mahogany, then basted in miso butter.
"""

import os

ENTRY = (
    "Button mushrooms, white miso, butter: tear 300g, sear undisturbed "
    "4 minutes till mahogany, baste 60 seconds in miso butter "
    "\u2014 steakhouse depth, no steak."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    # The gate reads exactly one line of 1-160 characters.
    print(f"{len(ENTRY)} characters -> {path}")


if __name__ == "__main__":
    main()
