"""
Replicator dynamics for a three-strategy (rock-paper-scissors style) game.

Produces the animations used in the blog post
"How does species co-survive? A game theoretic perspective".

Each animation shows
  * left:  the population state moving inside the simplex (triangle),
           leaving a trail behind it, on top of the direction field;
  * right: the share of each species over time.

Requirements: numpy, scipy, matplotlib, pillow
Run:          python replicator_dynamics.py
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

# ---------------------------------------------------------------------------
# Look and feel (matches the website colours)
# ---------------------------------------------------------------------------
BG = "#E6E6FA"          # page background (lavender)
INK = "#3d4144"         # text colour
TRAIL = "#4B0082"       # indigo trail
COLOURS = ["#392BE0", "#C2185B", "#2E7D32"]   # species colours
NAMES = ["Rock", "Paper", "Scissors"]

# Corners of the triangle: Rock (bottom-left), Paper (bottom-right),
# Scissors (top). A population state x = (x_R, x_P, x_S) is drawn at
# x_R * corner_R + x_P * corner_P + x_S * corner_S.
CORNERS = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(3) / 2]])


def to_xy(x):
    """Barycentric (population shares) -> 2D point inside the triangle."""
    return np.asarray(x) @ CORNERS


def rps_matrix(win, lose):
    """Payoff matrix A[i, j] = payoff of strategy i against strategy j.

    Rock beats Scissors, Paper beats Rock, Scissors beats Paper.
    A win earns `win`, a loss costs `lose`, a tie earns 0.
    """
    a, b = win, lose
    return np.array([[0, -b, a],     # Rock     vs (R, P, S)
                     [a, 0, -b],     # Paper    vs (R, P, S)
                     [-b, a, 0]])    # Scissors vs (R, P, S)


def replicator(t, x, A):
    """dx_i/dt = x_i * ( (Ax)_i - x^T A x )."""
    fitness = A @ x
    average = x @ fitness
    return x * (fitness - average)


def simulate(A, x0, t_end, n_frames):
    sol = solve_ivp(replicator, (0, t_end), x0, args=(A,),
                    dense_output=True, rtol=1e-10, atol=1e-12)
    t = np.linspace(0, t_end, n_frames)
    x = sol.sol(t).T
    return t, x / x.sum(axis=1, keepdims=True)


def direction_field(ax, A, n=13):
    """Faint arrows showing which way the population is pushed."""
    pts, vecs = [], []
    for i in range(1, n):
        for j in range(1, n - i):
            k = n - i - j
            x = np.array([i, j, k], dtype=float) / n
            pts.append(to_xy(x))
            vecs.append(to_xy(replicator(0, x, A)))
    pts, vecs = np.array(pts), np.array(vecs)
    lengths = np.linalg.norm(vecs, axis=1, keepdims=True)
    vecs = vecs / np.where(lengths == 0, 1, lengths)
    ax.quiver(pts[:, 0], pts[:, 1], vecs[:, 0], vecs[:, 1],
              color="#9a9ad0", alpha=0.8, scale=28, width=0.004,
              headwidth=4, zorder=1)


def make_animation(A, x0, t_end, title, subtitle, filename,
                   n_frames=180, fps=20):
    t, x = simulate(A, x0, t_end, n_frames)
    xy = to_xy(x)

    fig, (ax, ax2) = plt.subplots(
        1, 2, figsize=(9.6, 4.9), dpi=80,
        gridspec_kw={"width_ratios": [1.05, 1]})
    fig.patch.set_facecolor(BG)
    fig.suptitle(title, color=INK, fontsize=15, fontweight="bold", y=0.98)
    fig.text(0.5, 0.895, subtitle, ha="center", color=INK, fontsize=10.5)

    # --- simplex panel ---------------------------------------------------
    ax.set_facecolor(BG)
    tri = np.vstack([CORNERS, CORNERS[:1]])
    ax.fill(tri[:, 0], tri[:, 1], color="white", alpha=0.55, zorder=0)
    ax.plot(tri[:, 0], tri[:, 1], color=INK, lw=1.2, zorder=2)
    direction_field(ax, A)
    centre = to_xy([1 / 3] * 3)
    ax.plot(*centre, marker="+", color=INK, ms=9, mew=1.4, zorder=3)
    offsets = [(-0.04, -0.07), (0.04, -0.07), (0, 0.04)]
    aligns = ["right", "left", "center"]
    for c, name, col, off, al in zip(CORNERS, NAMES, COLOURS, offsets, aligns):
        ax.text(c[0] + off[0], c[1] + off[1], name, color=col,
                fontsize=11, fontweight="bold", ha=al, va="center")
    ax.plot(*xy[0], "o", color=INK, ms=6, mfc="white", mew=1.5, zorder=4)
    trail, = ax.plot([], [], color=TRAIL, lw=1.8, zorder=4)
    dot, = ax.plot([], [], "o", color=TRAIL, ms=9, mec="white", mew=1.5,
                   zorder=5)
    ax.set_xlim(-0.2, 1.2)
    ax.set_ylim(-0.14, 0.97)
    ax.set_aspect("equal")
    ax.axis("off")

    # --- time-series panel -----------------------------------------------
    ax2.set_facecolor("white")
    ax2.set_xlim(0, t_end)
    ax2.set_ylim(0, 1)
    ax2.set_xlabel("time", color=INK)
    ax2.set_ylabel("share of population", color=INK)
    ax2.tick_params(colors=INK)
    for s in ax2.spines.values():
        s.set_color("#b8b8d8")
    ax2.axhline(1 / 3, color="#b8b8d8", lw=1, ls="--")
    lines = [ax2.plot([], [], color=c, lw=2, label=n)[0]
             for c, n in zip(COLOURS, NAMES)]
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False,
               fontsize=9.5, ncol=3)
    fig.subplots_adjust(left=0.02, right=0.97, bottom=0.12, top=0.80,
                        wspace=0.12)

    def update(k):
        trail.set_data(xy[:k + 1, 0], xy[:k + 1, 1])
        dot.set_data([xy[k, 0]], [xy[k, 1]])
        for i, line in enumerate(lines):
            line.set_data(t[:k + 1], x[:k + 1, i])
        return [trail, dot, *lines]

    # hold the last frame for a moment before the GIF loops
    frames = list(range(n_frames)) + [n_frames - 1] * (fps * 2)
    anim = FuncAnimation(fig, update, frames=frames, blit=True)
    anim.save(filename, writer=PillowWriter(fps=fps))
    plt.close(fig)
    print("saved", filename)


if __name__ == "__main__":
    start = np.array([0.70, 0.20, 0.10])

    make_animation(rps_matrix(win=2, lose=1), start, t_end=25,
                   title="Case 1: wins outweigh losses",
                   subtitle="win = 2, loss = 1  →  spirals in to the "
                            "balanced mix (1/3, 1/3, 1/3)",
                   filename="rps_stable.gif")

    make_animation(rps_matrix(win=1, lose=1), start, t_end=25,
                   title="Case 2: wins and losses balance",
                   subtitle="win = 1, loss = 1  →  the same loop "
                            "forever, never settling",
                   filename="rps_neutral.gif")

    make_animation(rps_matrix(win=1, lose=2), start, t_end=40,
                   title="Case 3: losses outweigh wins",
                   subtitle="win = 1, loss = 2  →  spirals out and "
                            "chases itself around the edges",
                   filename="rps_unstable.gif")
