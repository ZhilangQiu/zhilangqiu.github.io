---
layout: archive
title: "Research"
permalink: /research/
author_profile: false
---

{% include base_path %}

<div class="focus">
  <div class="focus__label">Overall theme</div>
  <p class="focus__text">I design MRI pulse sequences and image reconstruction methods to measure subtle physiological signals in the brain, with a current focus on <span class="hero__em">glymphatic imaging</span>.</p>
</div>

I entered glymphatic imaging with an established marker, DTI-ALPS, applied across neuropsychiatric disorders. Such diffusion-based markers are indirect, so I am developing more direct and specific MRI measurements of glymphatic physiology, with the long-term aim of applying them in patients with neuropsychiatric disorders.

<section class="topic">
  <div class="topic__body">
    <div class="card__kicker">1 &middot; Entry point &middot; McLean Hospital / Harvard Medical School</div>
    <h2 class="topic__title">Glymphatic imaging with an existing marker</h2>
    <p>Alzheimer's disease and schizophrenia share overlapping mechanisms of cognitive impairment, and impaired brain waste clearance (glymphatic dysfunction) is a candidate contributor. Using diffusion tensor image analysis along the perivascular space (DTI-ALPS), we compared glymphatic function across the lifespan in healthy controls and four clinical groups: clinical high risk (CHR) for psychosis, first-episode psychosis (FEP), chronic schizophrenia, and Alzheimer's disease.</p>
    <ul class="findings">
      <li><strong>Global decline:</strong> the ALPS index fell with age in every group, most steeply in Alzheimer's disease.</li>
      <li><strong>Schizophrenia:</strong> an early, steep decline followed by a plateau, consistent with neurodevelopmental vulnerability.</li>
      <li><strong>Alzheimer's disease:</strong> a continuous, rapid decline, consistent with ongoing neurodegeneration.</li>
      <li><strong>Clinical high risk:</strong> an intermediate pattern between controls and the clinical groups.</li>
    </ul>
    <p>Glymphatic dysfunction may be a shared mechanism with disease-specific timing. DTI-ALPS, however, is an indirect, diffusion-based marker, which motivates the next step.</p>
    <p class="topic__links">ISMRM 2026, program #551-03-006 (Power Pitch; Second Place, MR in Psychiatry Study Group Award). <a href="{{ base_path }}/talks/2026-ismrm-glymphatic-dti-alps">Talk details</a></p>
  </div>
  <div class="topic__media">
  <figure class="topic__figure">
    <a href="{{ base_path }}/images/research/dti_alps_age.png"><img src="{{ base_path }}/images/research/dti_alps_age.png" loading="lazy" alt="Scatter plot of DTI-ALPS index versus age with fitted trajectories and confidence bands for healthy controls, clinical high risk, schizophrenia and Alzheimer's disease"></a>
    <figcaption>DTI-ALPS index versus age with fitted lifespan trajectories (shaded: confidence bands) for healthy controls (HC), clinical high risk for psychosis (CHR), schizophrenia (SZ; first-episode psychosis and chronic schizophrenia), and Alzheimer's disease (AD). Qiu Z, Wang C, Weerasekera A, Ameer MR, Stein A, &Ouml;ng&uuml;r D, Du F. ISMRM 2026, #551-03-006.</figcaption>
  </figure>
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

<p>My training has centred on encoding efficiency: getting more information from each unit of scan time. During my PhD I worked on spatial encoding for fast 3D MRI; as a postdoc I extended this to spatiotemporal encoding, carried through to quantitative parameter maps. Subtle, dynamic physiological signals such as glymphatic flow demand both.</p>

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
    <h2 class="topic__title">Spatiotemporal encoding for quantitative MRI</h2>
    <p>As a postdoc I moved the encoding effort into time. In MR fingerprinting, a varying acquisition makes each tissue's signal evolution a fingerprint of its physical properties. The work ran from acquisition to measurement, using data where the physics model falls short and the model where it holds:</p>
    <ul class="findings">
      <li><strong>Reconstruction:</strong> heavily undersampled spiral data are reconstructed in a low-dimensional temporal subspace, with data-driven steps handling what the signal model does not capture, such as motion.</li>
      <li><strong>Quantification:</strong> the cleaned signal evolutions are then matched to a physics-based dictionary to produce parameter maps.</li>
      <li><strong>Measured maps:</strong> in multidimensional MRF, T1, T2, and diffusion (ADC) maps come jointly from a single scan, with motion-induced phase errors corrected so that no pulsation gating is needed.</li>
    </ul>
    <p>A longer-term motivation is joint relaxation&ndash;diffusion quantification for diffusion microstructure imaging.</p>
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
    <h2 class="topic__title">Fast 3D MRI through efficient spatial encoding</h2>
    <p>My PhD asked how far spatial encoding can be pushed, building up in layers:</p>
    <ul class="findings">
      <li><strong>3D over 2D:</strong> volumetric imaging gives higher SNR efficiency and isotropic resolution, and a second phase-encoding dimension in which to distribute undersampling.</li>
      <li><strong>Efficient non-Cartesian sampling:</strong> Wave-CAIPI adds sinusoidal gradients during the readout, turning each line into a corkscrew at no extra scan time.</li>
      <li><strong>Coil sensitivity:</strong> paired with multi-channel arrays, wave encoding spreads aliasing in all three dimensions, keeping parallel imaging well conditioned at high acceleration; I optimized the wave-gradient parameters for this.</li>
      <li><strong>Prior knowledge:</strong> VCC-Wave adds a smooth-phase prior through virtual conjugate coils, gaining encoding power without acquiring more data.</li>
    </ul>
    <p>I also applied wave encoding to aliasing-free reduced field-of-view imaging and to bSSFP, with applications such as high-resolution vessel wall imaging.</p>
    <p class="topic__links">Related: <a href="{{ base_path }}/publication/2020-wave-caipi-optimization">MRM 2020</a> &middot; <a href="{{ base_path }}/publication/2021-vcc-wave">MRM 2021</a> &middot; <a href="{{ base_path }}/publication/2021-01-01-bssfp-wave-caipi-ieee">IEEE TMI 2021</a> &middot; <a href="{{ base_path }}/publication/2022-aliasing-free-rfov">MRM 2022</a></p>
  </div>
</section>

<section class="topic topic--text">
  <div class="topic__body">
    <div class="card__kicker">Other ongoing work</div>
    <p>³¹P magnetization transfer MR spectroscopic imaging to assess cerebral energy metabolism and metabolic exchange.</p>
  </div>
</section>
