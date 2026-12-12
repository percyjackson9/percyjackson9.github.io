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

Say there are $$n$$ strategies (or species, or types of players), and $$x_i$$ is the fraction of the population playing strategy $$i$$. The fractions are all between 0 and 1 and add up to 1. The pay-off matrix $$A$$ tells us that a strategy-$$i$$ individual meeting a strategy-$$j$$ individual earns $$A_{ij}$$.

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

With three players, any population is just three numbers $$(x_1, x_2, x_3)$$ that add up to 1. There is a neat way to draw all such mixes at once: a triangle, called the **simplex**.

- Each **corner** is a population made up of only one player.
- Each **edge** is a population where one player has vanished and only two remain.
- The **centre** is the perfectly balanced mix $$(\tfrac13, \tfrac13, \tfrac13)$$.
- Every other point inside is some mix of all three. The closer a point is to a corner, the more of that player there is.

As time passes, the population moves around inside this triangle, and the replicator equation tells it which way to go. In the animations below, the faint arrows show the direction the population is pushed at each point, the open circle is where we start, and the purple trail is the path it takes over time. The plot on the right tells the same story as the share of each player over time.

## The game: people versus a virus

Let's put this to work on something we have all lived through: a virus spreading through a population of humans. Our three players are

- **Unvaccinated people,**
- **the Virus,**
- **Vaccinated people.**

Each one beats one of the others and loses to the third:

- **The Virus beats Unvaccinated people.** It can infect them freely.
- **Vaccinated people beat the Virus.** The vaccine blocks it.
- **Unvaccinated people "beat" Vaccinated people.** This one is sneakier. When the virus is rare, skipping the vaccine seems to cost nothing, because everyone else's immunity is protecting you. The unvaccinated get the benefit without paying the cost (the time, the sore arm, the worry about side effects). Economists call this **free-riding**.

Let's say the winner of each encounter gains $$a$$, the loser loses $$b$$, and a tie earns nothing. Ordering the players as (Unvaccinated, Virus, Vaccinated), the pay-off matrix is

$$
A = \begin{pmatrix} 0 & -b & a \\ a & 0 & -b \\ -b & a & 0 \end{pmatrix}.
$$

If this looks familiar, it is exactly the game of **Rock, Paper, Scissors**. Nature plays this game too. In the side-blotched lizard, studied by Barry Sinervo and Curtis Lively (1996), aggressive orange-throated males take over the territories of blue-throated males, the mate-guarding blue-throated males beat the sneaky yellow-throated males, and the yellow-throated "sneakers" steal matings from the busy orange males.

*A quick honest note:* putting people and a virus into one "population" is a cartoon. You can read the Virus share as "how widespread the virus currently is". Real epidemic models are more detailed than this. But the cartoon captures the logic of the cycle very well, and more realistic models of vaccinating behaviour show the same kind of see-saw (Bauch, 2005).

Since nobody beats everyone, there is one natural candidate for a balance: the mix $$(\tfrac13, \tfrac13, \tfrac13)$$, where every player earns exactly the same pay-off, $$\tfrac{a-b}{3}$$. So it is a rest point. The real question is: **if the population starts somewhere else, does it ever get there?**

The surprising answer is that it depends entirely on whether winning gains more than losing costs. To see this, I'll start every simulation from the same population, mostly unvaccinated with a little virus going around (70% Unvaccinated, 20% Virus, 10% Vaccinated), and only change $$a$$ and $$b$$.

### Case 1: wins outweigh losses ($$a = 2,\ b = 1$$)

![Replicator dynamics, Case 1: the population spirals in to a steady balance](/images/blog/virus_stable.gif)

With so many unvaccinated people around, the virus spreads. Seeing the outbreak, more people get vaccinated, and the virus is pushed back. Once the virus is rare, people relax and skip the vaccine, so the unvaccinated share grows again, and the virus gets another chance. The population chases itself around in a circle, but each swing is a little smaller than the last. The trail spirals inwards and settles at the centre. **The virus doesn't disappear, but it is kept in check, and vaccination levels stay steady.**

In fact, this happens from *every* starting point inside the triangle (as long as all three players are present). The balanced point is a **global attractor**.

### Case 2: wins and losses balance ($$a = b = 1$$)

![Replicator dynamics, Case 2: the population loops around the same closed orbit forever](/images/blog/virus_neutral.gif)

This is the zero-sum version of the game: whatever one player wins, the other loses. The cycle of *outbreak → vaccination → complacency → outbreak* is still there, but now the waves neither shrink nor grow. The trail goes around one closed loop and then traces exactly the same loop again, forever. Start a bit closer to the centre and you get gentler waves. Start further away and you get bigger ones.

### Case 3: losses outweigh wins ($$a = 1,\ b = 2$$)

![Replicator dynamics, Case 3: the population spirals outwards and keeps moving around the edges](/images/blog/virus_unstable.gif)

Now every swing is a little *bigger* than the last. The trail spirals outwards, and soon the population is hugging the edges of the triangle, racing from corner to corner: almost everyone unvaccinated, then a huge outbreak, then almost everyone vaccinated, then a long quiet stretch where people forget why they bothered, and round again. Look at the right-hand plot. Each player takes turns being almost everything and almost nothing. And notice how the quiet stretches near each corner get longer and longer, so each new wave comes as more of a surprise.

This boom-and-bust pattern is not just a cartoon. In the 1970s, a scare over the whole-cell pertussis (whooping cough) vaccine in England and Wales led to a sharp drop in vaccination, followed by large whooping cough epidemics. Chris Bauch (2005) showed that a game-theoretic model of people imitating each other's vaccination choices can reproduce this kind of swing.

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

## Vaccines and herd immunity: the Prisoner's Dilemma returns

That free-riding idea deserves a closer look, because it connects straight back to the Prisoner's Dilemma we started with.

**Herd immunity** is what happens when enough people are immune that a virus can no longer find enough new people to infect. Every virus has a number called $$R_0$$, the average number of people one infected person passes it on to in a fully susceptible population. If a fraction $$p$$ of people are vaccinated (with a vaccine that fully protects), each infected person can only pass the virus to about $$R_0(1-p)$$ others. Once that drops below 1, outbreaks fizzle out. So herd immunity needs

$$
p \;\ge\; 1 - \frac{1}{R_0}.
$$

For measles, $$R_0$$ is often quoted at around 12 to 18, which means roughly 92% to 94% of people need to be immune. That's why public health targets for measles are usually around 95%.

Herd immunity protects *everyone*, including people who can't be vaccinated, like newborns or people with weak immune systems. But it creates a dilemma. Think about it from one person's point of view:

- If very few people are vaccinated, the virus is everywhere, so vaccinating is clearly worth it.
- If almost everyone is vaccinated, the virus has nowhere to go, so the *personal* benefit of vaccinating gets very small, and even a tiny perceived risk can seem to outweigh it.

So the more people vaccinate, the less reason each individual feels to vaccinate. Chris Bauch and David Earn (2004) studied exactly this as a game. Here is a simplified version.

There are two strategies, **vaccinate** or **don't**. Let $$r$$ be how risky people *believe* the vaccine is, compared to catching the disease. In a simple model of a disease that keeps circulating, an unvaccinated person eventually catches it with probability

$$
\pi(p) = 1 - \frac{1}{R_0\,(1-p)} \quad \text{(and 0 once herd immunity is reached).}
$$

People look around, see who is doing better, and copy them. That turns out to be the replicator equation again, now with just two strategies:

$$
\frac{dp}{dt} = k\, p\,(1-p)\,\big(\pi(p) - r\big),
$$

where $$k$$ is how quickly people copy each other. Vaccination grows while the risk of infection is bigger than the perceived risk of the vaccine, and shrinks otherwise. It settles where the two are equal:

$$
p^{*} = 1 - \frac{1}{R_0\,(1-r)} \;<\; 1 - \frac{1}{R_0}.
$$

As long as people see *any* risk in the vaccine ($$r > 0$$), the coverage that self-interest settles on is **always below the herd-immunity threshold**. Here is what that looks like for a made-up virus with $$R_0 = 5$$, where people believe the vaccine carries a quarter of the harm of the disease:

![The vaccination game: coverage settles below the herd immunity threshold](/images/blog/vaccination_game.gif)

Herd immunity here needs 80% coverage, but both populations end up at about 73%. The bottom curve starts at 45% and climbs, because with so little vaccination the virus is everywhere. The top curve is the striking one. It starts at 97%, safely inside the herd-immunity zone. But with the disease gone, people see no reason to vaccinate, so they gradually stop, and the population slides back out of herd immunity.

This is the Prisoner's Dilemma all over again. Each person, thinking only of themselves, makes a choice that seems sensible, and together they end up worse off than if they had all cooperated. I want to be clear that this is not an argument against vaccines. Quite the opposite. In reality, approved vaccines carry very small risks compared to the diseases they prevent. It is the *perceived* risk ($$r$$) that drives these choices. The game shows why **trust and good information matter so much**: lowering $$r$$, through clear communication about how safe vaccines are, pushes $$p^{*}$$ up towards the herd-immunity threshold. It also shows why societies use school vaccination requirements and public health campaigns. They change the pay-offs so that the individually sensible choice and the collectively good choice line up again.

## So how do species co-survive?

Coming back to the question in the title, these games give a surprisingly clear answer:

1. **Co-existence does not need a winner.** When no player beats everyone, every player can survive, simply because each one is kept in check by another.
2. **Whether co-existence is stable depends on the balance between gains and losses.** If a win gains more than a loss costs, the cycles calm down and everything settles into a steady balance. If losses hurt more, the cycles grow wilder and wilder, with long quiet stretches broken by huge waves.
3. **Nobody needs to be rational.** None of these "players" are working anything out. All of this comes purely from who does better than average, and who copies whom.
4. **What's best for each can be bad for all.** From prisoners to vaccines, when individuals each chase their own best pay-off, the group can end up somewhere nobody would have chosen.

There is much more to explore from here, like mutations, spatial structure (who meets whom), and small populations where chance plays a big role. But I hope this gives a feel for how a simple one-line equation can tell such different stories.

*If you would like to play with the pay-off numbers or starting points yourself, here is the <u><a href="/files/code/replicator_dynamics.py">Python code</a></u> I used to make these animations.*

### References

- J. Maynard Smith and G. R. Price (1973). The logic of animal conflict. *Nature*, 246, 15–18.
- P. D. Taylor and L. B. Jonker (1978). Evolutionarily stable strategies and game dynamics. *Mathematical Biosciences*, 40, 145–156.
- P. Schuster and K. Sigmund (1983). Replicator dynamics. *Journal of Theoretical Biology*, 100, 533–538.
- E. C. Zeeman (1980). Population dynamics from game theory. In *Global Theory of Dynamical Systems*, Lecture Notes in Mathematics 819, Springer.
- B. Sinervo and C. M. Lively (1996). The rock–paper–scissors game and the evolution of alternative male strategies. *Nature*, 380, 240–243.
- C. T. Bauch and D. J. D. Earn (2004). Vaccination and the theory of games. *Proceedings of the National Academy of Sciences*, 101(36), 13391–13394.
- C. T. Bauch (2005). Imitation dynamics predict vaccinating behaviour. *Proceedings of the Royal Society B*, 272, 1669–1675.
- F. M. Guerra et al. (2017). The basic reproduction number (R0) of measles: a systematic review. *The Lancet Infectious Diseases*, 17(12), e420–e428.
- R. M. Anderson and R. M. May (1991). *Infectious Diseases of Humans: Dynamics and Control*. Oxford University Press.
- J. Hofbauer and K. Sigmund (1998). *Evolutionary Games and Population Dynamics*. Cambridge University Press.
