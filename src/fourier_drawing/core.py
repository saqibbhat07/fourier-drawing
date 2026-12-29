"""Describe a closed outline as a sum of rotating circles.

Points are complex numbers: x + 1j * y.
"""

import numpy as np


def resample(corners, n):
    """Return n points evenly spaced along the closed outline through corners."""
    corners = np.asarray(corners, dtype=complex)
    closed = np.append(corners, corners[0])
    distance = np.concatenate([[0], np.cumsum(np.abs(np.diff(closed)))])
    wanted = np.linspace(0, distance[-1], n, endpoint=False)
    return np.interp(wanted, distance, closed.real) + 1j * np.interp(
        wanted, distance, closed.imag
    )


def circles(points):
    """Return (turns, size) for each circle, largest first.

    Each circle spins a whole number of turns per drawing. Its complex size
    holds both its radius and its starting angle.
    """
    n = len(points)
    size = np.fft.fft(points) / n
    turns = np.round(np.fft.fftfreq(n) * n).astype(int)
    order = np.argsort(-np.abs(size), kind="stable")
    return turns[order], size[order]


def arms(turns, size, t):
    """Return where each circle's arm ends at time t, which runs from 0 to 1.

    The arms are joined end to end, so the last value is the pen position.
    """
    t = np.asarray(t)[..., np.newaxis]
    return np.cumsum(size * np.exp(2j * np.pi * turns * t), axis=-1)


def draw(turns, size, count, n=1000):
    """Return the outline traced by using only the `count` largest circles."""
    t = np.arange(n) / n
    return arms(turns[:count], size[:count], t)[..., -1]
