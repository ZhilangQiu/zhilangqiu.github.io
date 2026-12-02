---
permalink: /
title: "About me"
excerpt: "About me"
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

{% include base_path %}

<p class="page__lead">
Zhilang Qiu, PhD, is a Postdoctoral Research Fellow in the Laboratory for High-Field Imaging and Translational Neuroscience and the Advanced MRI/MRS Core at McLean Hospital / Harvard Medical School.
</p>

<div class="focus">
  <div class="focus__label">Research focus</div>
  <p class="focus__text">I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, with a current focus on glymphatic physiology.</p>
</div>

I entered glymphatic imaging with an established marker, DTI-ALPS, applied across neuropsychiatric disorders. Such diffusion-based markers are indirect, so I am developing more direct and specific MRI measurements of glymphatic physiology, with the long-term aim of applying them in patients with neuropsychiatric disorders.

During my PhD and postdoctoral training I built experience in non-Cartesian acquisition, subspace reconstruction, and quantitative imaging: the tools that such measurements require.

<div class="tag-row">
  <span class="tag">Pulse Sequence Design</span>
  <span class="tag">Image Reconstruction</span>
  <span class="tag">Neuropsychiatric Disorders</span>
  <span class="tag">Glymphatic Imaging</span>
  <span class="tag">Non-Cartesian &amp; Subspace Methods</span>
  <span class="tag">Quantitative MRI</span>
</div>

<p class="link-row">
  <a class="btn-pill" href="{{ base_path }}/cv/"><i class="fas fa-file-alt" aria-hidden="true"></i> CV</a>
  <a class="btn-pill" href="{{ site.author.googlescholar }}"><i class="fas fa-graduation-cap" aria-hidden="true"></i> Google Scholar</a>
  <a class="btn-pill" href="{{ site.author.researchgate }}"><i class="ai ai-researchgate" aria-hidden="true"></i> ResearchGate</a>
  <a class="btn-pill" href="https://www.linkedin.com/in/{{ site.author.linkedin }}"><i class="fab fa-linkedin" aria-hidden="true"></i> LinkedIn</a>
  <a class="btn-pill" href="mailto:{{ site.author.email }}"><i class="fas fa-envelope" aria-hidden="true"></i> Email</a>
</p>

## News

{% include news-list.html limit=4 %}
<p class="more-link"><a href="{{ base_path }}/news/">All news &rarr;</a></p>

## Research

<div class="arc">
  <div class="card arc__step">
    <div class="card__kicker">1 &middot; Entry point</div>
    <h3 class="card__title">Glymphatic imaging with an existing marker</h3>
    <p>DTI-ALPS applied across schizophrenia, bipolar disorder, and depression to characterize glymphatic dysfunction and its age-related trajectories. Manuscript under revision; ISMRM 2026 MR in Psychiatry Study Group Award (second place).</p>
  </div>
  <div class="card arc__step arc__step--now">
    <div class="card__kicker">2 &middot; In development</div>
    <h3 class="card__title">Toward more specific measurements</h3>
    <p>Existing markers are indirect. I am developing new MRI methods for more direct and specific measurement of glymphatic physiology. Details will follow publication.</p>
  </div>
  <div class="card arc__step">
    <div class="card__kicker">3 &middot; Long-term goal</div>
    <h3 class="card__title">From methods to patients</h3>
    <p>Apply these measurements to study glymphatic physiology in patients with neuropsychiatric disorders.</p>
  </div>
</div>

<p class="more-link">Technical foundation: Wave-CAIPI (PhD) and multidimensional MR fingerprinting (postdoc, CWRU). <a href="{{ base_path }}/research/">More on the Research page &rarr;</a></p>

## Experience &amp; Education

<ul class="timeline">
  <li>
    <span class="timeline__date">Mar 2025 &ndash; now</span>
    <div><strong>Postdoctoral Research Fellow</strong><br>McLean Hospital &middot; Department of Psychiatry, Harvard Medical School</div>
  </li>
  <li>
    <span class="timeline__date">Dec 2023 &ndash; Mar 2025</span>
    <div><strong>Research Scientist</strong><br>Department of Biomedical Engineering, Case Western Reserve University</div>
  </li>
  <li>
    <span class="timeline__date">Oct 2021 &ndash; Oct 2023</span>
    <div><strong>Postdoctoral Scholar</strong><br>Department of Biomedical Engineering, Case Western Reserve University</div>
  </li>
  <li>
    <span class="timeline__date">Sep 2015 &ndash; Jun 2021</span>
    <div><strong>PhD, Pattern Recognition and Intelligent Systems</strong><br>University of Chinese Academy of Sciences &middot; research at SIAT, Shenzhen</div>
  </li>
  <li>
    <span class="timeline__date">Sep 2011 &ndash; Jun 2015</span>
    <div><strong>BEng, Biomedical Engineering</strong><br>Southern Medical University, Guangzhou</div>
  </li>
</ul>

## Recent Publications

{% assign pubs = site.publications | sort: "date" | reverse %}
<ul class="pub-list">
  {% for post in pubs limit: 5 %}{% include pub-entry.html %}{% endfor %}
</ul>
<p class="more-link"><a href="{{ base_path }}/publications/">All publications &rarr;</a></p>

## Academic Footprint

{% include footprint.html %}
