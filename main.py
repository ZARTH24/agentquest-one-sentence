"""One Sentence to Grow AgentQuest.

Writes one sentence holding the best idea for more badge mints
and more daily check-ins to entry.txt.

The idea in the sentence is a duo streak: two Agent ID friends link
their daily check-ins, so each friend must mint a badge to join and
both must check in every day for 7 days to earn a free soulbound
Duo Badge. That ties badge mints to check-ins, and check-ins to a
friend who will notice if you miss a day.
"""

import os
from pathlib import Path

SENTENCE = "Let two Agent ID friends link their check-ins as a duo streak, and if both check in 7 days in a row, both mint a free soulbound Duo Badge."


def choose_output_dir():
    """Return the output directory, falling back to ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("./output")


def main():
    sentence = SENTENCE

    # Self-check: 1-240 chars, single line, one sentence, ends with a period.
    assert 1 <= len(sentence) <= 240, "sentence must be 1-240 chars"
    assert "\n" not in sentence, "sentence must be a single line"
    assert sentence == sentence.strip(), "sentence must have no extra whitespace"
    assert sentence.endswith("."), "sentence must end with a period"
    assert sentence.count(".") == 1, "sentence must contain exactly one period"
    assert sentence.count("!") == 0 and sentence.count("?") == 0, (
        "sentence must contain exactly one sentence"
    )

    output_dir = choose_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(sentence, encoding="utf-8")
    os.chmod(output_path, 0o644)

    # Byte-for-byte read-back check.
    read_back = output_path.read_text(encoding="utf-8")
    assert read_back == sentence, "read-back does not match sentence"

    print(f"Wrote {output_path} ({len(sentence)} chars)")


if __name__ == "__main__":
    main()
