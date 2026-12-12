"""
Animation of Example 1 from

    J. Tayyebi, A. Mitra and J. A. Sefair (2023). The continuous maximum
    capacity path interdiction problem. European Journal of Operational
    Research, 305(1), 38-52.

A user wants the path from node 1 to node 4 whose weakest arc is as strong
as possible (a maximum capacity, or "widest", path). An interdictor with a
budget W may reduce any arc's capacity by any continuous amount, paying
w_ij per unit of reduction. The animation increases W and shows the
interdictor's optimal attack and the user's best remaining path.

The optimal attack uses the paper's characterisation: for every st-cut C,
z^C is the level the interdictor can push every arc of C down to with
budget W, i.e. the root of  sum_{(i,j) in C} w_ij * max(0, c_ij - z) = W.
The optimal value is z* = min over all st-cuts of z^C, and the optimal
attack lowers the arcs of that cut to z*.

Requirements: numpy, matplotlib, pillow
Run:          python mcpip_example.py
"""

from itertools import combinations

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import FancyArrowPatch

BG = "#E6E6FA"
INK = "#3d4144"
PATH = "#392BE0"
ATTACK = "#C2185B"

# Example 1 (Fig. 1 in the paper): arc -> (capacity c_ij, unit cost w_ij)
ARCS = {(1, 2): (5, 1), (1, 3): (3, 1), (1, 4): (2, 1),
        (3, 2): (5, 1), (2, 4): (3, 1), (3, 4): (4, 1)}
NODES = [1, 2, 3, 4]
S, T = 1, 4
POS = {1: (0.0, 0.0), 2: (1.0, 1.0), 3: (1.0, -1.0), 4: (2.0, 0.0)}


def st_paths():
    """All simple paths from S to T (fine for a tiny network)."""
    out, stack = [], [[S]]
    while stack:
        p = stack.pop()
        for (i, j) in ARCS:
            if i == p[-1] and j not in p:
                (out if j == T else stack).append(p + [j])
    return out


def st_cuts():
    """All st-cuts as the list of their forward arcs."""
    middle = [v for v in NODES if v not in (S, T)]
    cuts = []
    for r in range(len(middle) + 1):
        for extra in combinations(middle, r):
            side = {S, *extra}
            cuts.append([a for a in ARCS if a[0] in side and a[1] not in side])
    return cuts


def z_of_cut(cut, W):
    """Root of sum_{a in cut} w_a * max(0, c_a - z) = W (z >= 0)."""
    caps = sorted({ARCS[a][0] for a in cut} | {0.0}, reverse=True)
    # walk down the breakpoints; cost is linear between them
    for hi, lo in zip(caps, caps[1:]):
        active = [a for a in cut if ARCS[a][0] >= hi]
        cost_at = lambda z: sum(ARCS[a][1] * max(0, ARCS[a][0] - z)
                                for a in cut)
        if cost_at(lo) >= W:
            slope = sum(ARCS[a][1] for a in active)
            return hi - (W - cost_at(hi)) / slope
    return 0.0


def optimal_attack(W):
    best_z, best_cut = np.inf, None
    for cut in st_cuts():
        z = z_of_cut(cut, W)
        if z < best_z - 1e-12:
            best_z, best_cut = z, cut
    caps = {a: (min(c, best_z) if a in best_cut else c)
            for a, (c, w) in ARCS.items()}
    return best_z, caps


def path_capacity(path, caps):
    return min(caps[(path[k], path[k + 1])] for k in range(len(path) - 1))


def make_animation(filename="mcpip_example.gif", W_max=3.0, n_frames=150,
                   fps=20):
    budgets = np.linspace(0, W_max, n_frames)
    results = [optimal_attack(W) for W in budgets]
    z_values = np.array([z for z, _ in results])
    paths = st_paths()

    fig, (ax, ax2) = plt.subplots(
        1, 2, figsize=(9.6, 4.6), dpi=80,
        gridspec_kw={"width_ratios": [1.1, 1]})
    fig.patch.set_facecolor(BG)
    fig.suptitle("The interdictor's budget grows: how wide is the best path?",
                 color=INK, fontsize=14, fontweight="bold", y=0.97)

    # ---- right panel: best path capacity vs budget ---------------------
    ax2.set_facecolor("white")
    ax2.plot(budgets, z_values, color="#b8b8d8", lw=2)
    trace, = ax2.plot([], [], color=PATH, lw=2.5)
    dot, = ax2.plot([], [], "o", color=PATH, ms=9, mec="white", mew=1.5)
    ax2.set_xlim(0, W_max)
    ax2.set_ylim(1.4, 3.2)
    ax2.set_xlabel("interdictor's budget  W", color=INK)
    ax2.set_ylabel("capacity of the best path  z*", color=INK)
    ax2.tick_params(colors=INK)
    for sp in ax2.spines.values():
        sp.set_color("#b8b8d8")
    ax2.axvline(1, color="#9a9ad0", ls=":", lw=1)
    ax2.annotate("W = 1: the paper's\nexample, z* = 2.5", xy=(1, 2.5),
                 xytext=(1.25, 2.85), color=INK, fontsize=9,
                 arrowprops=dict(arrowstyle="->", color="#9a9ad0"))
    ax2.annotate("arc 1→4 must now\nbe attacked too", xy=(2, 2.0),
                 xytext=(2.1, 2.45), color=INK, fontsize=9,
                 arrowprops=dict(arrowstyle="->", color="#9a9ad0"))

    # ---- left panel: the network ---------------------------------------
    ax.set_facecolor(BG)
    ax.set_xlim(-0.35, 2.35)
    ax.set_ylim(-1.45, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")
    arrows, labels = {}, {}
    for (i, j) in ARCS:
        (x1, y1), (x2, y2) = POS[i], POS[j]
        arr = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                              mutation_scale=16, shrinkA=17, shrinkB=17,
                              lw=2, color=INK, zorder=1)
        ax.add_patch(arr)
        arrows[(i, j)] = arr
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if (i, j) == (1, 4):
            my += 0.13
            mx -= 0.35
        elif (i, j) == (3, 2):
            mx += 0.17
            my -= 0.35
        else:
            dx, dy = x2 - x1, y2 - y1
            nx, ny = -dy, dx
            norm = np.hypot(nx, ny)
            off = 0.16 if (i, j) in [(1, 2), (2, 4)] else -0.16
            mx += off * nx / norm
            my += off * ny / norm
        labels[(i, j)] = ax.text(mx, my, "", ha="center", va="center",
                                 fontsize=11, fontweight="bold", color=INK,
                                 zorder=4,
                                 bbox=dict(boxstyle="round,pad=0.15",
                                           fc=BG, ec="none"))
    for v, (x, y) in POS.items():
        ax.add_patch(plt.Circle((x, y), 0.15, color="white", ec=INK, lw=1.8,
                                zorder=3))
        ax.text(x, y, str(v), ha="center", va="center", fontsize=12,
                fontweight="bold", color=INK, zorder=5)
    ax.text(-0.3, -0.33, "user starts\nat node 1", fontsize=8.5,
            color=INK, ha="left", va="top")
    ax.text(2.3, -0.33, "and wants to\nreach node 4", fontsize=8.5,
            color=INK, ha="right", va="top")
    status = ax.text(1.0, -1.38, "", ha="center", fontsize=10.5, color=INK)
    legend = ax.text(1.0, 1.3, "numbers = arc capacities   "
                     "pink = attacked   blue = best path(s)",
                     ha="center", fontsize=8.5, color=INK)

    fig.subplots_adjust(left=0.01, right=0.97, bottom=0.13, top=0.86,
                        wspace=0.12)

    def fmt(x):
        return f"{x:.2f}".rstrip("0").rstrip(".")

    def update(k):
        W = budgets[k]
        z, caps = results[k]
        best = [p for p in paths if abs(path_capacity(p, caps) - z) < 1e-9]
        on_best = {(p[m], p[m + 1]) for p in best for m in range(len(p) - 1)}
        for a, arr in arrows.items():
            attacked = caps[a] < ARCS[a][0] - 1e-9
            colour = ATTACK if attacked else (PATH if a in on_best else INK)
            arr.set_color(colour)
            arr.set_linewidth(3.2 if (attacked or a in on_best) else 1.6)
            arr.set_alpha(1.0 if (attacked or a in on_best) else 0.45)
            text = fmt(caps[a]) if not attacked else \
                f"{fmt(ARCS[a][0])}→{fmt(caps[a])}"
            labels[a].set_text(text)
            labels[a].set_color(colour if colour != INK else INK)
        status.set_text(f"budget W = {W:.2f}     best path capacity "
                        f"z* = {z:.2f}")
        trace.set_data(budgets[:k + 1], z_values[:k + 1])
        dot.set_data([W], [z])
        return [*arrows.values(), *labels.values(), status, trace, dot]

    frames = [0] * fps + list(range(n_frames)) + [n_frames - 1] * (fps * 2)
    FuncAnimation(fig, update, frames=frames, blit=False).save(
        filename, writer=PillowWriter(fps=fps))
    plt.close(fig)
    print("saved", filename)


if __name__ == "__main__":
    # sanity checks against the paper's Example 1
    z1, _ = optimal_attack(1.0)
    assert abs(z1 - 2.5) < 1e-9, z1
    z0, _ = optimal_attack(0.0)
    assert abs(z0 - 3.0) < 1e-9, z0
    make_animation()
