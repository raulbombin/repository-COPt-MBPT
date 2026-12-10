#!/usr/bin/env python3
"""
Fig. 6: first-order NC (dashed) and EMPPC (coloured, one curve per lattice
temperature Tl) contributions to the frequency shift (top) and linewidth
change (bottom) of the IS mode of 0.33 ML CO/Pt(111) as a function of Te.

Reads   data-simulations/IS_TeTl_map_vertex/
            results_first_order_muT.dat   0 time, 1 Te, 2 freq. shift, 3 linewidth
            modesXX-YY_TlNNNNK.dat        EMPPC of the 12 modes of block XX-YY at
                                          Tl = NNNN K (100, 200, ..., 1300 K);
                                          columns 0 -, 1 Te, 2 -, 3 freq., 4 width
Writes  figures/COPt111-TeTl.pdf

Run from anywhere:  python fig_TeTl.py
"""
import numpy as np
import matplotlib.pyplot as plt

from common import SIM, aps_ticks, save, FO_FREQ, FO_WIDTH, EM_FREQ, EM_WIDTH

DATASET = SIM / "IS_TeTl_map_vertex"
BLOCKS = ["modes01-12", "modes13-24", "modes25-36", "modes37-48", "modes49-60"]
TLS = [100 * i for i in range(1, 14)]          # Tl = 100 ... 1300 K

# ==========================================================
# Data
# ==========================================================

# First-order term (does not depend on Tl)
FO = np.loadtxt(DATASET / "results_first_order_muT.dat")
FO[:, FO_FREQ] = 2.0 * FO[:, FO_FREQ]
FO[:, FO_WIDTH] = -4.0 * FO[:, FO_WIDTH]

# EMPPC: for each Tl, sum the five mode blocks
Te = np.loadtxt(DATASET / f"{BLOCKS[0]}_Tl{TLS[0]:04d}K.dat")[:, 1]
shift, gamma = {}, {}
for Tl in TLS:
    s = np.zeros_like(Te)
    g = np.zeros_like(Te)
    for b in BLOCKS:
        d = np.loadtxt(DATASET / f"{b}_Tl{Tl:04d}K.dat")
        s += 2.0 * d[:, EM_FREQ]
        g += -4.0 * d[:, EM_WIDTH]
    shift[Tl], gamma[Tl] = s, g

# Reference: first Te point of the Tl = 100 K curve
ref_shift = shift[TLS[0]][0]
ref_gamma = gamma[TLS[0]][0]

fo_shift = FO[:, FO_FREQ] - FO[0, FO_FREQ]
fo_gamma = FO[:, FO_WIDTH] - FO[0, FO_WIDTH]

# ==========================================================
# Style
# ==========================================================

fs = 16
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": fs,
    "axes.labelsize": fs,
    "axes.linewidth": 1.0,
    "xtick.labelsize": fs,
    "ytick.labelsize": fs,
    "legend.fontsize": 0.8 * fs,
    "legend.frameon": False,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
})

# ==========================================================
# Figure
# ==========================================================

fig, ax = plt.subplots(2, 1, figsize=(6.8, 6.2), sharex=True)

# First order
ax[0].plot(FO[:, 1], fo_shift, 'k--', lw=2.2, label='First order')
ax[1].plot(FO[:, 1], fo_gamma, 'k--', lw=2.2, label='First order')

# EMPPC, every second Tl (100, 300, ..., 1300 K)
colors = plt.get_cmap('coolwarm')(np.linspace(0, 1, len(TLS)))
for iTl in range(0, len(TLS), 2):
    Tl = TLS[iTl]
    ax[0].plot(Te, shift[Tl] - ref_shift, color=colors[iTl], lw=2.0)
    ax[1].plot(Te, gamma[Tl] - ref_gamma, color=colors[iTl], lw=2.0,
               label=fr'$T_l={Tl}\,\mathrm{{K}}$')

ax[0].set_ylabel(r'$\Delta\omega\;(\mathrm{cm}^{-1})$')
ax[1].set_ylabel(r'$\Delta\gamma\;(\mathrm{cm}^{-1})$')
ax[1].set_xlabel(r'$T_e\;(\mathrm{K})$')

for a in ax:
    aps_ticks(a)
    a.tick_params(which='major', length=6)
    a.tick_params(which='minor', length=3, width=0.8)

ax[1].legend(ncol=2, loc='best', handlelength=2.8)
fig.subplots_adjust(left=0.14, right=0.98, bottom=0.10, top=0.98, hspace=0.04)

save(fig, "COPt111-TeTl.pdf")
