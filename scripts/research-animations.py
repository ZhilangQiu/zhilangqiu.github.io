"""Generate the schematic animations on the Research page.

Both are original simulations, not figures from papers:
  wave_caipi.mp4  corkscrew k-space trajectory of Wave-CAIPI with the
                  readout and wave gradient waveforms
  mrf.mp4         MR fingerprinting signal evolutions of three tissues
                  under a varying flip-angle train (EPG simulation, FISP)

Run:  python scripts/research-animations.py images/research
Needs numpy, matplotlib and ffmpeg.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FFMpegWriter

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
OUT.mkdir(parents=True, exist_ok=True)

INK, MUTED, LINE = "#1c2433", "#6b7385", "#e4e7ec"
BLUE, ORANGE, GREEN = "#1f4fbf", "#b5652b", "#1f8a70"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": LINE,
    "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.titlesize": 11, "axes.titlecolor": INK, "figure.facecolor": "white",
})
FPS, DPI = 24, 100


def writer():
    return FFMpegWriter(fps=FPS, codec="libx264",
                        extra_args=["-pix_fmt", "yuv420p", "-crf", "26",
                                    "-preset", "slow", "-movflags", "+faststart"])


# ---------------------------------------------------------------- Wave-CAIPI
def wave_caipi():
    n = 400                               # samples along the readout
    t = np.linspace(0, 1, n)
    cycles = 6
    kx = t - 0.5                          # constant readout gradient
    amp = 0.09                            # wave amplitude in k-space
    dky = amp * np.sin(2 * np.pi * cycles * t)
    dkz = amp * np.cos(2 * np.pi * cycles * t)
    # 2x2 CAIPI-shifted subset of the ky-kz grid
    lines = [(-0.3, -0.3), (0.0, 0.0), (0.3, -0.3), (-0.3, 0.3), (0.3, 0.3)]

    fig = plt.figure(figsize=(8.0, 3.6), dpi=DPI)
    ax3 = fig.add_axes([0.0, 0.02, 0.56, 0.92], projection="3d")
    ax3.set_title("Corkscrew k-space trajectory", pad=0)
    ax3.set_xlabel("kx (readout)"); ax3.set_ylabel("ky"); ax3.set_zlabel("kz")
    ax3.set_xlim(-0.5, 0.5); ax3.set_ylim(-0.5, 0.5); ax3.set_zlim(-0.5, 0.5)
    ax3.set_xticks([]); ax3.set_yticks([]); ax3.set_zticks([])
    for pane in (ax3.xaxis.pane, ax3.yaxis.pane, ax3.zaxis.pane):
        pane.set_facecolor("#f6f8fb"); pane.set_edgecolor(LINE)
    for ky0, kz0 in lines:   # Cartesian reference lines
        ax3.plot(kx, np.full(n, ky0), np.full(n, kz0), color=LINE, lw=1)
    traces = [ax3.plot([], [], [], color=BLUE, lw=1.6)[0] for _ in lines]
    heads = [ax3.plot([], [], [], "o", color=ORANGE, ms=4)[0] for _ in lines]

    axg = [fig.add_axes([0.63, 0.66 - 0.27 * i, 0.34, 0.2]) for i in range(3)]
    waves = [np.ones(n), np.cos(2 * np.pi * cycles * t), -np.sin(2 * np.pi * cycles * t)]
    names = ["Gx", "Gy (wave)", "Gz (wave)"]
    marks = []
    for a, w, name in zip(axg, waves, names):
        a.plot(t, w, color=BLUE if name != "Gx" else MUTED, lw=1.4)
        a.set_ylim(-1.4, 1.4); a.set_xlim(0, 1); a.set_yticks([]); a.set_xticks([])
        a.text(0.01, 1.05, name, transform=a.transAxes, color=INK, fontsize=9)
        for s in ("top", "right"): a.spines[s].set_visible(False)
        marks.append(a.axvline(0, color=ORANGE, lw=1.2))
    axg[-1].set_xlabel("time during readout")

    frames = 96
    w = writer()
    with w.saving(fig, OUT / "wave_caipi.mp4", DPI):
        for f in range(frames):
            m = max(2, int(n * min(1.0, f / (frames * 0.8))))
            for (ky0, kz0), tr, hd in zip(lines, traces, heads):
                tr.set_data_3d(kx[:m], ky0 + dky[:m], kz0 + dkz[:m])
                hd.set_data_3d([kx[m - 1]], [ky0 + dky[m - 1]], [kz0 + dkz[m - 1]])
            for mk in marks: mk.set_xdata([t[m - 1]])
            ax3.view_init(elev=18, azim=-60 + 40 * f / frames)
            w.grab_frame()
        fig.savefig(OUT / "wave_caipi.png", dpi=DPI)
    plt.close(fig)


# ----------------------------------------------------------------------- MRF
def epg_fisp(fa_deg, tr, te, t1, t2, inv=True):
    """Unbalanced-gradient FISP signal via extended phase graphs."""
    nstates = len(fa_deg) + 2
    F = np.zeros((3, nstates), dtype=complex)   # rows: F+, F-, Z
    F[2, 0] = -1.0 if inv else 1.0
    e1, e2 = np.exp(-tr / t1), np.exp(-tr / t2)
    sig = np.zeros(len(fa_deg))
    for i, a in enumerate(np.deg2rad(fa_deg)):
        c, s = np.cos(a / 2) ** 2, np.sin(a / 2) ** 2
        R = np.array([[c, s, -1j * np.sin(a)],
                      [s, c, 1j * np.sin(a)],
                      [-0.5j * np.sin(a), 0.5j * np.sin(a), np.cos(a)]])
        F = R @ F
        sig[i] = abs(F[0, 0]) * np.exp(-te / t2)
        F[0:2] *= e2                              # relaxation over TR
        F[2] *= e1; F[2, 0] += 1 - e1
        F[0] = np.roll(F[0], 1); F[0, 0] = np.conj(F[1, 1])   # dephasing
        F[1] = np.roll(F[1], -1); F[1, -1] = 0
    return sig


def mrf():
    n = 600
    k = np.arange(n)
    fa = 10 + 50 * np.abs(np.sin(np.pi * k / 250)) * (k % 250 < 200)
    tissues = [("White matter", 830, 80, BLUE), ("Gray matter", 1330, 110, ORANGE),
               ("CSF", 4000, 1500, GREEN)]
    sigs = [epg_fisp(fa, 12.0, 2.0, t1, t2) for _, t1, t2, _ in tissues]
    vmax = max(s.max() for s in sigs) * 1.1

    fig = plt.figure(figsize=(8.0, 3.6), dpi=DPI)
    axf = fig.add_axes([0.07, 0.68, 0.9, 0.22])
    axs = fig.add_axes([0.07, 0.14, 0.9, 0.46])
    axf.fill_between(k, fa, color="#dfe6f6"); axf.plot(k, fa, color=BLUE, lw=1)
    axf.set_xlim(0, n); axf.set_ylim(0, 70); axf.set_xticks([])
    axf.set_ylabel("flip (deg)")
    axf.set_title("MR fingerprinting: a varying acquisition gives each tissue its own signal", loc="left")
    axs.set_xlim(0, n); axs.set_ylim(0, vmax)
    axs.set_xlabel("time point (TR index)"); axs.set_ylabel("|signal|"); axs.set_yticks([])
    for a in (axf, axs):
        for s in ("top", "right"): a.spines[s].set_visible(False)
    lines = [axs.plot([], [], color=c, lw=1.3, label=f"{nm}  T1 {t1} / T2 {t2} ms")[0]
             for nm, t1, t2, c in tissues]
    axs.legend(loc="upper right", frameon=False, fontsize=8.5)
    mark = axf.axvline(0, color=ORANGE, lw=1.2)

    frames = 96
    w = writer()
    with w.saving(fig, OUT / "mrf.mp4", DPI):
        for f in range(frames):
            m = max(2, int(n * min(1.0, f / (frames * 0.8))))
            for ln, s in zip(lines, sigs): ln.set_data(k[:m], s[:m])
            mark.set_xdata([m])
            w.grab_frame()
        fig.savefig(OUT / "mrf.png", dpi=DPI)
    plt.close(fig)


if __name__ == "__main__":
    wave_caipi()
    mrf()
