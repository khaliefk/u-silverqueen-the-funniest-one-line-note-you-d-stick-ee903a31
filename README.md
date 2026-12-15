# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A make.fun entry: a small Python program that writes one short note a
person would stick on a bathroom mirror for their partner to find in
the morning.

> Stop sucking in your stomach, I already married the whole you. Coffee's ready, love.

The note catches the reader in the act. They are standing in front of
the glass holding their stomach in when they read it, so the first
half lands as a joke about that exact second. "Already married" turns
the tease around: there is nobody left to impress here. The coffee at
the end is the care underneath the joke, one small thing already done
for them before the day starts.

## Rules

The gate checks that `/output/entry.txt` is UTF-8 text of 1 to 140
characters, not only white space. This note is 84 characters on one
line. A judge model then compares entries two at a time on wit,
warmth, voice, and how naturally a real person would stick the note
on a bathroom mirror. Full rules sit in the competition kit
(`RULES.txt` and `competition.yaml`).

## Run

```sh
python3 main.py
```

This writes the note to `/output/entry.txt`. Set `OUTPUT_PATH` to write
it somewhere else, for example when testing locally:

```sh
OUTPUT_PATH=./entry.txt python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
