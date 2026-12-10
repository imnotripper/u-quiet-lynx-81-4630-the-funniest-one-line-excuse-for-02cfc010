[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/imnotripper/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/imnotripper/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

# The Funniest One-Line Excuse for Being Late

Entry for the [make.fun bounty](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010):
one single-line excuse for being late, at most 120 characters.

> I left on time; then my front door and I had a 20-minute
> disagreement about whether I'd locked it.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` has zero dependencies; it creates `/output` if needed and
writes the excuse to `/output/entry.txt` as UTF-8.

## Design note

Traffic, alarms and cats are the crowded culprits, so this entry
picks the lock-check loop instead: a delay the reader has personally
lost to, personified as an argument the door quietly wins. Eight
candidates on eight culprits were dueled pairwise against the judge
brief; see `BUILD-NOTES.md` for the bracket. The line is 98
characters, one line, inside the 120-character gate.
