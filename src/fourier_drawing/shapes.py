"""Outlines to draw."""

import numpy as np


def pi_symbol():
    """Return the corners of a blocky pi symbol."""
    corners = [
        (-5, 4), (5, 4), (5, 2.6), (3, 2.6), (3, -2.4), (3.4, -3), (4.6, -3),
        (4.6, -4.2), (2.6, -4.2), (1.6, -3.2), (1.6, 2.6), (-1.6, 2.6),
        (-2, -4.2), (-3.5, -4.2), (-3, 2.6), (-5, 2.6),
    ]  # fmt: skip
    return np.array([complex(x, y) for x, y in corners])


def circle(n=200):
    """Return a circle of radius 1."""
    return np.exp(2j * np.pi * np.arange(n) / n)
