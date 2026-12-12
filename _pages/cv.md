---
layout: archive
title: "Curriculum Vitae"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

For a PDF copy of my CV, <u><a href="https://percyjackson9.github.io/files/Current Targeted CV 2.pdf">click here</a></u>  

Education
======
* **Doctor of Philosophy**, Industrial Engineering — Arizona State University, Tempe, USA (2023)  
  GPA: 4.00/4 · Dissertation: _Exact Optimization Models and Algorithms for Large-scale Location and Interdiction Problems with Underlying Network Structure._
* **Master of Science**, Industrial Engineering — Arizona State University, Tempe, USA (2020)  
  GPA: 3.92/4
* **Bachelor of Engineering**, Production Engineering — Jadavpur University, Kolkata, INDIA (2018)  
  GPA: 8.96/10 (absolute scale), First Class with Honours · Thesis: _A hybrid multi-criteria approach to optimal coal blending._
  
<!--
* **Doctor of Philosophy**, in Industrial Engineering, Arizona State University, 2023 (expected)
  * GPA: 3.92/4 (till Spring 2020)
  * Topic: Large scale optimization of network models using combinatorial algorithms.
* **Bachelor of Engineering**, in Production Engineering, Jadavpur University, 2018
  * GPA : 8.96/10 (absolute scale) First Class with Honours.
  * Thesis: A hybrid multi-criteria approach to optimal coal blending. -->

Experience
======
* **Senior Data Scientist** — Analytics and Innovation, United Airlines, USA (June 2023 - Present)
* **Graduate Researcher** — Department of Industrial Engineering, Arizona State University, USA (May 2019 - May 2023)  
  Topics: Large scale optimization of network models using combinatorial algorithms. · Advisor: Dr. Jorge Sefair.
* **Analytics and Innovation Intern** — Network Strategy and Planning, Analytics and Innovation, United Airlines, USA (May 2022 - Aug 2022)  
  Responsibilities: Explore ways to accelerate existing algorithms for fleet assignment model. · Supervisor: Abhishek Kumar.
* **Summer Research Intern** — Non-oxide Ceramics and Composites Division, CSIR - Central Glass and Ceramic Research Institute, INDIA (May 2017 - July 2017)  
  Project: Study of machinability of sintered alumina and analysis using Grey-Fuzzy logic. · Advisor: Dr. Dipayan Sanyal (email: dsanyal@cgcri.res.in)
* **Undergraduate Researcher** — Department of Production Engineering, Jadavpur University, INDIA (Aug 2015 - Aug 2018)  
  Topics: Modelling and optimisation of advanced machining processes, applications of decision making techniques. · Advisor: Dr. Shankar Chakraborty (email: s_chakraborty00@yahoo.co.in)
* **Undergraduate Researcher** — Department of Mechanical Engineering, Netaji Subhas Engineering College, INDIA (Aug 2015 - Aug 2018)  
  Topics: Optimization of longitudinal fins considering all non-linearity effects. · Advisor: Dr. Debasis Barman (debasis.barman@nsec.ac.in)
* **Industrial Trainee** — Brake Block Manufacturing Plant, Wabtec Texmaco Rail Private Ltd. (June 2016 - July 2016)

Publications
======
<div class="pub-group">
<button type="button" class="collapsible">Book Chapters</button>
<div class="collapsible-content">
  <ol type="1">{% for post in site.publications reversed %}
    {% if post.artag == "book" %}
      {% include archive-single-cv.html %}
    {% endif %}
  {% endfor %}</ol>
</div>
<button type="button" class="collapsible">Journal</button>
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
<button type="button" class="collapsible">Under Review</button>
<div class="collapsible-content">
  <ol type="1">{% for post in site.publications reversed %}
    {% if post.artag == "review" %}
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

Awards & Honours
======
* Recipient of **Engineering Graduate Fellowship** (Spring 2022)  
  For presenting technical presentation at INFORMS Optimization Society Conference, 2022.
* Recipient of **CIDSE Doctoral Fellowship** (Summer 2021)
* Recipient of **CIDSE Doctoral Fellowship** (Summer 2020)
* **University Medal** (Dec 2018) - _Awarded by Jadavpur University_  
  For standing first in order of merit in Production Engineering, at the Bachelor of Engineering Examination, 2018.
* Recipient of **CIDSE Doctoral Fellowship** (2018-2019)
* **Meera Rani Mitra Memorial Award** (Jan 2018) - _Awarded by Alumni Association NCE Bengal and Jadavpur University_  
  For securing highest marks in Production Engineering department, in the third year university examination held in 2017.
* **Indu Bhushan Putatunda and Shanti Sudha Putatunda Memorial Award** (Dec 2016) - _Awarded by Alumni Association NCE Bengal and Jadavpur University_  
  For securing highest marks in Production Engineering department, in the second year university examination held in 2016.
* Recipient of **TATA Steel Millennium Scholarship** (2014-2018)
* **Certificate of Merit** (May 2014) - _Awarded by Kendriya Vidyalaya Sangathan_  
  For securing position in the top 1.5% of K.V.S. students in the All India Senior School Certificate Examination 2014, conducted by CBSE.

Technical Skills
======
Mixed-integer programming, network structures and algorithms, graphs, modeling techniques.

Software Skills
======
* _Optimization_ : CPLEX, Gurobi
* _Programming_ : Python, AMPL, MATLAB, C++, Lindo
* _Statistical Package_ : Minitab, Excel
* _Representation_ : Latex, Origin Pro, Ms Office

<!-- {% include skills.html %} -->


Teaching
======
* **Graduate Teaching Assistant** — School of Computing, Informatics and Decision Systems Engineering, ASU, USA (Aug 2018 - May 2020)  
  IEE 380 - Probability and Statistics for engineering Problem Solving: Spring 2020 and Fall 2019 (Instructor - Dr. Michael Clough); Spring 2019 and Fall 2018 (Instructor - Dr. Linda Chattin).
* **Graduate Teaching Intern** — School of Computing, Informatics and Decision Systems Engineering, ASU, USA (Aug 2019 - Dec 2019)  
  IEE 620 - Optimization I (Advisor - Dr. Jorge Sefair)

Graduate Coursework (some selected)
======
* **Spring 2021:** Computational Statistics (STP 540), Reliability Engineering (IEE 572)
* **Fall 2020:** Combinatorial Algorithms and Intractability (CSE 550), Statistical Learning for Data Mining (IEE 520)
* **Spring 2020:** Modeling with Game Theory (AML 591), Bio-inspired AI and Optimization (IEE 598)
* **Fall 2019:** Foundation of Algorithms (CSE 551), Graph Theory 1 (MAT 516)
* **Spring 2019:** Optimization II (IEE 622), Network Flow and Algorithms (IEE 598), Foundation of Information Systems (IEE 605)
* **Fall 2018:** Optimization I (IEE 620), Probability and Stochastic Processes (IEE 640), Mathematical Statistics (IEE 670)
