---
layout: archive
title: "CV"
permalink: /cv/
author_profile: true
redirect_from:
  - /resume
---

{% include base_path %}

Education
======
* Ph.D in Government, The University of Essex, 2027 (expected)
* MSc in Philosophy of the Social Sciences, The London School of Economics and Political Science, 2024
* MSc in Philosophy, Science and Religion, The University of Edinburgh, 2023
* Postgraduate Certificate in Philosophy and Ethics, Harvard University, 2022
* B.S. in Economics, The University of Connecticut, 2020


Work experience
======
* Incoming (expected start April 2027): Postdoctoral Research Associate
  * Institute of Political Science, University of Münster
  * Professorship in Political Science with a Focus on International Sustainability
* October 2026 - Present: Fixed-Term Lecturer in Computational Social Science
  * Department of Sociology and Criminology at the University of Essex
    * Autumn 2026
      * Introduction to Social Data Science (SC207, Instructor of Record)
* August 2026 - Present: Mercatus Fellowship
  * The Mercatus Center at George Mason University
    * Applied Mainline Political Economy Track
* July 2026: Teaching Assistant
  * Essex Summer School in Social Science Data Analysis (TA for two courses in 2026)
    * Applied Causal Inference with Observational Data
    * Causal Inference and Experiments in the Social Sciences
* April 2026 - September 2026: Research Assistant
  * Department of Government, University of Essex
    * RA for Tobias Bohmelt's project on global environmental attitudes
* April 2026 - September 2026: Policy Fellowship
  * Council for Countering Online Disinformation (CCOD) 
* January 2026 - Present: Affiliate
  * Hayek Programme at the London School of Economics and Political Science
* December 2025 - Present: Teaching Assistant
  * University College London (UCL) Department of Political Science and School of Public Policy
    * Spring 2027
      * Data Analysis (POLS0010) 
    * Autumn 2026
      * Ethics and Public Policy (POLS0064)
    * Spring 2026
      * Introduction to Quantitative Research Methods (POLS0008)
      * Science, Scientific Discovery and Statistics (POLS0060)
* November 2025 - Present: Research Fellowship
  * Earth System Governance Project
* August 2025 - August 2026: Ronald Coase Fellowship
  * The Mercatus Center at George Mason University
* July 2025 - August 2025: Teaching Assistant
  * Essex Summer School in Social Science Data Analysis (TA for two courses in 2025)
    * Introduction to Quantitative Text Analysis
    * Quantitative Data Analysis and Statistical Graphics with R
* March 2025 - February 2026: Research Associate in Online Moral Contagion at Oxford Internet Institute (OII)
  * Oxford Computational Political Science Group
* September 2023 - June 2024: Frédéric Bastiat Fellowship
  * The Mercatus Center at George Mason University
  
Skills
======
* Programming:
  * R
  * Python
  * LaTeX
* Version Control:
  * GitHub
  * Git
* Other Skills:
  * MS Office


Publications
======
<ul>
  {% for post in site.publications reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}
</ul>

Working Papers
======
<ul>
  {% for post in site.working_papers reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}
</ul>

Talks
======
<ul>
  {% for post in site.talks reversed %}
    {% include archive-single-talk-cv.html %}
  {% endfor %}
</ul>

<!--
Teaching
======
  <ul>{% for post in site.teaching reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
-->
  
Service and leadership
======
  <ul>{% for post in site.service_and_leadership reversed %}
    {% include archive-single-cv.html %}
  {% endfor %}</ul>
