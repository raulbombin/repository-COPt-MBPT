#!/usr/bin/env python3
"""
Fig. 3: temperature dependence (Te = Tl = T) of the CO external-stretch (ES)
mode of 0.33 ML CO/Pt(111): (a) frequency shift, (b) total linewidth.
Theory with/without vertex correction, first-order NC ("hot electrons") and
vertex-corrected EMPPC, compared with experiments (Malik, Hoge).

Reads   data-simulations/ES_thermal_{vertex,novertex}/
        data-exps/Exp-ES-*.dat
Writes  figures/COPt111-heatES.pdf

Run from anywhere:  python fig_thermal_ES.py
"""
import numpy as np
import matplotlib.pyplot as plt

from common import (load_simulation, load_exp, set_aps_style, save,
                    EMPPC_MODES, FO_FREQ, FO_WIDTH, EM_FREQ, EM_WIDTH)


def load_thermal(name, modes):
    FO, EM = load_simulation(name, modes)
    # first temperature point of the frequency shift taken from the second one
    FO[0, FO_FREQ] = FO[1, FO_FREQ]
    EM[0, EM_FREQ] = EM[1, EM_FREQ]
    return FO, EM


FOheatES, EMPPCheatES = load_thermal("ES_thermal_novertex", EMPPC_MODES)
_, EMPPCheatESv = load_thermal("ES_thermal_vertex", EMPPC_MODES)

ESFSMalik019ML = load_exp("Exp-ES-FS-Malik-0.19ML.dat")
ESLWMalik019ML = load_exp("Exp-ES-LW-Malik-0.19ML.dat")
ESFSHoge025ML = load_exp("Exp-ES-FS-Hoge-0.25ML.dat")
ESLWHoge025ML = load_exp("Exp-ES-LW-Hoge-0.25ML.dat")

# ==========================================================
# Style
# ==========================================================

set_aps_style(10)
fs = 13
lw = 1
ms = 1
msexpt = 4
colorexp = "green"
lwexp = 1.0 * lw

maxfreq, minfreq = 0.5, -8.5
maxwidth, minwidth = 11, 0.0
tempmax, tempmin = 350, 0

fig, ax = plt.subplots(nrows=2, ncols=1, sharex=True, sharey=False, figsize=(6, 4))
plt.subplots_adjust(hspace=0.0, wspace=0.25)

for a in ax:
    a.tick_params(left=True, right=True, bottom=True, top=True, labelsize=fs)
    a.tick_params(which="both", direction="in")

ax[0].set_yticks(np.arange(minfreq + 0.5, maxfreq, step=2))
ax[0].set_ylim(minfreq, maxfreq)
ax[1].set_yticks(np.arange(0, maxwidth, step=2))
ax[1].set_ylim(minwidth, maxwidth)
ax[1].set_xlim(tempmin, tempmax)

ax[1].tick_params(labelbottom=True, labelsize=fs)
ax[1].set_xlabel(r"T (K)", fontsize=fs)
ax[0].tick_params(labelleft=True, labelsize=fs)
ax[0].set_ylabel(r"$\Delta \omega$(cm$^{-1}$)", fontsize=fs)
ax[1].set_ylabel(r"$ \gamma$(cm$^{-1}$)", fontsize=fs)

# ==========================================================
# Theory
# ==========================================================

T = FOheatES[:, 1]
dFO_w = FOheatES[:, FO_FREQ] - FOheatES[0, FO_FREQ]
dFO_g = FOheatES[:, FO_WIDTH] - FOheatES[0, FO_WIDTH]
g0 = FOheatES[0, FO_WIDTH]                     # zero-temperature linewidth
dEMv_w = EMPPCheatESv[:, EM_FREQ] - EMPPCheatESv[0, EM_FREQ]
dEMv_g = EMPPCheatESv[:, EM_WIDTH] - EMPPCheatESv[0, EM_WIDTH]
dEM_w = EMPPCheatES[:, EM_FREQ] - EMPPCheatES[0, EM_FREQ]
dEM_g = EMPPCheatES[:, EM_WIDTH] - EMPPCheatES[0, EM_WIDTH]

line = dict(marker="s", markersize=ms, lw=2 * lw)

# (a) frequency shift
ax[0].plot(T, dFO_w + dEMv_w, color="black", **line)
ax[0].plot(T, dFO_w + dEM_w, color="black", linestyle="--", **line)
ax[0].plot(T, dFO_w, color="tab:blue", linestyle="-", **line)
ax[0].plot(T, dEMv_w, color="tab:orange", linestyle="-", **line)

# (b) linewidth
ax[1].plot(T, g0 + dFO_g + dEMv_g, color="black", label="Theory vertex", **line)
ax[1].plot(T, g0 + dFO_g + dEM_g, color="black", linestyle="--",
           label="Theory no-vertex", **line)
ax[1].plot(T, g0 + dFO_g, color="tab:blue", linestyle="-", label="hot electrons", **line)
ax[1].plot(T, dEMv_g, color="tab:orange", linestyle="-", label="EMPPC", **line)

# ==========================================================
# Experiments
# ==========================================================

exp = dict(color=colorexp, markersize=msexpt, lw=lwexp, linestyle="dotted")
ax[0].plot(ESFSMalik019ML[:, 0], ESFSMalik019ML[:, 1] - ESFSMalik019ML[0, 1], marker="^",
           label=r"$\rm{Malik\;} \it{et al.} \theta=0.19ML$ ", **exp)
ax[0].plot(ESFSHoge025ML[:, 0], ESFSHoge025ML[:, 1] - ESFSHoge025ML[0, 1], marker="s",
           label=r"$\rm{Hoge\;} \it{et al.} \theta=0.25ML$ ", **exp)
ax[1].plot(ESLWMalik019ML[:, 0], ESLWMalik019ML[:, 1], marker="^", **exp)
ax[1].plot(ESLWHoge025ML[:, 0], ESLWHoge025ML[:, 1], marker="s", **exp)

# ==========================================================
# Legends, panel labels, save
# ==========================================================

leg = dict(frameon=False, ncols=1, handlelength=0.4, markerscale=0.7,
           columnspacing=0.0, handletextpad=0.3, labelspacing=0.2)
ax[0].legend(fontsize=0.8 * fs, loc=(0.08, 0.01), **leg)
ax[1].legend(fontsize=0.68 * fs, loc=(0.08, 0.56), **leg)

for lab, axi in zip(['(a)', '(b)'], ax.flat):
    axi.text(0.016, 0.95, lab, transform=axi.transAxes, va='top', fontsize=fs)

save(fig, "COPt111-heatES.pdf")
