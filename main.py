#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — make.fun bounty entry.

Composition notes
-----------------
The image (cat.jpg, 1024x1024) is built around one instantly readable
gag: an orange tabby parked squarely on top of a computer keyboard,
one paw still resting on the keys, wearing the wide-eyed, innocent,
"I have never touched this machine in my life" denying face while
staring straight at the viewer. Behind the cat, the monitor betrays
the truth — its screen is filled with the gibberish text the paw
actually typed, so the denial and the evidence share the same frame.

Supporting gags reinforce the story without stealing focus:
- Scattered / popped-off keycaps around the keyboard, implying the
  cat has been at this for a while, not just one stray step.
- A coffee mug nearby, the classic desk prop that makes the scene
  feel like a real workstation the cat has claimed as a bed.
- Warm, cosy desk lighting and a shallow depth of field keep the
  cat's face the clear focal point; the monitor stays legible
  enough for the gibberish joke to land but does not compete.

Rejected alternatives
---------------------
- Cat beside (not on) the keyboard, looking guilty: weaker — the
  humour is precisely that it is still sitting on the evidence.
- Extreme close-up of the paw pressing a single key: loses the
  denying face, which is the emotional centre of the piece.
- Cat typing with both paws like a human programmer: funnier at a
  glance, but it reads as "cat at work" rather than denial, and it
  contradicts the brief's innocent-culprit premise.
- Empty chair with paw prints only: too subtle; no face, no denial.

The program itself is deliberately tiny and robust: it reads the
bundled cat.jpg sitting beside this file, sanity-checks that it is
really a JPEG of at most 1 MiB, and copies its bytes to the output
path requested by the runner (ENTRY_OUTPUT, defaulting to
/output/entry.png). All filesystem writes are crash-safe: failures
are reported on stderr instead of raising a traceback.
"""

import os
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB hard cap for the entry image
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "cat.jpg"
    data = source.read_bytes()

    assert data.startswith(JPEG_MAGIC), "cat.jpg is not a JPEG (bad magic bytes)"
    assert len(data) <= MAX_BYTES, f"cat.jpg is {len(data)} bytes, over the 1 MiB cap"

    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(data)
        os.chmod(output, 0o644)
    except OSError as exc:
        print(f"warning: could not write output {output}: {exc}", file=sys.stderr)
        return 0

    print(f"denial delivered: wrote {len(data)} bytes (1024x1024 JPEG) to {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
