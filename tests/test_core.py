import numpy as np
import pytest

from fourier_drawing.core import arms, circles, draw, resample
from fourier_drawing.shapes import circle, pi_symbol


def test_resample_spaces_points_evenly():
    square = [0, 1, 1 + 1j, 1j]
    assert resample(square, 8) == pytest.approx(
        np.array([0, 0.5, 1, 1 + 0.5j, 1 + 1j, 0.5 + 1j, 1j, 0.5j])
    )


def test_a_circle_needs_one_circle():
    turns, size = circles(circle())
    assert turns[0] == 1
    assert abs(size[0]) == pytest.approx(1)
    assert np.abs(size[1:]).max() < 1e-12


def test_all_circles_redraw_every_point_exactly():
    points = resample(pi_symbol(), 256)
    turns, size = circles(points)
    assert draw(turns, size, 256, n=256) == pytest.approx(points)


def test_more_circles_give_a_closer_drawing():
    points = resample(pi_symbol(), 500)
    turns, size = circles(points)
    errors = [
        np.sqrt(np.mean(np.abs(draw(turns, size, count, n=500) - points) ** 2))
        for count in (2, 5, 20, 100)
    ]
    assert errors == sorted(errors, reverse=True)
    # The error is exactly the size of the circles left out (Parseval).
    assert errors[2] == pytest.approx(np.sqrt(np.sum(np.abs(size[20:]) ** 2)))


def test_arms_end_at_the_pen():
    turns, size = circles(resample(pi_symbol(), 64))
    assert arms(turns, size, 0.25)[-1] == pytest.approx(draw(turns, size, 64, n=4)[1])
