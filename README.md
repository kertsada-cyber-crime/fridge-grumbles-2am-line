# What the Fridge Grumbles at 2 AM

[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/kertsada-cyber-crime/fridge-grumbles-2am-line/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/kertsada-cyber-crime/fridge-grumbles-2am-line/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5?utm_source=github&utm_medium=readme&utm_campaign=u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

A single-line complaint from a refrigerator at 2 AM, written for the
[make.fun](https://make.fun/c/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
bounty "What the Fridge Grumbles at 2 AM".

## The line

> You whisper "just looking" at 2 AM like I cannot hear you, like I have not watched you eat the good cheese standing up in the dark.

131 characters, one line, in the fridge's own voice: cold, put upon, and
keeping count of everything it overhears in the dark.

## How it works

`main.py` (Python standard library only) validates the line against the
bounty gate — exactly one line of UTF-8 text, 1–139 characters, no
newline — and writes it to `/output/entry.txt` with no trailing newline.
The output is deterministic: two runs produce byte-identical files.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
