---
title: "Maximum Capacity Path Interdiction Problem"
collection: research
artag: "research"
permalink: /research/mcpip
date: 2022-05-20
abstract: "This paper studies the continuous maximum capacity path interdiction problem, where two players, user and interdictor, compete in a capacitated network. The user wants to send the maximum possible amount of flow through a path, whose capacity is given by the minimum capacity among its arcs. The budget-constrained interdictor decreases arc capacities by any continuous amount to reduce the quality of the user’s chosen path. We present an efficient algorithm based on a discrete version of the Newton’s method, which helps us solve the problem in polynomial time. We also prove that the problem can be transformed into a zero-sum game, which has always a pure Nash equilibrium point. We demonstrate the performance of our algorithm over a set of randomly generated networks."
citation: 'J. Tayyebi, A. Mitra and J. A. Sefair (2023). The continuous maximum capacity path interdiction problem. <i>European Journal of Operational Research</i>, 305(1), 38–52.'

---

<u><a href="https://doi.org/10.1016/j.ejor.2022.05.028">Read the paper (DOI)</a></u>

Abstract
====
This paper studies the continuous maximum capacity path interdiction problem, where two players, user and interdictor, compete in a capacitated network. The user wants to send the maximum possible amount of flow through a path, whose capacity is given by the minimum capacity among its arcs. The budget-constrained interdictor decreases arc capacities by any continuous amount to reduce the quality of the user’s chosen path. We present an efficient algorithm based on a discrete version of the Newton’s method, which helps us solve the problem in polynomial time. We also prove that the problem can be transformed into a zero-sum game, which has always a pure Nash equilibrium point. We demonstrate the performance of our algorithm over a set of randomly generated networks.

## The idea in plain words

Imagine sending something through a network: data through internet cables, water through pipes, or traffic through roads. Every link (or **arc**) has a **capacity**, which is how much it can carry. If you send everything along a single route, the amount you can push through is limited by the *weakest* link on that route, just like a chain is only as strong as its weakest link. Finding the route whose weakest link is as strong as possible is called the **maximum capacity path problem** (also known as the *widest path* problem).

This shows up in many places. In telecommunication networks, protocols such as MPLS send each packet along a single path, and the bandwidth that path can guarantee is the smallest bandwidth among its links. Similar ideas appear in routing emergency services, in reliable data transmission, and even in some voting methods.

Now add an opponent. An **interdictor** (think of a jammer, an attacker, or simply a natural disruption) has a limited **budget** and can spend it to *reduce* the capacity of arcs. The two of them play a game:

1. The interdictor moves first and decides how much to weaken each arc, without going over budget.
2. The **user** sees the damaged network and picks the best remaining path.

The interdictor wants to make the user's best path as weak as possible. Solving this game tells us how much capacity the user can *guarantee*, no matter how a budget-limited adversary attacks. That makes it a useful tool for measuring how vulnerable a network is.

What makes our version new is that the attacks are **continuous**. Earlier work assumed that an attack was all-or-nothing: an arc is either hit by a fixed amount or not hit at all. In our model the interdictor can reduce each arc by *any* amount it chooses, paying in proportion to how much it reduces it. This is more realistic (a jammer can choose its strength, and attacks can be partial), but it also makes the problem harder to solve with the earlier methods.

## A small example

Here is the example from the paper. The user wants to go from node 1 to node 4. Every arc costs the interdictor 1 unit of budget per unit of capacity removed.

- Three routes have capacity 3: 1→2→4, 1→3→4 and 1→3→2→4.
- The direct route 1→4 has capacity 2.

Suppose the interdictor has a budget of 1. If it spends everything on arc 2→4, the user simply switches to 1→3→4, which still has capacity 3. If it spends everything on arc 1→3, the user switches to 1→2→4. Attacking a single arc achieves nothing!

The smart move is to **split** the budget: reduce both 1→3 and 2→4 from 3 to 2.5. Now *every* route has capacity at most 2.5, which is the best the interdictor can do. Notice why those two arcs work together: every route from 1 to 4 has to pass through 1→3, 2→4 or 1→4. Arcs like these, which together separate the start from the destination, form what is called a **cut**. Arc 1→4 doesn't need attacking yet, because its capacity of 2 is already below 2.5.

The animation below shows what happens as the interdictor's budget grows from 0 to 3. Pink arcs are being attacked, blue arcs belong to the user's best remaining routes, and the plot on the right tracks the capacity of the best path.

![As the interdictor's budget grows, it lowers arcs 1→3 and 2→4 together, and later arc 1→4 too, while the capacity of the user's best path falls](/images/research/mcpip_example.gif)

Two things are worth noticing. First, the interdictor always attacks the arcs of one cut, all down to the *same* level. Second, the curve on the right is made of straight pieces, with a bend at a budget of 2. That is exactly where the best path has dropped to the capacity of arc 1→4, so arc 1→4 must now be attacked too. Both of these observations are at the heart of our algorithm.

## How we solve it

**1. Attack a cut, not a path.** We prove that an optimal interdictor only needs to lower the arcs of a single *st*-cut (a set of arcs that separates the start node *s* from the destination *t*). If the interdictor wants every path to have capacity at most $$z$$, it lowers each arc of the cut whose capacity is above $$z$$ down to exactly $$z$$. The cost of doing this for a cut $$C$$ is

$$
\sum_{(i,j) \in C} w_{ij} \max\{0,\; c_{ij} - z\},
$$

where $$c_{ij}$$ is the capacity of arc $$(i,j)$$ and $$w_{ij}$$ is the cost of reducing it by one unit. We also show that, whenever the optimal value is positive, the interdictor always spends its **entire** budget.

**2. Turn the game into finding a root.** These results let us rewrite the whole two-level game as a question about a single number. Define

$$
f(z) = \min_{C} \sum_{(i,j) \in C} w_{ij} \max\{0,\; c_{ij} - z\} \;-\; W,
$$

which compares the cheapest way to push some cut down to level $$z$$ with the budget $$W$$. We prove that $$f$$ is a decreasing, piecewise-linear function (just like the curve in the animation), and that the optimal value $$z^*$$ is the point where $$f(z^*) = 0$$. Evaluating $$f$$ at any $$z$$ only requires solving a **minimum cut** problem, which can be done very efficiently with classic max-flow algorithms.

**3. A two-phase algorithm.**

- **Phase I** sorts the arc capacities and uses a **binary search** to find the small interval between two consecutive capacity values that contains $$z^*$$.
- **Phase II** uses a **discrete version of Newton's method** to find the exact root inside that interval. Given the current cut, it asks: "if the interdictor lowered all of these arcs to the same level and spent exactly its budget, what would that level be?" The answer is

$$
\tilde{z} = \frac{\sum_{(i,j)} w_{ij}\, c_{ij} - W}{\sum_{(i,j)} w_{ij}},
$$

with the sums taken over the arcs of the cut that are above the current level. It then finds the cheapest cut at this new level and repeats until the cut stops changing.

Building on results by Radzik (2013) on Newton's method for this kind of function, we show that the whole algorithm runs in **strongly polynomial time**, $$O(m^2 \log^2 m \cdot \Lambda(n, m))$$, where $$n$$ and $$m$$ are the numbers of nodes and arcs, and $$\Lambda(n,m)$$ is the time needed to find one minimum cut. This is a big deal: most network interdiction problems (such as interdicting shortest paths or maximum flows) are NP-hard, so efficient exact algorithms like this one are rare.

**4. It is also a zero-sum game with a pure Nash equilibrium.** We show that the problem can be rewritten as a simultaneous zero-sum game, where the user picks a path and the interdictor picks a cut to attack. We prove that this game *always* has a **pure Nash equilibrium**, a pair of choices where neither player wants to change. This is not true for zero-sum games in general. It also means that the order of play doesn't change the user's payoff. A practical bonus is that this version can handle extra rules, such as some cuts being off-limits to the interdictor, simply by removing those options. The catch is that the number of paths and cuts grows exponentially with the size of the network, so this route is best suited to small networks.

## What we found

**Wireless sensor networks.** We tested the algorithm on a randomly generated wireless sensor network with 1,000 sensors and 16,578 arcs, where the user wants the highest-bandwidth path from a source sensor to the base station. Without any interdiction, the best path has a capacity of 45. We gave the interdictor a budget equal to a percentage of the cost of completely cutting off the source sensor:

| Interdictor's budget | Best path capacity | Reduction |
|:--------------------:|:------------------:|:---------:|
| 0% | 45.00 | – |
| 1% | 42.66 | 5.21% |
| 2% | 40.78 | 9.37% |
| 5% | 37.15 | 17.44% |
| 10% | 32.56 | 27.64% |

Even a small budget can noticeably weaken the network, and each of these instances was solved in **under 2 seconds**.

**Large random networks.** We also tested networks from two families of random graphs (Erdős–Rényi and Barabási–Albert scale-free graphs) with between 100 and 2,000 nodes and up to about **3.6 million arcs**. Even the largest instances were solved in **under 500 seconds** on average. Budgets of 1% to 10% reduced the best path capacity by between about 6% and 33%. Phase I typically needed 8 to 11 iterations, while Phase II needed no more than 3, and usually just 2.

## Why it matters

Our results show that the continuous maximum capacity path interdiction problem is one of the simplest network interdiction problems, because it can be solved exactly in polynomial time, while many of its relatives cannot. Because it is so fast, it can also serve as a building block inside bigger models. For example, in a *defender-attacker-defender* setting, a defender could first decide which arcs to protect, knowing that an attacker will then play this game on the protected network.

*If you would like to recreate the example animation, here is the <u><a href="/files/code/mcpip_example.py">Python code</a></u>.*

*This work was supported by the National Science Foundation under grant no. 2039917.*

### Cite this paper

```
@article{tayyebi2023continuous,
  title   = {The continuous maximum capacity path interdiction problem},
  author  = {Tayyebi, Javad and Mitra, Ankan and Sefair, Jorge A.},
  journal = {European Journal of Operational Research},
  volume  = {305},
  number  = {1},
  pages   = {38--52},
  year    = {2023},
  doi     = {10.1016/j.ejor.2022.05.028}
}
```
