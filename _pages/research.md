---
layout: archive
title: "Research"
permalink: /research/
author_profile: true
---

{% include base_path %}

<div class="focus">
  <div class="focus__label">Overall theme</div>
  <p class="focus__text">I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, starting with tissue&ndash;CSF water exchange.</p>
</div>

I entered glymphatic imaging with an established marker, DTI-ALPS, applied across neuropsychiatric disorders. Such diffusion-based markers are indirect, so I am developing a more direct measurement of tissue&ndash;CSF water exchange. Long term, I plan to use it to test whether neurostimulation acts on this physiological process in patients, with ¹H-MRSI as a complementary readout.

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">1 &middot; Entry point &middot; McLean Hospital / Harvard Medical School</div>
    <h2 class="topic__title">Glymphatic imaging with an existing marker</h2>
    <p>Using diffusion tensor image analysis along the perivascular space (DTI-ALPS), we characterize glymphatic dysfunction and its age-related trajectories across schizophrenia, bipolar disorder, and depression. DTI-ALPS is an established but indirect, diffusion-based marker; this motivates the next step.</p>
    <p class="topic__links">Status: manuscript under revision. Related: <a href="{{ base_path }}/talks/2026-ismrm-glymphatic-dti-alps">ISMRM 2026 Power Pitch</a> (Second Place, MR in Psychiatry Study Group Award)</p>
  </div>
</section>

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">2 &middot; In development &middot; McLean Hospital / Harvard Medical School</div>
    <h2 class="topic__title">A more specific measurement: tissue&ndash;CSF water exchange</h2>
    <p>I am developing a more direct measurement of the water exchange between brain tissue and CSF. Methodological details will follow publication.</p>
  </div>
</section>

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">3 &middot; Long-term goal</div>
    <h2 class="topic__title">Does an intervention act on this process?</h2>
    <p>With a direct exchange measurement in hand, the aim is to test whether neurostimulation changes tissue&ndash;CSF water exchange in patients, with ¹H-MRSI (building on the SPICE framework) as a complementary readout.</p>
  </div>
</section>

<h2 class="foundation__title">Technical foundation</h2>

<p>During my PhD and postdoctoral training I built experience in non-Cartesian acquisition, subspace reconstruction, and quantitative imaging: the tools that measuring water exchange accurately requires.</p>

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

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">Other ongoing work</div>
    <p>³¹P magnetization transfer MR spectroscopic imaging to assess cerebral energy metabolism and metabolic exchange.</p>
  </div>
</section>
