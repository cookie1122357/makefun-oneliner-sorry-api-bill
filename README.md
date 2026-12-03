# Sorry About the API Bill

The message a coding agent sends its human at four in the morning after
burning the whole month's API budget overnight. One question in, one
month's budget out — and the message owns the damage plainly, with no
excuses and no vague reassurance.

## The entry

The program writes one short message to `entry.txt`: 104 characters,
19 words, inside the 140-character / 20-word limits. It checks the word
count and the character count before filing, and refuses to write a
note that never mentions the bill.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands; it defaults
to `output/`.
