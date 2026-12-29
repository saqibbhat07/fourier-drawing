# Fourier Drawing

A Python program that draws an outline using nothing but rotating circles joined
end to end.

![Rotating circles drawing a pi symbol](images/pi.gif)

More circles give a closer match:

![The same outline with 3, 10, 30 and 100 circles](images/circle_counts.png)

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install -e '.[dev]'
.venv/bin/pytest
.venv/bin/python examples/draw_pi.py
```

To draw something else, pass your own list of corners to `resample`.

## How it works

Each point on the outline is treated as a complex number. A Fourier transform splits
the outline into circles that each spin a whole number of times per drawing. Adding
the circles back together, largest first, traces the shape.

## What the tests check

- Using every circle redraws every point exactly.
- A plain circle needs only one circle.
- The error equals the total size of the circles left out, as Parseval's theorem says.
