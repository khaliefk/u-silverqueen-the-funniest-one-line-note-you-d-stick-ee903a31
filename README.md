# The Funniest One-Line Note You'd Stick on a Bathroom Mirror

![size](https://img.shields.io/github/repo-size/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31) ![license](https://img.shields.io/github/license/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31) ![commit](https://img.shields.io/github/last-commit/khaliefk/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A make.fun entry: a small Python program that writes one short note a
person would stick on a bathroom mirror for their partner to find in
the morning.

> Morning, gorgeous. Coffee's ready, lunch is in the blue bag, and your bed hair is dangerously working for you.

The line works the way a real mirror note does. It opens with affection,
reports two small acts of care already done (coffee ready, lunch packed
in the blue bag only the two of them would know about), and lands on a
flirty joke about the bed hair the reader is looking at in the mirror
at that exact moment.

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
