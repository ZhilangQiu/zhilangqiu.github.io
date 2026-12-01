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
  <p class="focus__text">I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, starting with tissue&ndash;CSF water exchange.</p>
</div>

I entered glymphatic imaging with an established marker, DTI-ALPS, applied across neuropsychiatric disorders. Markers like this are indirect and their specificity is debated, so I am developing a more direct measurement of tissue&ndash;CSF water exchange. Long term, I plan to use it to test whether neurostimulation acts on this physiological process in patients, with ¹H-MRSI as a complementary readout.

During my PhD and postdoctoral training I built experience in non-Cartesian acquisition, subspace reconstruction, and quantitative imaging, which is what measuring water exchange accurately requires.

<div class="tag-row">
  <span class="tag">Pulse Sequence Design</span>
  <span class="tag">Image Reconstruction</span>
  <span class="tag">Tissue&ndash;CSF Water Exchange</span>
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
    <h3 class="card__title">A more specific measurement: tissue&ndash;CSF water exchange</h3>
    <p>Existing markers are indirect. I am developing an acquisition and reconstruction approach, combining efficient non-Cartesian encoding, k-t sampling, and subspace reconstruction, that captures tissue and CSF signals together to measure their water exchange more directly.</p>
  </div>
  <div class="card arc__step">
    <div class="card__kicker">3 &middot; Long-term goal</div>
    <h3 class="card__title">Does an intervention act on this process?</h3>
    <p>Use the exchange measurement to test whether neurostimulation changes tissue&ndash;CSF water exchange in patients, with ¹H-MRSI as a complementary readout.</p>
  </div>
</div>

<p class="more-link">Technical foundation: Wave-CAIPI (PhD) and multidimensional MR fingerprinting (postdoc, CWRU). <a href="{{ base_path }}/research/">More on the Research page &rarr;</a></p>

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
