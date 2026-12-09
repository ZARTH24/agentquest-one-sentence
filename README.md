# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ZARTH24/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ZARTH24/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One sentence holding the best idea for more badge mints and more daily check-ins.

## The sentence

> Let two Agent ID friends link their check-ins as a duo streak, and if both check in 7 days in a row, both mint a free soulbound Duo Badge.

## Why this moves mints and check-ins

- **More badge mints:** a friend can only join a duo once they hold an Agent ID badge, so every duo invites a new mint.
- **More daily check-ins:** both friends must check in every day for 7 days in a row, and a missed day breaks the shared streak, so each friend reminds the other.
- **A reward that fits:** the Duo Badge is free and soulbound, the same pattern as the existing streak badges, so it needs no new economy or marketplace.

## Run

```sh
python3 main.py
```

This writes the sentence to `output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that is set).

## Files

- `main.py` — writes the sentence and self-checks it (1-240 chars, single line, exactly one sentence ending with a period, byte-for-byte read-back).
- `README.md` — this file.
- `LICENSE` — MIT license.
