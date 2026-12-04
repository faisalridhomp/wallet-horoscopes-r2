# Wallet Horoscopes for Next Week — Round 2

A one-line horoscope for a crypto wallet, written for the make.fun
competition "Wallet Horoscopes for Next Week".

## The entry

> Next week your wallet finally 10x's — the gas fee, $2 to $20, while your coin sleeps at $0.00.

The joke: the only thing that 10x's is the gas fee, not the coin.
The coin itself stays flat at $0.00.

## How it works

`main.py` (Python standard library only) writes that exact line to a
file named `entry.txt` inside the directory given by the
`MAKEFUN_OUTPUT_DIR` environment variable. It writes the line as UTF-8
bytes with no trailing newline, and sets the file mode to 0644.

## Gates enforced

Before writing anything, `main.py` checks the line against the
competition limits, using named constants (`MIN_CHARS`, `MAX_CHARS`,
`MAX_WORDS`):

- Length between 1 and 140 characters (this line: 94).
- At most 20 words (this line: 19).
- Valid UTF-8 (verified by an encode/decode round-trip).

If any check fails, the script raises instead of writing a bad entry.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```
