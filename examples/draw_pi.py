"""Draw a pi symbol with rotating circles."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation, PillowWriter

from fourier_drawing.core import arms, circles, draw, resample
from fourier_drawing.shapes import pi_symbol

IMAGES = Path(__file__).resolve().parent.parent / "images"
COUNT = 60
FRAMES = 150


def animate(turns, size):
    t = np.arange(FRAMES + 1) / FRAMES
    ends = arms(turns[:COUNT], size[:COUNT], t)
    joints = np.concatenate([np.zeros((len(t), 1)), ends], axis=1)
    path = draw(turns, size, COUNT, n=FRAMES * 10)

    fig, ax = plt.subplots(figsize=(5.4, 5), dpi=90, facecolor="#0f1626")
    ax.set(xlim=(-8, 8), ylim=(-7.4, 7.4), aspect="equal")
    ax.axis("off")
    rings = [
        ax.add_patch(plt.Circle((0, 0), abs(s), fill=False, color="#5b7db1", lw=0.7, alpha=0.7))
        for s in size[:COUNT]
    ]
    (arm,) = ax.plot([], [], color="white", lw=1)
    (ink,) = ax.plot([], [], color="#ffb703", lw=2.5)

    def show(i):
        for ring, centre in zip(rings, joints[i]):
            ring.center = (centre.real, centre.imag)
        arm.set_data(joints[i].real, joints[i].imag)
        ink.set_data(path[: i * 10 + 1].real, path[: i * 10 + 1].imag)
        return [*rings, arm, ink]

    FuncAnimation(fig, show, frames=len(t)).save(IMAGES / "pi.gif", writer=PillowWriter(fps=20))
    plt.close(fig)


def compare(points, turns, size):
    fig, axes = plt.subplots(1, 4, figsize=(11, 3), dpi=110)
    for ax, count in zip(axes, (3, 10, 30, 100)):
        path = draw(turns, size, count)
        ax.fill(points.real, points.imag, color="#dddddd")
        ax.plot(*np.array([[p.real, p.imag] for p in np.append(path, path[0])]).T, color="#d62828")
        ax.set(title=f"{count} circles", aspect="equal")
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(IMAGES / "circle_counts.png")
    plt.close(fig)


if __name__ == "__main__":
    outline = resample(pi_symbol(), 1000)
    all_turns, all_sizes = circles(outline)
    animate(all_turns, all_sizes)
    compare(outline, all_turns, all_sizes)
