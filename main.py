"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

Entry for the make.fun bounty
u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d.

Two candidates were built against the judge brief (instant laugh first,
then story at a glance, then the dog's fake-innocent expression, then
craft):
  A. Golden retriever in a slipped Santa hat, one paw still planted on
     the half-eaten turkey, gravy down its chest, a drumstick bone
     behind one ear, wide guilty eyes and a frozen grin, the other paw
     pointing at the cat asleep on its cushion. Caption: "THE CAT DID
     IT."
  B. Corgi in a paper crown standing on the ruined table beside a
     bitten ham, gravy paw-prints trailing to it, sausage garland round
     its neck. Caption: "IT WAS LIKE THAT WHEN I GOT HERE."
A wins: the expression is bigger, the paw-on-turkey plus pointing at
the sleeping cat tells the whole story in one glance, and the caption
lands instantly. B is the runner-up, kept on record for a later round.
Submit-turn revision (23 Dec 2026): re-checked A against the brief in
order — ruined dinner on scene, instant laugh, story at a glance,
fake-innocent grin, clean 1024x1024 craft — and kept it unchanged.

Writes the entry image (entry.jpg, shipped in this repository) to
/output/entry.png as the judged-artifact harness requires. The gate
accepts a whole PNG or JPEG of at most 1 MiB and 1024x1024 pixels;
entry.jpg is a 1024x1024 JPEG of about 355 KB. Standard library only.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        data = f.read()
    if len(data) > 1_048_576:
        print(f"entry image too large: {len(data)} bytes", file=sys.stderr)
        return 1

    with open(dst, "wb") as f:
        f.write(data)

    print(f"wrote {dst} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
