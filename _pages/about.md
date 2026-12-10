---
permalink: /
title: "Zhilang Qiu"
seo_title: "Zhilang Qiu | MR Researcher"
excerpt: "Postdoctoral Research Fellow, McLean Hospital / Harvard Medical School"
description: "Zhilang Qiu, MR researcher at McLean Hospital / Harvard Medical School. I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, with a current focus on glymphatic imaging."
author_profile: false
hide_title: true
redirect_from: 
  - /about/
  - /about.html
---

{% include base_path %}

<header class="hero">
  <img class="hero__photo" src="{{ base_path }}/images/{{ site.author.avatar }}" alt="Portrait of Zhilang Qiu">
  <div class="hero__text">
    <h1 class="hero__name">Zhilang Qiu <span class="hero__cjk" lang="zh-Hans">丘志浪</span></h1>
    <p class="hero__pron">Pronounced <i>JUR-lahng CHYOH</i></p>
    <p class="hero__role">Postdoctoral Research Fellow &middot; McLean Hospital / Harvard Medical School</p>
    <p class="hero__lead">I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, with a current focus on <span class="hero__em">glymphatic imaging</span>.</p>
    <p class="hero__sub">I work in the Laboratory for High-Field Imaging and Translational Neuroscience and the Advanced MRI/MRS Core at McLean Hospital, Belmont, MA.</p>
    <ul class="hero__links">
      <li><a href="{{ site.author.googlescholar }}"><i class="ai ai-google-scholar" aria-hidden="true"></i>Scholar</a></li>
      <li><a href="{{ site.author.pubmed }}"><i class="ai ai-pubmed" aria-hidden="true"></i>PubMed</a></li>
      <li><a href="https://github.com/{{ site.author.github }}"><i class="fab fa-github" aria-hidden="true"></i>GitHub</a></li>
      <li><a href="https://www.linkedin.com/in/{{ site.author.linkedin }}"><i class="fab fa-linkedin" aria-hidden="true"></i>LinkedIn</a></li>
      <li><a href="{{ site.author.researchgate }}"><i class="ai ai-researchgate" aria-hidden="true"></i>ResearchGate</a></li>
      <li><a href="mailto:{{ site.author.email }}"><i class="fas fa-envelope" aria-hidden="true"></i>Email</a></li>
      <li><a href="{{ base_path }}/cv/"><i class="fas fa-file-alt" aria-hidden="true"></i>CV</a></li>
    </ul>
  </div>
</header>

<section class="home-section">
<h2 class="home-section__title">Research</h2>
<p>I entered glymphatic imaging with an established marker, DTI-ALPS, applied across neuropsychiatric disorders. Such diffusion-based markers are indirect, so I am developing more direct and specific MRI measurements of glymphatic physiology, with the long-term aim of applying them in patients with neuropsychiatric disorders.</p>
<p>During my PhD I developed spatial encoding for fast 3D MRI (Wave-CAIPI); as a postdoc, spatiotemporal encoding and subspace reconstruction for quantitative parameter mapping (multidimensional MR fingerprinting): the tools that such measurements require.</p>
<p class="more-link"><a href="{{ base_path }}/research/">Research details &rarr;</a></p>
</section>

<section class="home-section">
<h2 class="home-section__title">News</h2>
{% include news-list.html limit=4 fold=true %}
</section>

<section class="home-section">
<div class="home-section__head">
  <h2 class="home-section__title">Selected Publications</h2>
  <a class="home-section__aside" href="{{ base_path }}/publications/">All publications &rarr;</a>
</div>
{% assign selected = site.publications | where: "selected", true | sort: "date" | reverse %}
<ul class="rail-list pub-list">
  {% for post in selected %}{% include pub-entry.html %}{% endfor %}
</ul>
<p class="list-note"><sup>#</sup> equal contribution</p>
</section>

<section class="home-section">
<div class="home-section__head">
  <h2 class="home-section__title">Presentations</h2>
  <a class="home-section__aside" href="{{ base_path }}/presentations/">All presentations &rarr;</a>
</div>
{% assign talks = site.talks | sort: "date" | reverse %}
<ul class="rail-list talk-list">
  {% for post in talks limit: 5 %}{% include talk-entry.html %}{% endfor %}
</ul>
{% if talks.size > 5 %}
<details class="older">
  <summary>Show older presentations</summary>
  <ul class="rail-list talk-list">
    {% for post in talks offset: 5 %}{% include talk-entry.html %}{% endfor %}
  </ul>
</details>
{% endif %}
</section>

<section class="home-section">
<h2 class="home-section__title">Experience &amp; Education</h2>
<ul class="rail-list">
  <li class="rail"><div class="rail__label"><span class="rail__date">Mar 2025 &ndash; now</span></div>
    <div class="rail__body"><strong>Postdoctoral Research Fellow</strong>, McLean Hospital / Department of Psychiatry, Harvard Medical School</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">Dec 2023 &ndash; Mar 2025</span></div>
    <div class="rail__body"><strong>Research Scientist</strong>, Department of Biomedical Engineering, Case Western Reserve University</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">Oct 2021 &ndash; Oct 2023</span></div>
    <div class="rail__body"><strong>Postdoctoral Scholar</strong>, Department of Biomedical Engineering, Case Western Reserve University</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">Sep 2015 &ndash; Jun 2021</span></div>
    <div class="rail__body"><strong>PhD, Pattern Recognition and Intelligent Systems</strong>, University of Chinese Academy of Sciences<div class="rail__note">Research at the Shenzhen Institutes of Advanced Technology (SIAT), Chinese Academy of Sciences</div></div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">Sep 2011 &ndash; Jun 2015</span></div>
    <div class="rail__body"><strong>BEng, Biomedical Engineering</strong>, Southern Medical University, Guangzhou</div></li>
</ul>
</section>

<section class="home-section">
<h2 class="home-section__title">Awards</h2>
<ul class="rail-list">
  <li class="rail"><div class="rail__label"><span class="rail__date">2026</span></div>
    <div class="rail__body"><strong>Second Place, MR in Psychiatry Study Group Award</strong>, ISMRM</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">2018 &ndash; 2020</span></div>
    <div class="rail__body"><strong>ISMRM Trainee Educational Stipend</strong> (2018, 2019, 2020)</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">2020</span></div>
    <div class="rail__body"><strong>President's Scholarship Special Prize</strong>, Shenzhen Institutes of Advanced Technology, CAS</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">2020</span></div>
    <div class="rail__body"><strong>Director's Innovation Fund Student Award</strong>, Institute of Biomedical and Health Engineering, SIAT</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">2019</span></div>
    <div class="rail__body"><strong>Excellent Student Award</strong>, University of Chinese Academy of Sciences</div></li>
</ul>
</section>

<section class="home-section">
<h2 class="home-section__title">Service</h2>
<ul class="rail-list">
  <li class="rail"><div class="rail__label"><span class="rail__date">Reviewer</span></div>
    <div class="rail__body"><i>Medical Physics</i> (2025), <i>Frontiers in Neurology</i> (2026); ISMRM &amp; ISMRT Annual Meeting abstracts (2023, 2024, 2026)</div></li>
  <li class="rail"><div class="rail__label"><span class="rail__date">Member</span></div>
    <div class="rail__body">International Society for Magnetic Resonance in Medicine (ISMRM), since 2018</div></li>
</ul>
</section>

<section class="home-section">
<h2 class="home-section__title">Academic Footprint</h2>
{% include footprint.html %}
</section>

<section class="home-section">
<h2 class="home-section__title">Beyond Research</h2>
<p>Away from the scanner, you'll most likely find me at a table-tennis table, on a New England trail, or wandering through Boston's museums and parks. I keep a small journal of these outings: <a href="https://zhilangqiu.pages.dev" style="white-space:nowrap"><i>Off the Scanner</i></a>. If you're working on something related, or just want to say hi, <a href="mailto:{{ site.author.email }}">drop me a line</a>.</p>
</section>
