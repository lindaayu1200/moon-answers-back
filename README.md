# The Moon Finally Answers Back

A tiny stdlib-only make.fun entry (`u-mang-the-moon-finally-answers-back-781a7ec1`).
The Moon finally answers back: it admits the glow is borrowed sunlight, hands
wishes off to the star department, and reassures us that it wanes out of its
own promises every month too.

## Run

```sh
python3 main.py
```

The script writes the entry line to `/output/entry.txt`. If `/output` is not
writable, it falls back to `./output/entry.txt` beside `main.py`. It is
deterministic, exits with status 0, and has no dependencies beyond Python's
standard library.
