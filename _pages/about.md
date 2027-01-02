---
permalink: /
title: "About Me"
excerpt: "About me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---
I'm a Senior Data Scientist in Operations Research at **United Airlines** in Chicago, on the Crew and Catering team within the Analytics and Innovation division. Since 2023 I've been building optimization, simulation and machine learning models for airline crew planning. These include mixed-integer programs for daily reserve staffing, fast heuristics for long-horizon workforce planning (one cut solution time by more than 90%), and models that combine machine learning with simulation to forecast crew behavior. More recently I've been developing multi-objective models for long-term workforce planning and coverage models for daily crew planning.

Before joining United full time, I earned my Ph.D. in Industrial Engineering from **Arizona State University** in 2023, advised by Dr. Jorge A. Sefair. My dissertation developed exact optimization models and algorithms for large-scale location and interdiction problems on networks, with applications in wastewater surveillance, wireless sensor networks and transportation. This work led to papers in the _European Journal of Operational Research_ and _IISE Transactions_ (see [Research](/research/)). In the summer of 2022, I interned with United's Network Strategy and Planning team, working on speeding up the fleet assignment model.

I did my Bachelor's in Production Engineering at **Jadavpur University** (2018), where I graduated first in my class and worked with Dr. Shankar Chakraborty on optimization and multi-criteria decision making. My interests are in combinatorial algorithms, mixed-integer programming and network optimization. Outside work, I sing, sketch, take photographs and play table tennis, and lately I have been learning the piano and looking after a few houseplants (more on my [Hobbies](/extrac/) page).

{% include citations.html %}

<h2 class="news-heading">Recent Developments</h2>
<ul class="news-list">
  {% for post in site.news reversed %}
  <li class="news-item">
    <div class="news-meta"><span class="news-date">{{ post.day }} {{ post.month }} {{ post.year }}</span><span class="news-tag">{{ post.title }}</span></div>
    <p class="news-text">{{ post.excerpt }}</p>
  </li>
  {% endfor %}
</ul>



<!--
<body>
<iframe src="https://www.linkedin.com/embed/feed/update/urn:li:share:6927022862142758912" height="871" width="504" frameborder="0" allowfullscreen="" title="Embedded post"></iframe>
</body> -->
