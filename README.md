# Your Umbrella Broke in the Rain — One Sentence

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![rank](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/ciqqqs-stack/makefun-dec26-umbrella-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)
[![reward](https://make.fun/badge/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1/ciqqqs-stack/makefun-dec26-umbrella-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-umbrella-broke-in-the-rain-one-sentence-19e775a1)

The excuse the umbrella itself would give, in a single sentence:

> Honestly, that gust flipped me inside out at the crosswalk because you were holding me like a selfie stick while texting the group chat, and I refuse to die for a thumbs-up emoji.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) writes the line, UTF-8, as a
single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt`.

## Test

```bash
python3 -m unittest -v
```

The tests check the 200-character limit, that the entry is one sentence
on one line with no padding, and that running the program writes
`entry.txt` correctly.

## License

MIT — see [LICENSE](LICENSE).
