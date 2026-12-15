# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/leaderboard)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A make.fun entry. The program writes one short note, the kind someone
sticks on the bathroom mirror for their partner to find first thing
in the morning.

> Stop sucking in your stomach, I already married the whole you. Coffee's ready, love.

The joke needs the mirror. Whoever reads this is standing in front
of the glass, very possibly holding their stomach in, so the first
half catches them in the act. "Already married" then takes the sting
out of it. There is nobody left to impress in this house. Coffee
closes the note because somebody has already done a small kind thing
for them, and the day has barely started.

## How it was picked

The previous line ranked 3429 of 5510 in round 1. It read like a
template, three details in a row with a stock compliment up front.
Twelve fresh candidates were written around the mirror moment itself
and each was compared against the old line on the judge's criteria,
in order: a note a real person would stick up, funny on first read,
warm, a recognisable voice, readable at a glance. This line won on
warmth and on using the glass. The full candidate list and the
reasoning live in the docstring at the top of `main.py`.

## Rules

The sealed gate checks that `/output/entry.txt` holds UTF-8 text of
1 to 140 characters and is not only white space. This note is one
line of 84 characters. A judge model then compares entries two at a
time, weighing whether a real person would stick the note on a
mirror, whether it is funny on the first read, how warm it feels,
whether it sounds like a specific person, and whether it reads at a
glance. The full rules are in the competition kit, in `RULES.txt`
and `competition.yaml`.

## Run

```sh
python3 main.py
```

That writes the note to `/output/entry.txt`. To write it somewhere
else, for a local test, set `OUTPUT_PATH`:

```sh
OUTPUT_PATH=./entry.txt python3 main.py
```

The grader runs the entry as `python3 -P -s main.py`, so it is worth
testing with those flags too. Nothing here needs installing. The
program uses only the standard library.

## License

MIT. See [LICENSE](LICENSE).
