---
layout: archive
title: "Research"
permalink: /research/
author_profile: false
---

{% include base_path %}

<div class="focus">
  <div class="focus__label">Overall theme</div>
  <p class="focus__text">I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, with a current focus on glymphatic imaging.</p>
</div>

I entered glymphatic imaging with an established marker, DTI-ALPS, applied across neuropsychiatric disorders. Such diffusion-based markers are indirect, so I am developing more direct and specific MRI measurements of glymphatic physiology, with the long-term aim of applying them in patients with neuropsychiatric disorders.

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
    <h2 class="topic__title">Toward more specific measurements</h2>
    <p>I am developing new MRI methods for more direct and specific measurement of glymphatic physiology. Details will follow publication.</p>
  </div>
</section>

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">3 &middot; Long-term goal</div>
    <h2 class="topic__title">From methods to patients</h2>
    <p>The long-term aim is to apply these measurements to study glymphatic physiology in patients with neuropsychiatric disorders.</p>
  </div>
</section>

<h2 class="foundation__title">Technical foundation</h2>

<p>During my PhD and postdoctoral training I built experience in non-Cartesian acquisition, subspace reconstruction, and quantitative imaging: the tools that such measurements require.</p>

<p class="topic__links">Software: <a href="https://github.com/ZhilangQiu/VCC-Wave">VCC-Wave</a> (MATLAB reconstruction code for wave encoding with virtual conjugate coils, MRM 2021).</p>

<section class="topic">
  <div class="topic__media">
  <figure class="topic__figure">
    <a href="{{ base_path }}/images/research/mdmrf_fig6.jpg"><img src="{{ base_path }}/images/research/mdmrf_fig6.jpg" loading="lazy" alt="In vivo T1, T2 and ADC maps from multidimensional MRF without pulsation gating: before correction, after phase-error correction, and reference"></a>
    <figcaption>In vivo T1, T2, and ADC maps from a single mdMRF scan without pulsation gating. Phase-error correction removes the shading artifacts in the ADC map (middle row; reference in bottom row). Reproduced from Qiu et al., <a href="https://doi.org/10.1002/mrm.29969"><i>Magn Reson Med</i> 2024;91:1978&ndash;1993</a>, Figure 6, under the <a href="https://creativecommons.org/licenses/by/4.0/">CC BY</a> license.</figcaption>
  </figure>
  <figure class="topic__anim">
    <video autoplay muted loop playsinline preload="metadata" poster="{{ base_path }}/images/research/mrf.png" aria-label="Animation of MR fingerprinting signal evolutions for white matter, gray matter and CSF under a varying flip-angle train">
      <source src="{{ base_path }}/images/research/mrf.mp4" type="video/mp4">
    </video>
    <figcaption>Schematic simulation (extended phase graphs, FISP): one varying acquisition, three distinct tissue fingerprints.</figcaption>
  </figure>
  </div>
  <div class="topic__body">
    <div class="card__kicker">Postdoc &middot; Case Western Reserve University</div>
    <h2 class="topic__title">Multidimensional MR fingerprinting</h2>
    <p>Building on efficient spiral spatial encoding, I moved the encoding effort into the temporal dimension: multidimensional MRF that estimates T1, T2, and diffusion jointly from a single acquisition.</p>
    <p>Key pieces were explicit modeling of motion-induced phase errors in the MRF signal model, and self-calibrated subspace reconstruction for heavily undersampled data. A longer-term motivation is joint relaxation&ndash;diffusion quantification for diffusion microstructure imaging.</p>
    <p class="topic__links">Related: <a href="{{ base_path }}/publication/2024-mdmrf-subspace">MRM 2024</a> &middot; <a href="{{ base_path }}/publication/2024-01-01-efficient-pulse-sequence-mrf">MRM 2024 (sequence design)</a> &middot; <a href="{{ base_path }}/talks/2024-ismrm-phase-errors-mrf">ISMRM 2024</a></p>
  </div>
</section>

<section class="topic">
  <div class="topic__media">
  <figure class="topic__figure">
    <a href="{{ base_path }}/images/research/vcc_wave_fig6.jpg"><img src="{{ base_path }}/images/research/vcc_wave_fig6.jpg" loading="lazy" alt="Human-brain 2D GRE at R = 6 with 24-channel coils: reconstructions and g-factor maps for SENSE, Wave, VCC-ESPIRiT and VCC-Wave"></a>
    <figcaption>Human brain, 2D GRE, 24-channel coil, R<sub>y</sub> = 6, high readout bandwidth: reconstructions (left) and g-factor maps (right). VCC-Wave reaches the lowest g-factor (mean 1.76, max 3.21). From Qiu et al., <a href="https://doi.org/10.1002/mrm.28803"><i>Magn Reson Med</i> 2021;86:1345&ndash;1359</a>, Figure 6. &copy; 2021 International Society for Magnetic Resonance in Medicine.</figcaption>
  </figure>
  <figure class="topic__anim">
    <video autoplay muted loop playsinline preload="metadata" poster="{{ base_path }}/images/research/wave_caipi.png" aria-label="Animation of the Wave-CAIPI corkscrew k-space trajectory with readout and wave gradient waveforms">
      <source src="{{ base_path }}/images/research/wave_caipi.mp4" type="video/mp4">
    </video>
    <figcaption>Schematic: sinusoidal Gy and Gz during the readout turn each Cartesian line into a corkscrew.</figcaption>
  </figure>
  </div>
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
