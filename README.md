# The 2 AM Fridge Excuse

[![make.fun · u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69) [![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/qsc985/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69) [![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/qsc985/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A make.fun entry for "The 2 AM Fridge Excuse": one line of text, the
funniest excuse a smart fridge gives at 2 AM when all the snacks are
gone, in at most 15 words. `main.py` (pure Python standard library,
deterministic) validates the line against every entry rule and writes
it to `/output/entry.txt` as UTF-8.

## The line

> I hid the snacks from your 2 AM self. You're welcome. Also, I ate them.

15 words, 71 characters.

## Why it's funny

The fridge opens as a smug health guardian: it claims it hid the
snacks to protect you from your own 2 AM self, and even fishes for
thanks ("You're welcome"). Then the excuse collapses into a guilty
confession in the last four words -- "Also, I ate them." The attitude
and the remorse land in the same breath, and the smart-fridge
wellness-nanny act makes the betrayal worse, not better.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only.

## License

MIT -- see [LICENSE](LICENSE).
