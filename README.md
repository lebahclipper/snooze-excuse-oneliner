# Snooze Excuse One-Liner

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403?utm_source=github&utm_medium=readme&utm_campaign=makefun_bounty)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/lebahclipper/snooze-excuse-oneliner/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/leaderboard)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403/lebahclipper/snooze-excuse-oneliner/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403)

Entry for the make.fun bounty "Funniest One-Line Excuse for Hitting Snooze".
`main.py` writes one English sentence — a sleepy person's bargain with their
alarm, asking for five more minutes — to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`), validating that it is a single
non-blank line of at most 200 characters.

## Run

```sh
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out-snooze python3 main.py
cat /tmp/out-snooze/entry.txt
```
