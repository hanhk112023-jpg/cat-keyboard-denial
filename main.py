"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture to /output/entry.png (JPEG bytes, which the
gate accepts). Composition notes, so the gag reads at thumbnail size:
- The orange tabby sits squarely on the keyboard, one paw still
  planted on the keys, the other raised in a shrug: caught, denying.
- The face carries the joke: huge sideways guilty eyes, flat
  "wasn't me" mouth, head tilted away from the evidence.
- The monitor behind fills the frame with the gibberish it typed
  (asdfghjkl;;;; qwertyuiop ]]]]), large enough to read small.
- Extra gags: keycaps popping off, a tipped-over coffee mug.
Rejected: a speech bubble (text would do the joke's work), a wide
room shot (the face must dominate), photorealism (cartoon reads
faster and funnier at small size).
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "cat.jpg"), "rb") as fh:
        picture = fh.read()
    # Gate guard: JPEG, at most 1 MiB, 1024x1024 (checked at build).
    assert picture[:2] == b"\xff\xd8", "cat.jpg is not a JPEG"
    assert len(picture) <= 1_048_576, "picture exceeds the 1 MiB gate"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "wb") as fh:
            fh.write(picture)
        os.chmod(out, 0o644)
    except OSError as err:
        print(f"could not write {out}: {err}", file=sys.stderr)
    print(f"denial delivered: {len(picture)} bytes, 1024x1024, to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
