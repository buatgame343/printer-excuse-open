# The Printer Excuse Open

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/buatgame343/printer-excuse-open/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/buatgame343/printer-excuse-open/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

make.fun bounty entry — `u-crisp-walrus-32-the-printer-excuse-open-a4195cb8`

## Entry

> I swear the printer waits until the deadline, then prints the whole document in Wingdings out of spite.

(103 characters — one sentence, within the 160-character gate.)

## The joke

The printer is accused of never working when it matters, and the
excuse is that it is not broken at all — it is petty. It waits
until the deadline, then prints the whole document in Wingdings,
the one font nobody can read, out of spite. The laugh turns on the
surprise: a machine with a grudge, choosing the worst possible font
for the one document that is due.

Why it fits the brief:

- **On subject:** a direct excuse for the printer failing at the
  worst possible moment — "waits until the deadline".
- **Real laugh:** the surprise is Wingdings, a sharp and specific
  image, not a groan or a thudding pun.
- **One spoken line:** "I swear" opens it like a person blurting it
  out at the machine; the punchline ("out of spite") lands at the
  end with no explaining after it.
- **Fresh angle:** no stock line about paper jams, toner or error
  codes — the printer is not jammed, it is deliberately unhelpful.
- **Short:** 103 characters, which also helps the tie-break (smaller
  text wins ties).

## How it works

`main.py` honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
(defaults `/input` and `/output`) and writes the entry text to
`entry.txt` in the output directory. It validates before writing that
the entry is 1–160 characters (this bounty's gate), that it is a
single line with exactly one sentence, that it names the printer,
the deadline and the Wingdings surprise, opens as a person blurting
it out, and avoids the stock lines about paper jams, toner and error
codes.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/printer-out python3 main.py
cat /tmp/printer-out/entry.txt
```

## Licence

MIT — see `LICENSE`.
