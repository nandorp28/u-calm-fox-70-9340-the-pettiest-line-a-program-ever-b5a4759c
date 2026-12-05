[![badge](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/nandorp28/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/nandorp28/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

# The Pettiest Line a Program Ever Delivered

A make.fun bounty entry. The program writes one line (127 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt`:

> Autocorrect changed 'meeting at 3' to 'meeting at 3 AM' in the email to my boss. He replied: 'See you then.' I now work nights.

One digit, one reply, one ruined sleep schedule — the pettiest thing a piece
of software has ever done to a person.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`), validates
the 1–140 character gate, single line, and reads the file back to verify it
byte-for-byte.
