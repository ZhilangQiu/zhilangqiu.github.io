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
  <p class="focus__text">I develop encoding-efficient MRI acquisition and reconstruction that make subtle brain physiology measurable in patients, beginning with tissue&ndash;CSF water exchange as a window on glymphatic function.</p>
</div>

This builds on a progression in what I encode: space (Wave-CAIPI, PhD), tissue parameters (multidimensional MR fingerprinting, CWRU), and now physiology (McLean Hospital / Harvard Medical School). Long term, I aim to combine glymphatic and metabolic (¹H-MRSI) imaging with neuromodulation to study Alzheimer's disease and schizophrenia.

<div class="tag-row">
  <span class="tag">Wave-CAIPI &amp; Parallel Imaging</span>
  <span class="tag">MR Fingerprinting</span>
  <span class="tag">Subspace Reconstruction</span>
  <span class="tag">Tissue&ndash;CSF Water Exchange</span>
  <span class="tag">Glymphatic MRI</span>
  <span class="tag">MR Spectroscopic Imaging</span>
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

## Research Trajectory

<div class="arc">
  <div class="card arc__step">
    <div class="card__kicker">1 &middot; Space &middot; PhD, SIAT</div>
    <h3 class="card__title">Spatial encoding efficiency: Wave-CAIPI</h3>
    <p>Gradient encoding is fast compared with encoding by repeated RF excitations. Wave-CAIPI exploits this by adding sinusoidal gradients during readout and pairing them with multi-channel receive arrays, spreading aliasing so that parallel imaging stays well conditioned at high acceleration.</p>
    <p>I worked on wave-gradient parameter optimization, wave encoding with virtual conjugate coils, aliasing-free reduced field-of-view imaging, and wave-encoded bSSFP, with applications such as high-resolution vessel wall imaging.</p>
  </div>
  <div class="card arc__step">
    <div class="card__kicker">2 &middot; Tissue parameters &middot; Postdoc, CWRU</div>
    <h3 class="card__title">Multidimensional MR fingerprinting</h3>
    <p>Building on efficient spiral spatial encoding, I moved the encoding effort into the temporal dimension: multidimensional MRF to estimate T1, T2, and diffusion jointly from a single acquisition.</p>
    <p>Key pieces were explicit modeling of motion-induced phase errors in the MRF signal model and self-calibrated subspace reconstruction for heavily undersampled data. A longer-term motivation is joint relaxation&ndash;diffusion quantification for diffusion microstructure imaging.</p>
  </div>
  <div class="card arc__step arc__step--now">
    <div class="card__kicker">3 &middot; Physiology &middot; Now, McLean / HMS</div>
    <h3 class="card__title">Tissue&ndash;CSF exchange, glymphatic and metabolic imaging</h3>
    <p>I am now combining efficient spiral and non-Cartesian spatial encoding, k-t sampling, and subspace reconstruction to capture tissue and CSF signals together and measure tissue&ndash;CSF water exchange, a physiological marker of glymphatic function. This work is in development.</p>
    <p>Alongside it: DTI-ALPS studies of glymphatic function across neuropsychiatric disorders, ³¹P magnetization transfer MRSI for cerebral energy metabolism, and ¹H-MRSI building on the SPICE framework.</p>
  </div>
</div>

<p class="more-link"><a href="{{ base_path }}/research/">More on the Research page &rarr;</a></p>

## Experience &amp; Education

<ul class="timeline">
  <li>
    <span class="timeline__date">2025 &ndash; now</span>
    <div><strong>Postdoctoral Research Fellow</strong><br>McLean Hospital &middot; Department of Psychiatry, Harvard Medical School</div>
  </li>
  <li>
    <span class="timeline__date">2023 &ndash; 2025</span>
    <div><strong>Research Scientist</strong><br>Department of Biomedical Engineering, Case Western Reserve University</div>
  </li>
  <li>
    <span class="timeline__date">2021 &ndash; 2023</span>
    <div><strong>Postdoctoral Scholar</strong><br>Department of Biomedical Engineering, Case Western Reserve University</div>
  </li>
  <li>
    <span class="timeline__date">2015 &ndash; 2021</span>
    <div><strong>PhD, Pattern Recognition and Intelligent Systems</strong><br>University of Chinese Academy of Sciences &middot; research at SIAT, Shenzhen</div>
  </li>
  <li>
    <span class="timeline__date">2011 &ndash; 2015</span>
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
