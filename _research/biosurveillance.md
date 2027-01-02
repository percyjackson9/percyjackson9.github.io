---
title: "Biosurveillance in Wastewater Networks"
collection: research
artag: "research"
permalink: /research/biosurveillance
date: 2025-01-06
abstract: "This work presents an exact approach based on mixed-integer programming to optimize sensor placement in a wastewater network. The primary goal is to maximize the amount of information captured from the network while narrowing down the potential geographical sources of chemical or biological markers (i.e., signals). We use the wastewater systems of Los Angeles (USA) and Regina (Canada) to demonstrate the scalability of our approach in realistic scenarios and how it can enhance stakeholders’ ability to identify emerging threats or assess the effectiveness of strategic interventions post-deployment."
citation: 'A. Mitra, J. A. Sefair, T. H. Grubesic, E. Helderop, J. R. Nelson, E. J. Bienenstock, A. Palladino, A. Valenti and J. Mertens (2025). An optimization approach for biosurveillance in wastewater networks. <i>IISE Transactions</i>, 57(10), 1182–1197.'
---

<u><a href="https://doi.org/10.1080/24725854.2024.2432410">Read the paper (DOI)</a></u>

Abstract
====
Biosurveillance is the ongoing systematic collection, analysis, and interpretation of biospheric data essential to planning, implementing, and evaluating national security interests. Biosurveillance efforts often focus on disease activity and threats to human, animal, or plant health to improve situational awareness of and early warnings of disease emergence or activity. Wastewater-based epidemiology is an important subdomain of biosurveillance that monitors the consumption of, or exposure to, chemicals and pathogens at the community/population level. However, ecological, environmental, economic, cultural, and political variability yields an asymmetric landscape of threats, subsequent exposure(s), and community burden. This work presents an exact approach based on mixed-integer programming to optimize sensor placement in a wastewater network. The primary goal is to maximize the amount of information captured from the network while narrowing down the potential geographical sources of chemical or biological markers (i.e., signals). We use the wastewater systems of Los Angeles (USA) and Regina (Canada) to demonstrate the scalability of our approach in realistic scenarios and how it can enhance stakeholders’ ability to identify emerging threats or assess the effectiveness of strategic interventions post-deployment.

## The idea in plain words

Everything a community flushes away travels through the sewer system, and it carries traces of what people have been exposed to: viruses, bacteria, drugs and other chemicals. Testing wastewater is therefore a cheap way to keep an eye on the health of a whole population at once. This is called **wastewater-based epidemiology**, and it became familiar to many people during the COVID-19 pandemic.

A sewer network is a mostly tree-shaped system of pipes that merge as they flow toward a treatment plant. A sample taken at the treatment plant tells you *that* something is present somewhere in the city, but not *where* it came from. To narrow that down you need sensors, or sampling points, further upstream. Each one "sees" everything that flows past it from the neighborhoods above.

Sensors cost money, so a city can only place a limited number of them. That raises the question this paper answers: **where should those sensors go?** A good placement should:

1. **Capture as much of the network's flow as possible**, so that few signals go unnoticed, and
2. **Narrow down where a signal came from**, so that when a sensor detects something, the set of neighborhoods that could have produced it is as small as possible.

These two goals pull in different directions. Placing sensors far downstream covers a lot of flow, but each detection then points to a huge area. Placing them upstream pinpoints sources well, but misses everything else.

## How we solve it

We model the wastewater system as a directed network, where flow moves from neighborhoods through pipes toward the outlet, and formulate sensor placement as a **mixed-integer program** built on the network's flow structure (a *flow covering* approach). Solving it *exactly* gives a placement that is provably optimal for the model, rather than one that is merely good. To keep realistic, city-scale instances tractable, we use fast **heuristics to produce high-quality starting solutions** (warm starts) for the solver.

## Case studies

We tested the approach on the wastewater systems of **Los Angeles, USA** and **Regina, Canada**. These two very different cities show that the method scales to realistic networks, and that the resulting placements can help public health agencies and other stakeholders spot emerging threats early, and judge afterwards whether an intervention has worked.

## Why it matters

Wastewater monitoring is becoming a standard public health tool, but its value depends heavily on *where* samples are taken. An exact optimization model gives decision-makers a transparent way to trade off coverage against the ability to localize a source, and to see exactly what each additional sensor buys them.

Acknowledgement
====
This work was supported in part by the National Science Foundation (award 2039917).

How to cite
====
```
@article{mitra2025biosurveillance,
  title   = {An optimization approach for biosurveillance in wastewater networks},
  author  = {Mitra, Ankan and Sefair, Jorge A. and Grubesic, Tony H. and Helderop, Edward
             and Nelson, Jake R. and Bienenstock, Elisa J. and Palladino, Anthony
             and Valenti, Andrew and Mertens, Julia},
  journal = {IISE Transactions},
  volume  = {57},
  number  = {10},
  pages   = {1182--1197},
  year    = {2025},
  doi     = {10.1080/24725854.2024.2432410}
}
```
