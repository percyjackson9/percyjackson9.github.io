---
title: "How does species co-survive? A game theoretic perspective"
artag: "blog"
collection: blog
permalink: /blog/game_theory
excerpt: 'How do populations of different species survive over time? Under what conditions do they co-exist and when do they dominate the other one?'
date: 2026-03-21

---

Evolutionary game theory is a special branch of game theory, which adds a dimension of "time" to the world of pay-off matrices. Before diving deeper into the evolution aspect, let me give you a brief of Game Theory itself. In game theory, each player has a set of strategies. The pay-off matrix determines what the outcome is going to be if each player chooses a strategy. One of the most famous examples is the "Prisoner's Dilemma". Here there are two prisoners in custody, each separated and have no way to communicate. Officers give each prisoner the same three offers: testify against the other and you go free and the other person goes to jail for 3 years; if both the prisoners stay silent, they each go to jail for 1 year; if both testify against each other, they each go to jail for 2 years. Given no way to communicate, for each rational prisoner, the best course of action is to testify against the other. Why? Given that prisoner A doesn’t know what they are going to do, he has to evaluate his options. If B chooses to stay silent, A knows that his best strategy is to testify, because then he walks away with no jail time. If B chooses to testify against A, A knows that if he is silent he will go to jail for 3 years, and if he also testifies he goes to jail for 2 years. So whatever B does, A has a dominant strategy to always testify against B. Same way for B, he also reasons that testifying against A is his best strategy. The fun part about this dilemma is that, both choose to testify against each other and go to jail for 2 years each. However, in retrospect, if both had stayed silent, they would each go to jail for 1 year each, a significantly better outcome for both. "Prisoner's Dilemma" shows that in a society of independent people who think about their best, cooperation for the greater good almost never happens.

But here is the twist. Animals, plants and bacteria do not sit in a room and reason about pay-off matrices. A lizard does not "decide" to be aggressive, and a bacterium does not "choose" to produce a toxin. Their strategies are written into their genes. So how can game theory say anything about them? This is exactly where evolutionary game theory comes in.

## From rational players to evolving populations

In 1973, John Maynard Smith and George Price had a beautiful idea: keep the pay-off matrix, but change what it means. Instead of two clever players choosing strategies, imagine a large population where every individual is born with a fixed strategy (think of it as a behaviour or a trait). Individuals bump into each other at random, "play" the game, and the pay-off they collect is their **fitness**, which is how many offspring they leave behind.

Nobody is thinking here. Yet over many generations, strategies that earn more than the population average leave more offspring, so they become more common, and strategies that earn less slowly fade away. The question is no longer *"what should a rational player do?"* but *"how does the mix of strategies in the population change over time?"*

## Replicator dynamics

The simplest and most famous answer to that question is the **replicator equation**, introduced by Peter Taylor and Leo Jonker in 1978 (the name "replicator dynamics" came a few years later, from Peter Schuster and Karl Sigmund). Let me build it up step by step.

Say there are $$n$$ strategies (species), and $$x_i$$ is the fraction of the population playing strategy $$i$$. The fractions are all between 0 and 1 and add up to 1. The pay-off matrix $$A$$ tells us that a strategy-$$i$$ individual meeting a strategy-$$j$$ individual earns $$A_{ij}$$.

Because partners are met at random, a strategy-$$i$$ individual meets strategy $$j$$ with probability $$x_j$$. So its expected pay-off, its **fitness**, is

$$
f_i(x) = \sum_{j} A_{ij}\, x_j = (Ax)_i .
$$

The **average fitness** of the whole population is the weighted average of everybody's fitness:

$$
\bar{f}(x) = \sum_i x_i f_i(x) = x^\top A x .
$$

Now the key idea: a strategy grows if it does better than average and shrinks if it does worse, at a rate proportional to the gap. That gives the replicator equation:

$$
\frac{dx_i}{dt} = x_i \left( f_i(x) - \bar{f}(x) \right).
$$

That's it. One line, and yet it hides a surprisingly rich world. A few things are worth noticing before we play with it:

- **The fractions always add up to 1.** Whatever one strategy gains, the others lose.
- **Extinct stays extinct.** If $$x_i = 0$$, then $$dx_i/dt = 0$$. A strategy that is absent can never appear out of nowhere, because there are no mutations in this simple model.
- **Rest points.** The population stops changing when every strategy that is present earns exactly the average. In other words, nobody has an advantage over anybody else.

## A map of every possible population

With three species, any population is just three numbers $$(x_1, x_2, x_3)$$ that add up to 1. There is a neat way to draw all such mixes at once: a triangle, called the **simplex**.

- Each **corner** is a population made up of only one species.
- Each **edge** is a population where one species is extinct and only two remain.
- The **centre** is the perfectly balanced mix $$(\tfrac13, \tfrac13, \tfrac13)$$.
- Every other point inside is some mix of all three. The closer a point is to a corner, the more of that species there is.

As time passes, the population state moves around inside this triangle, and the replicator equation tells it which way to go. In the animations below, the faint arrows show the direction the population is pushed at each point, the open circle is where we start, and the purple trail is the path the population takes over time. The plot on the right shows the same story as the share of each species over time.

## The game: Rock, Paper, Scissors

Let's use the most famous three-strategy game of all. Rock beats Scissors, Scissors beats Paper, and Paper beats Rock. Let's say a win earns $$a$$, a loss costs $$b$$, and a tie earns nothing. Ordering the strategies as (Rock, Paper, Scissors), the pay-off matrix is

$$
A = \begin{pmatrix} 0 & -b & a \\ a & 0 & -b \\ -b & a & 0 \end{pmatrix}.
$$

This is not just a playground game. Nature plays it too. In the side-blotched lizard, studied by Barry Sinervo and Curtis Lively (1996), males come in three throat colours with three mating strategies: aggressive orange-throated males take over the territories of blue-throated males, blue-throated males guard their mates well enough to beat the sneaky yellow-throated males, and the yellow-throated "sneakers" steal matings from the busy orange males. Similar rock-paper-scissors loops have been found in bacteria too (Kerr and colleagues, 2002).

Since no strategy beats everyone, there is one natural candidate for co-existence: the balanced mix $$(\tfrac13, \tfrac13, \tfrac13)$$. At that point every strategy earns exactly the same fitness, $$\tfrac{a-b}{3}$$, so it is a rest point. The real question is: **if the population starts somewhere else, does it ever get there?**

The surprising answer is that it depends entirely on whether winning gains you more than losing costs you. To see this, I'll start every simulation from the same lopsided population, with 70% Rock, 20% Paper and 10% Scissors, and only change $$a$$ and $$b$$.

### Case 1: wins outweigh losses ($$a = 2,\ b = 1$$)

![Replicator dynamics, Case 1: the population spirals in to the balanced mix](/images/blog/rps_stable.gif)

Rock is the majority at first, so Paper (which beats Rock) does best and grows. But as Paper takes over, Scissors (which beats Paper) gets its chance, and then Rock comes back again. The population chases itself around in a circle, but each swing is a little smaller than the last. The trail spirals inwards and settles at the centre. **All three species co-exist, in equal numbers, for good.**

In fact, this happens from *every* starting point inside the triangle (as long as all three species are present). The balanced mix is a **global attractor**.

### Case 2: wins and losses balance ($$a = b = 1$$)

![Replicator dynamics, Case 2: the population loops around the same closed orbit forever](/images/blog/rps_neutral.gif)

This is the classic zero-sum version of the game: whatever one player wins, the other loses. Now the population still cycles Rock → Paper → Scissors → Rock, but the swings neither shrink nor grow. The trail goes around one closed loop and then traces exactly the same loop again, forever. The population never settles down, and it never collapses either. Start a bit closer to the centre and you get a smaller loop. Start further away and you get a bigger one.

### Case 3: losses outweigh wins ($$a = 1,\ b = 2$$)

![Replicator dynamics, Case 3: the population spirals outwards and keeps moving around the edges](/images/blog/rps_unstable.gif)

Now every swing is a little *bigger* than the last. The trail spirals outwards, and soon the population is hugging the edges of the triangle, racing from corner to corner: almost all Rock, then almost all Paper, then almost all Scissors, and round again. Look at the right-hand plot. Each species takes turns being almost 100% of the population and almost 0%. And notice how the population lingers longer and longer near each corner, so the "booms" and "busts" get longer each time around.

Mathematically, no species ever reaches exactly zero, so the model says the cycle goes on forever. But in a real, finite population, a species that drops to a tiny fraction can easily be wiped out by plain bad luck. So in this case, co-existence is very fragile.

## Why does it happen? A short proof

There is a lovely little argument that explains all three cases at once. Look at the product of the three shares,

$$
V = x_1 \, x_2 \, x_3 .
$$

This number is largest, $$\tfrac{1}{27}$$, at the centre of the triangle, and it drops to 0 anywhere on the edges. So it works like a "distance from the edges" meter. Using the replicator equation (and a bit of algebra), one can show that

$$
\frac{d}{dt}\ln V = \frac{a-b}{2}\left(3\left(x_1^2+x_2^2+x_3^2\right) - 1\right).
$$

The term in brackets is never negative, and it is zero only at the centre. So the sign of the whole thing is decided by $$a - b$$:

- If $$a > b$$, $$V$$ always increases. The population is pulled away from the edges, towards the centre (**Case 1**).
- If $$a = b$$, $$V$$ never changes. The population is stuck on a loop of constant $$V$$ (**Case 2**).
- If $$a < b$$, $$V$$ always decreases. The population is pushed towards the edges (**Case 3**).

I also checked this numerically. Starting from (0.7, 0.2, 0.1), $$V$$ begins at 0.014. With $$a=2, b=1$$ it climbs to $$\tfrac{1}{27} \approx 0.037$$. With $$a=b=1$$ it stays at 0.014 throughout. With $$a=1, b=2$$ it falls towards 0.

## So how do species co-survive?

Coming back to the question in the title, the rock-paper-scissors game gives a surprisingly clear answer:

1. **Co-existence does not need a winner.** When no strategy beats everyone, every strategy can survive, simply because each one is kept in check by another.
2. **Whether co-existence is stable depends on the balance between gains and losses.** If a win gains more than a loss costs, the cycles calm down and the species settle into a steady balance. If losses hurt more, the cycles grow wilder and wilder, and species spend long stretches on the edge of extinction.
3. **Nobody needs to be rational.** Unlike the prisoners in the Prisoner's Dilemma, none of these "players" are thinking. All of this comes purely from who reproduces faster than average.

There is much more to explore from here, like adding mutations, spatial structure (who meets whom), and finite populations where chance plays a role. But I hope this gives a feel for how a simple one-line equation can produce such different stories.

*If you would like to play with the payoff numbers or starting points yourself, here is the <u><a href="/files/code/replicator_dynamics.py">Python code</a></u> I used to make these animations.*

### References

- J. Maynard Smith and G. R. Price (1973). The logic of animal conflict. *Nature*, 246, 15–18.
- P. D. Taylor and L. B. Jonker (1978). Evolutionarily stable strategies and game dynamics. *Mathematical Biosciences*, 40, 145–156.
- P. Schuster and K. Sigmund (1983). Replicator dynamics. *Journal of Theoretical Biology*, 100, 533–538.
- E. C. Zeeman (1980). Population dynamics from game theory. In *Global Theory of Dynamical Systems*, Lecture Notes in Mathematics 819, Springer.
- B. Sinervo and C. M. Lively (1996). The rock–paper–scissors game and the evolution of alternative male strategies. *Nature*, 380, 240–243.
- B. Kerr, M. A. Riley, M. W. Feldman and B. J. M. Bohannan (2002). Local dispersal promotes biodiversity in a real-life game of rock–paper–scissors. *Nature*, 418, 171–174.
- J. Hofbauer and K. Sigmund (1998). *Evolutionary Games and Population Dynamics*. Cambridge University Press.
