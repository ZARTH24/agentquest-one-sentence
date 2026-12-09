#!/usr/bin/env python3
"""
One Sentence to Grow AgentQuest - make.fun entry
Writes one sentence (1-240 chars, single line) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

Sentence chosen for concrete + actionable + tied to badge/check-in loop:
Duo streak - friend must mint a badge to join, both must check in
daily for 7 days to earn the Duo Badge. Drives both mints and check-ins.
"""
import os
import sys
from pathlib import Path

SENTENCE = "Let two Agent ID friends link their check-ins as a duo streak, and if both check in 7 days in a row, both mint a free soulbound Duo Badge."

def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    # Local test fallback: if /output is not writable / does not exist, use ./output
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        test_file = out_dir / ".write_test"
        test_file.write_text("ok", encoding="utf-8")
        test_file.unlink()
    except Exception:
        out_dir = Path(__file__).parent / "output"
        out_dir.mkdir(parents=True, exist_ok=True)

    # Self-check gate: 1-240 chars, single line, not only whitespace
    s = SENTENCE.strip()
    if not (1 <= len(s) <= 240):
        print(f"FAIL: length {len(s)} not in 1-240", file=sys.stderr)
        return 1
    if "\n" in s or "\r" in s:
        print("FAIL: must be a single line", file=sys.stderr)
        return 1
    if s.count(".") != 1 or not s.endswith("."):
        print("FAIL: must be exactly one sentence", file=sys.stderr)
        return 1

    out_path = out_dir / "entry.txt"
    out_path.write_text(s, encoding="utf-8")
    # Byte-for-byte read-back verification
    read_back = out_path.read_text(encoding="utf-8")
    if read_back != s:
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1

    # Ensure readable by any user (grader reads as different user)
    try:
        os.chmod(out_path, 0o644)
    except Exception:
        pass

    print(f"Wrote {out_path} ({len(s)} chars)")
    print(s)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
