---
layout: archive
title: "Research"
permalink: /research/
author_profile: true
redirect_from:
  - /research
---

My Ph.D. research at Arizona State University (completed in 2023), advised by Dr. Jorge A. Sefair, developed **exact optimization models and algorithms for large-scale location and interdiction problems on networks**. It is summarized in my dissertation, _Exact Optimization Models and Algorithms for Large-scale Location and Interdiction Problems with Underlying Network Structure_.

The work follows two threads that share the same network toolkit:

* **Location: where should limited resources go?** Given a network and a budget, choose where to place sensors so that they capture as much information as possible. In wastewater networks, this means detecting chemical or biological signals and tracing them back to where they came from.
* **Interdiction: how much can an adversary hurt a network?** An attacker with a limited budget weakens parts of a network. How much performance can a user still guarantee, and which parts of the network are most vulnerable?

Across both threads I build mixed-integer programming formulations that exploit the underlying network structure, strengthen them with valid inequalities, speed up branch-and-bound with heuristics and warm starts, and, where possible, design polynomial-time combinatorial algorithms with proofs of correctness.

Two published papers from this work are highlighted below. Each has its own page with a plain-language explanation, and my full publication list is on the [CV](/cv/).

<body>
  <div class="archive__item-title" itemprop="headline">
  <ol type="1">
    {% assign research_items = site.research | sort: "date" | reverse %}
    {% for post in research_items %}
      {% if post.artag=="research" %}
         {% include archive_single_research.html %}
      {% endif %}
    {% endfor %}</ol>
  </div>
</body>
