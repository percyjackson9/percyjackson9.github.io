"""
Replicator dynamics for a three-player (rock-paper-scissors style) game
between unvaccinated people, a virus and vaccinated people, plus a
two-strategy vaccination game.

The three-player version is a deliberately simple cartoon: it puts people
and a virus in one "population" to show the logic of the cycle, not to
forecast a real epidemic.

Produces the animations used in the blog post
"How does species co-survive? A game theoretic perspective".

The three-strain animations show
  * left:  the population state moving inside the simplex (triangle),
           leaving a trail behind it, on top of the direction field;
  * right: the share of each player over time.

The vaccination animation shows vaccine coverage over time under
imitation (replicator) dynamics, compared with the herd-immunity threshold.

Requirements: numpy, scipy, matplotlib, pillow
Run:          python replicator_dynamics.py
"""

import numpy as np
from scipy.integrate import solve_ivp
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib.animation import FuncAnimation, PillowWriter

# ---------------------------------------------------------------------------
# Look and feel (matches the website colours)
# ---------------------------------------------------------------------------
BG = "#E6E6FA"          # page background (lavender)
INK = "#3d4144"         # text colour
TRAIL = "#4B0082"       # indigo trail
COLOURS = ["#E65100", "#C2185B", "#2E7D32"]   # player colours
NAMES = ["Unvaccinated", "Virus", "Vaccinated"]

# Corners of the triangle: Unvaccinated (bottom-left), Virus (bottom-right),
# Vaccinated (top). A state x = (x_U, x_X, x_V) is drawn at
# x_U * corner_U + x_X * corner_X + x_V * corner_V.
CORNERS = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(3) / 2]])


def to_xy(x):
    """Barycentric (population shares) -> 2D point inside the triangle."""
    return np.asarray(x) @ CORNERS


def rps_matrix(win, lose):
    """Payoff matrix A[i, j] = payoff of player i against player j.

    Order: (Unvaccinated, Virus, Vaccinated). A rock-paper-scissors loop:
      * the Virus beats Unvaccinated people (it infects them),
      * Vaccinated people beat the Virus (the vaccine blocks it),
      * Unvaccinated people "beat" Vaccinated people by free-riding
        (they skip the vaccine's cost while others' immunity protects them).
    The winner gains `win`, the loser loses `lose`, a tie earns 0.
    """
    a, b = win, lose
    return np.array([[0, -b, a],     # Unvaccinated vs (U, Virus, V)
                     [a, 0, -b],     # Virus        vs (U, Virus, V)
                     [-b, a, 0]])    # Vaccinated   vs (U, Virus, V)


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
    offsets = [(0, -0.075), (0, -0.075), (0, 0.045)]
    aligns = ["center", "center", "center"]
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


# ---------------------------------------------------------------------------
# The vaccination game
# ---------------------------------------------------------------------------
# p   = fraction of people who vaccinate (vaccine coverage)
# R0  = basic reproduction number of the virus
# r   = perceived risk of the vaccine, relative to the harm of the disease
#
# In a simple model of an endemic disease, a fraction 1/R0 of the
# population stays susceptible in the long run, so an unvaccinated person
# eventually catches the virus with probability
#     infection_risk(p) = 1 - 1 / (R0 * (1 - p))   (0 above the threshold).
# Payoff of vaccinating = -r, payoff of not vaccinating = -infection_risk(p).
# People copy the more successful choice (imitation dynamics), which is the
# replicator equation with two strategies:
#     dp/dt = k * p * (1 - p) * (infection_risk(p) - r)

def infection_risk(p, R0):
    return np.clip(1 - 1 / (R0 * (1 - p)), 0, 1)


def vaccination_rhs(t, p, R0, r, k):
    return k * p * (1 - p) * (infection_risk(p, R0) - r)


def make_vaccination_animation(R0, r, starts, t_end, filename,
                               k=3.0, n_frames=160, fps=20):
    threshold = 1 - 1 / R0
    p_star = 1 - 1 / (R0 * (1 - r))
    t = np.linspace(0, t_end, n_frames)
    paths = [solve_ivp(vaccination_rhs, (0, t_end), [p0], args=(R0, r, k),
                       t_eval=t, rtol=1e-9).y[0] for p0 in starts]

    fig, ax = plt.subplots(figsize=(9.6, 4.6), dpi=80)
    fig.patch.set_facecolor(BG)
    fig.suptitle("The vaccination game", color=INK, fontsize=15,
                 fontweight="bold", y=0.98)
    fig.text(0.5, 0.885,
             f"virus with R0 = {R0:g}, perceived vaccine risk = {r:g} "
             "\u00d7 the harm of the disease", ha="center", color=INK,
             fontsize=10.5)
    ax.set_facecolor("white")
    ax.set_xlim(0, t_end)
    ax.set_ylim(0.4, 1.0)
    ax.set_xlabel("time", color=INK)
    ax.set_ylabel("share of people vaccinated", color=INK)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0))
    ax.tick_params(colors=INK)
    for sp in ax.spines.values():
        sp.set_color("#b8b8d8")
    ax.axhspan(threshold, 1.0, color="#d7ecd9", zorder=0)
    ax.axhline(threshold, color="#2E7D32", lw=1.5, ls="--")
    ax.text(t_end * 0.985, threshold + 0.012,
            f"herd immunity: {threshold:.0%} or more vaccinated",
            ha="right", color="#2E7D32", fontsize=10, fontweight="bold")
    ax.axhline(p_star, color="#C2185B", lw=1.5, ls=":")
    ax.text(t_end * 0.985, p_star - 0.035,
            f"where self-interest settles: {p_star:.0%}",
            ha="right", color="#C2185B", fontsize=10, fontweight="bold")
    colours = ["#392BE0", TRAIL]
    lines = [ax.plot([], [], color=c, lw=2.2)[0] for c in colours]
    dots = [ax.plot([], [], "o", color=c, ms=8, mec="white", mew=1.5)[0]
            for c in colours]
    for p0, c in zip(starts, colours):
        ax.plot(0, p0, "o", color=c, ms=7, mfc="white", mew=1.5)
    fig.subplots_adjust(left=0.1, right=0.97, bottom=0.13, top=0.84)

    def update(j):
        for line, dot, path in zip(lines, dots, paths):
            line.set_data(t[:j + 1], path[:j + 1])
            dot.set_data([t[j]], [path[j]])
        return [*lines, *dots]

    frames = list(range(n_frames)) + [n_frames - 1] * (fps * 2)
    FuncAnimation(fig, update, frames=frames, blit=True).save(
        filename, writer=PillowWriter(fps=fps))
    plt.close(fig)
    print("saved", filename)


if __name__ == "__main__":
    start = np.array([0.70, 0.20, 0.10])

    make_animation(rps_matrix(win=2, lose=1), start, t_end=25,
                   title="Case 1: wins outweigh losses",
                   subtitle="win = 2, loss = 1  \u2192  settles into a steady "
                            "balance of all three",
                   filename="virus_stable.gif")

    make_animation(rps_matrix(win=1, lose=1), start, t_end=25,
                   title="Case 2: wins and losses balance",
                   subtitle="win = 1, loss = 1  \u2192  the same waves "
                            "repeat forever",
                   filename="virus_neutral.gif")

    make_animation(rps_matrix(win=1, lose=2), start, t_end=40,
                   title="Case 3: losses outweigh wins",
                   subtitle="win = 1, loss = 2  \u2192  boom-and-bust waves "
                            "around the edges",
                   filename="virus_unstable.gif")

    make_vaccination_animation(R0=5, r=0.25, starts=[0.45, 0.97], t_end=12,
                               filename="vaccination_game.gif")
