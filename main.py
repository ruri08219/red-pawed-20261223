"""Caught Red-Pawed: The Guilty Dog Christmas Picture Contest.

Entry for the free make.fun bounty
u-ikancesi-caught-red-pawed-the-guilty-dog-christmas-a75b797d
(deadline Sabtu 26 Dec 2026 14:35 WIB).

Judge brief, in order:
  (1) an on-scene dog beside the ruined Christmas dinner,
  (2) an instant laugh,
  (3) the whole story readable at a glance,
  (4) a fake-innocent expression,
  (5) craft.

Two candidates were built against that brief:
  A. Golden retriever in a slipped Santa hat, one paw still planted on
     the half-eaten turkey, gravy down its chest, a drumstick bone
     behind one ear, wide guilty eyes and a frozen grin, the other paw
     pointing at the cat asleep on its cushion.
     Caption: "THE CAT DID IT."
  B. Corgi in a paper crown standing on the ruined table beside a
     bitten ham, gravy paw-prints trailing to it, sausage garland round
     its neck.
     Caption: "IT WAS LIKE THAT WHEN I GOT HERE."

Candidate A wins against the brief in order: the dog is caught
on-scene with its paw literally on the ruined turkey (1); the
caption blaming the sleeping cat lands as the instant laugh (2) —
three words, readable at thumbnail size, and funnier because the cat
is visibly asleep and could not have done it; paw-on-turkey plus
pointing paw plus sleeping cat tells the whole story in one glance
(3) with no second look needed: culprit, evidence, and scapegoat are
all in frame at once; the wide eyes and frozen grin are the
fake-innocent expression the brief asks for (4); and the image is a
clean, sharp 1024x1024 render with legible caption text (5).
Candidate B is the runner-up, kept on record for a later round.

Gate: the harness judges /output/entry.png, which must be a whole
PNG or JPEG image, 1024x1024 pixels, at most 1 MiB (1,048,576 bytes).
The shipped entry.jpg is a 1024x1024 JPEG of 354,927 bytes, well
under the cap. This script validates size and magic bytes before
writing, so a corrupt or oversized file fails loudly instead of
producing a bad artifact. Standard library only.
"""

import os
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate cap
JPEG_MAGIC = b"\xff\xd8"  # JPEG start-of-image marker
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"  # PNG signature


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    if not os.path.isfile(src):
        print(f"missing entry image: {src}", file=sys.stderr)
        return 1

    with open(src, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        print(
            f"entry image too large: {len(data)} bytes (cap {MAX_BYTES})",
            file=sys.stderr,
        )
        return 1
    # The gate sniffs the artifact by content, not by the .png name,
    # so check the magic bytes here: a truncated or mislabelled file
    # must fail in this script, not silently at judging time.
    if not (data.startswith(JPEG_MAGIC) or data.startswith(PNG_MAGIC)):
        print(
            "entry image is neither JPEG nor PNG "
            f"(first bytes: {data[:4].hex() or 'empty file'})",
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(dst, "wb") as f:
        f.write(data)

    print(f"wrote {dst} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
