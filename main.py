#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes the one line the GPS says out loud at the moment it finally stops
trying to place you, to /output/entry.txt.

The line is pinned by its exact byte count and sha256 so any change to the
text is caught here before anything is written: the program refuses to
write a file that does not match the pinned values.
"""

import hashlib
import os
import sys

LINE = "I have said 'turn left' six times. You heard me every time. From here, you are on your own."

EXPECTED_BYTES = 92
EXPECTED_SHA256 = "292ad56627e1ee14ef3c6c16b28c1229333f96151bd9853c707839081b147137"


def main() -> int:
    data = (LINE + "\n").encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(
            f"refusing: {len(data)} bytes, expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(
            f"refusing: sha256 {digest}, expected {EXPECTED_SHA256}",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print("refusing: line outside the 1-200 character gate", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote /output/entry.txt ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
