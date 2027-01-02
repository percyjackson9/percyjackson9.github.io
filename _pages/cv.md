---
layout: archive
title: "Curriculum Vitae"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

For a PDF copy of my CV, <u><a href="/files/Ankan_Mitra_CV.pdf">click here</a></u>.

Profile
======
Operations research scientist with a PhD in Industrial Engineering and more than three years of experience building optimization, simulation and machine learning models for airline crew planning. I specialize in large-scale mixed-integer programming, network optimization and fast heuristics.

**Interests:** Combinatorial algorithms, mixed-integer linear programming, network optimization, convex optimization, network interdiction.

Experience
======
* **Senior Data Scientist – Operations Research** — Crew and Catering, Analytics and Innovation, United Airlines, Chicago, IL (June 2023 - Present)  
  _Optimization:_ Built a data-driven mixed-integer linear programming (MILP) model for daily reserve staffing, delivering measurable gains in operational readiness and cost efficiency.  
  _Fast heuristics:_ Designed a heuristic for long-horizon workforce planning that cut solution time by more than 90%.  
  _Predictive modeling:_ Combined machine learning with simulation to forecast crew behavior, producing more realistic estimates than deterministic optimization.  
  _Multi-objective optimization:_ Developing a sequential multi-objective MILP for long-term workforce planning, strengthened by valid inequalities and a fast heuristic. It outperforms a weighted-sum formulation in both speed and solution quality.  
  _Coverage models:_ Developing a MILP-based coverage model for daily crew planning.
* **Analytics and Innovation Intern** — Network Strategy and Planning, United Airlines, Chicago, IL (May 2022 - Aug 2022)  
  Worked with the network strategy team to improve the fleet assignment model, which assigns aircraft to routes, with a focus on reducing its run time.
* **Graduate Researcher** — Department of Industrial Engineering, Arizona State University, Tempe, AZ (May 2019 - May 2023)  
  Developed exact optimization models and combinatorial algorithms for large-scale network problems (see Selected Research Projects). · Advisor: Dr. Jorge A. Sefair
* **Summer Research Intern** — Non-oxide Ceramics and Composites Division, CSIR – Central Glass and Ceramic Research Institute, India (May 2017 - July 2017)  
  Studied the machinability of sintered alumina using grey-fuzzy logic. · Advisor: Dr. Dipayan Sanyal
* **Undergraduate Researcher** — Department of Production Engineering, Jadavpur University, India (Aug 2016 - July 2018)  
  Modeled and optimized advanced machining processes and applied multi-criteria decision-making techniques. · Advisor: Dr. Shankar Chakraborty
* **Undergraduate Researcher** — Department of Mechanical Engineering, Netaji Subhas Engineering College, India (Aug 2015 - July 2018)  
  Optimized longitudinal fins considering all non-linearity effects. · Advisor: Dr. Debasis Barman
* **Industrial Trainee** — Brake Block Manufacturing Plant, Wabtec Texmaco Rail Private Ltd., India (June 2016 - July 2016)

Selected Research Projects
======
* **Wastewater surveillance:** Developed a network-flow MILP to place sensors in wastewater networks, with heuristics used as warm starts. Tested on the wastewater systems of Los Angeles (USA) and Regina (Canada). Published in _IISE Transactions_.
* **Path interdiction:** Co-developed a polynomial-time algorithm, with proof of correctness, for the maximum capacity path interdiction problem with continuous interdiction costs. Published in the _European Journal of Operational Research_.
* **Wireless sensor networks:** Combined branch-and-cut with node heuristics to find optimal sensor locations, and developed new MILP models that account for physical obstacles.
* **Nature reserve design:** Linearized a non-linear compactness metric to select connected and compact wildlife reserves, and devised heuristics to speed up branch-and-cut. Published in the 2023 IISE Annual Conference proceedings.
* **Task scheduling interdiction:** Worked on an improved mathematical model for the service agent–transport agent task scheduling problem. Presented at the INFORMS Annual Meeting 2022.

Education
======
* **Doctor of Philosophy**, Industrial Engineering — Arizona State University, Tempe, AZ, USA (Aug 2018 - May 2023)  
  GPA: 4.0/4 · Dissertation: _Exact Optimization Models and Algorithms for Large-scale Location and Interdiction Problems with Underlying Network Structure._ · Advisor: Dr. Jorge A. Sefair
* **Master of Science**, Industrial Engineering — Arizona State University, Tempe, AZ, USA (Aug 2018 - Dec 2020)  
  GPA: 3.9/4
* **Bachelor of Engineering**, Production Engineering — Jadavpur University, Kolkata, WB, India (Aug 2014 - July 2018)  
  GPA: 8.96/10 · First Class with Honors, ranked 1st in a class of 38 · Thesis: _A hybrid multi-criteria decision-making model for optimal coal blending._

Technical Skills
======
* _Languages:_ Python, SQL (MySQL), MATLAB
* _Solvers:_ CPLEX, Gurobi, AMPL, LINDO
* _Methods:_ Mixed-integer linear programming, valid inequalities, branch-and-cut, multi-objective optimization, heuristics, network algorithms, simulation, machine learning
* _Data and ML:_ Pandas, NumPy, SciPy, scikit-learn
* _Other tools:_ LaTeX, Minitab, OriginPro, Excel

Publications
======
{% assign c = site.data.citations %}**Citations:** {{ c.citations }} total · h-index {{ c.h_index }} · i10-index {{ c.i10_index }} (<a href="{{ c.source_url }}">{{ c.source }}</a>, updated {{ c.updated | date: "%b %-d, %Y" }})

<div class="pub-group">
<button type="button" class="collapsible">Book Chapters</button>
<div class="collapsible-content">
  <ol type="1">{% for post in site.publications reversed %}
    {% if post.artag == "book" %}
      {% include archive-single-cv.html %}
    {% endif %}
  {% endfor %}</ol>
</div>
<button type="button" class="collapsible">Journal Articles</button>
<div class="collapsible-content">
  <ol type="1">{% for post in site.publications reversed %}
    {% if post.artag == "journal" %}
      {% include archive-single-cv.html %}
    {% endif %}
  {% endfor %}</ol>
</div>
<button type="button" class="collapsible">Conference Proceedings</button>
<div class="collapsible-content">
  <ol type="1">{% for post in site.publications reversed %}
    {% if post.artag == "conference" %}
      {% include archive-single-cv.html %}
    {% endif %}
  {% endfor %}</ol>
</div>
</div>
<script>
document.querySelectorAll('.collapsible').forEach(function (btn) {
  btn.addEventListener('click', function () {
    btn.classList.toggle('active');
    var content = btn.nextElementSibling;
    content.style.maxHeight = content.style.maxHeight ? null : content.scrollHeight + 'px';
  });
});
</script>

Talks and Presentations
======
* "The Service Agent-Transport Interdiction Problem", _INFORMS Annual Meeting 2022_, Indianapolis, Indiana (Oct 2022)
* "An Exact Optimization Approach for the Relay Placement Problem in Wireless Sensor Networks", _INFORMS Optimization Society Conference 2022_, Greenville, South Carolina (March 2022)
* "Maximum Capacity Path Interdiction Problem", _INFORMS Annual Meeting 2020_ (Virtual) (Nov 2020)

Teaching Experience
======
* **Graduate Teaching Assistant** — Arizona State University (Aug 2018 - May 2020)  
  IEE 380 – Probability and Statistics for Engineering Problem Solving: Fall 2019 and Spring 2020 (Instructor: Dr. Michael Clough); Fall 2018 and Spring 2019 (Instructor: Dr. Linda Chattin).
* **Teaching Internship** — Arizona State University (Fall 2019)  
  IEE 620 – Optimization I (Instructor: Dr. Jorge Sefair)

Awards and Honors
======
* **Engineering Graduate Fellowship**, Arizona State University (Spring 2022)
* **CIDSE Doctoral Fellowship** (2018–2019, Summer 2020, Summer 2021)  
  School of Computing, Informatics, and Decision Systems Engineering, Arizona State University
* **University Medal**, Jadavpur University (Dec 2018)  
  For standing first in order of merit in Production Engineering at the Bachelor of Engineering Examination, 2018.
* **Meera Rani Mitra Memorial Award**, Alumni Association NCE Bengal and Jadavpur University (Jan 2018)  
  For the highest marks in Production Engineering in the third-year examination, 2017.
* **Indu Bhushan Putatunda and Shanti Sudha Putatunda Memorial Award**, Alumni Association NCE Bengal and Jadavpur University (Dec 2016)  
  For the highest marks in Production Engineering in the second-year examination, 2016.

Relevant Graduate Coursework
======
* _Optimization:_ Optimization I and II, Large Scale Optimization, Network Flows and Algorithms, Operations Research in Healthcare, Modeling with Game Theory
* _Algorithms:_ Foundation of Algorithms, Combinatorial Algorithms and Intractability, Graph Theory I, Bio-inspired Algorithms in AI and Optimization
* _Statistics and ML:_ Statistical Learning for Data Mining, Computational Statistics

Volunteering and Interests
======
* _Volunteering:_ Volunteer and fundraiser, HelpAge India (non-profit), 2 years
* _Hobbies:_ Singing, painting, table tennis, reading novels
