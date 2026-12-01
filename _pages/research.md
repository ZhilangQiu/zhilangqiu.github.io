---
layout: archive
title: "Research"
permalink: /research/
author_profile: true
---

{% include base_path %}

<div class="focus">
  <div class="focus__label">Overall theme</div>
  <p class="focus__text">I develop encoding-efficient MRI acquisition and reconstruction that make subtle brain physiology measurable in patients, beginning with tissue&ndash;CSF water exchange as a window on glymphatic function.</p>
</div>

The thread through my work is what I encode: first space (Wave-CAIPI), then tissue parameters (multidimensional MR fingerprinting), and now physiology. Long term, I aim to combine glymphatic and metabolic imaging with neuromodulation to study Alzheimer's disease and schizophrenia.

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">Current &middot; McLean Hospital / Harvard Medical School</div>
    <h2 class="topic__title">Tissue&ndash;CSF water exchange</h2>
    <p>I am combining efficient spiral and non-Cartesian spatial encoding, k-t sampling, and subspace reconstruction to capture tissue and CSF signals together, with the goal of measuring the rate of water exchange between brain tissue and CSF, a physiological marker of glymphatic function. This work is in development.</p>
  </div>
</section>

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">Current &middot; McLean Hospital / Harvard Medical School</div>
    <h2 class="topic__title">Glymphatic function across neuropsychiatric disorders</h2>
    <p>Using diffusion tensor image analysis along the perivascular space (DTI-ALPS), we characterize glymphatic dysfunction and its age-related trajectories across schizophrenia, bipolar disorder, and depression.</p>
    <p class="topic__links">Related: <a href="{{ base_path }}/talks/2026-ismrm-glymphatic-dti-alps">ISMRM 2026 Power Pitch</a> (Second Place, MR in Psychiatry Study Group Award)</p>
  </div>
</section>

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">Current &middot; McLean Hospital / Harvard Medical School</div>
    <h2 class="topic__title">Metabolic imaging with MR spectroscopic imaging</h2>
    <p>³¹P magnetization transfer MRSI to assess cerebral energy metabolism and metabolic exchange, and ¹H-MRSI building on the SPICE framework, with the aim of pairing metabolic and glymphatic measurements in the same patients.</p>
  </div>
</section>

<section class="topic">
  <figure class="topic__media">
    <video autoplay muted loop playsinline preload="metadata" poster="{{ base_path }}/images/research/mrf.png" aria-label="Animation of MR fingerprinting signal evolutions for white matter, gray matter and CSF under a varying flip-angle train">
      <source src="{{ base_path }}/images/research/mrf.mp4" type="video/mp4">
    </video>
    <figcaption>Schematic simulation (extended phase graphs, FISP): one varying acquisition, three distinct tissue fingerprints.</figcaption>
  </figure>
  <div class="topic__body">
    <div class="card__kicker">Postdoc &middot; Case Western Reserve University</div>
    <h2 class="topic__title">Multidimensional MR fingerprinting</h2>
    <p>Building on efficient spiral spatial encoding, I moved the encoding effort into the temporal dimension: multidimensional MRF that estimates T1, T2, and diffusion jointly from a single acquisition.</p>
    <p>Key pieces were explicit modeling of motion-induced phase errors in the MRF signal model, and self-calibrated subspace reconstruction for heavily undersampled data. A longer-term motivation is joint relaxation&ndash;diffusion quantification for diffusion microstructure imaging.</p>
    <p class="topic__links">Related: <a href="{{ base_path }}/publication/2024-mdmrf-subspace">MRM 2024</a> &middot; <a href="{{ base_path }}/publication/2024-01-01-efficient-pulse-sequence-mrf">MRM 2024 (sequence design)</a> &middot; <a href="{{ base_path }}/talks/2024-ismrm-phase-errors-mrf">ISMRM 2024</a></p>
  </div>
</section>

<section class="topic">
  <figure class="topic__media">
    <video autoplay muted loop playsinline preload="metadata" poster="{{ base_path }}/images/research/wave_caipi.png" aria-label="Animation of the Wave-CAIPI corkscrew k-space trajectory with readout and wave gradient waveforms">
      <source src="{{ base_path }}/images/research/wave_caipi.mp4" type="video/mp4">
    </video>
    <figcaption>Schematic: sinusoidal Gy and Gz during the readout turn each Cartesian line into a corkscrew.</figcaption>
  </figure>
  <div class="topic__body">
    <div class="card__kicker">PhD &middot; SIAT, Chinese Academy of Sciences</div>
    <h2 class="topic__title">Spatial encoding efficiency: Wave-CAIPI</h2>
    <p>Gradient encoding is fast compared with encoding by repeated RF excitations. Wave-CAIPI exploits this by adding sinusoidal gradients during the readout and pairing them with multi-channel receive arrays, spreading aliasing so that parallel imaging stays well conditioned at high acceleration.</p>
    <p>I worked on wave-gradient parameter optimization, wave encoding with virtual conjugate coils, aliasing-free reduced field-of-view imaging, and wave-encoded bSSFP, with applications such as high-resolution vessel wall imaging.</p>
    <p class="topic__links">Related: <a href="{{ base_path }}/publication/2020-wave-caipi-optimization">MRM 2020</a> &middot; <a href="{{ base_path }}/publication/2021-vcc-wave">MRM 2021</a> &middot; <a href="{{ base_path }}/publication/2021-01-01-bssfp-wave-caipi-ieee">IEEE TMI 2021</a> &middot; <a href="{{ base_path }}/publication/2022-aliasing-free-rfov">MRM 2022</a></p>
  </div>
</section>
