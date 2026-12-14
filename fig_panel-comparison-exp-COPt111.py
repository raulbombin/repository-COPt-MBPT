#!/usr/bin/env python3
"""
Fig. 4: transient changes of the CO internal-stretch (IS) mode on Pt(111)
after a 400 nm, 150 fs pump pulse, compared with the SFG experiments of
Watanabe et al. (2010) and Inoue et al. (2012).

    rows:    (a-c) Te, Tl   (d-f) frequency shift   (g-i) linewidth change
    columns: F = 40, 80, 130 J/m^2

Reads   data-simulations/IS_laser_F{040,080,130}_{vertex,novertex}/
        data-exps/
Writes  figures/panel-comparison-exp-COPt111.pdf

Run from anywhere:  python fig_panel_comparison_exp.py
"""
import matplotlib.pyplot as plt

from common import load_simulation, load_exp, set_aps_style, aps_ticks, save

FO40,  EMPPC40  = load_simulation("IS_laser_F040_novertex")
FO80,  EMPPC80  = load_simulation("IS_laser_F080_novertex")
FO130, EMPPC130 = load_simulation("IS_laser_F130_novertex")
_, EMPPC40v  = load_simulation("IS_laser_F040_vertex")
_, EMPPC80v  = load_simulation("IS_laser_F080_vertex")
_, EMPPC130v = load_simulation("IS_laser_F130_vertex")

exp40inoue       = load_exp("inoue-FS-30-40Jm2.dat")
exp40WatanabeFS  = load_exp("watanabe-FS-40Jm2.dat")
exp40WatanabeLW  = load_exp("watanabe-LW-40Jm2.dat")
exp80inoue       = load_exp("inoue-FS-50-80Jm2.dat")
exp80WatanabeFS  = load_exp("Watanabe-FS-80Jm2.dat")
exp80WatanabeLW  = load_exp("watanabe-LW-80Jm2.dat")
exp130inoue      = load_exp("inoue-FS-90-130Jm2.dat")
exp130WatanabeFS = load_exp("Watanabe-FS-130Jm2.dat")
exp130WatanabeLW = load_exp("watanabe-LW-130Jm2.dat")

fs = 10
set_aps_style(fs)
lw_theory = 2.0

# ==========================================================
# Limits and time offsets
# ==========================================================

tmin, tmax = -1.5, 6.0
tempmin, tempmax = 0, 7
minfreq, maxfreq = -20, 4
minwidth, maxwidth = -3, 8

delay = 0.0    # theory
delayI = 0.3     # Inoue, frequency
delayWFS = 0.3   # Watanabe, frequency
delayWLW = delayWFS   # Watanabe, linewidth

exp_style = dict(ms=3, capsize=2, elinewidth=0.8)

# ==========================================================
# Figure
# ==========================================================

fig, ax = plt.subplots(3, 3, figsize=(9.0, 5.0), sharex=True, sharey=False)
plt.subplots_adjust(left=0.10, right=0.99, bottom=0.10, top=0.88,
                    wspace=0.22, hspace=0.05)

ax[0, 0].set_title(r'$F=40$ J/m$^2$')
ax[0, 1].set_title(r'$F=80$ J/m$^2$')
ax[0, 2].set_title(r'$F=130$ J/m$^2$')

# ---------------- Temperatures ----------------
ax[0, 0].plot(EMPPC40[:, 0] - delay, EMPPC40[:, 1] / 1000, lw=2, label=r'$T_e$')
ax[0, 0].plot(EMPPC40[:, 0] - delay, EMPPC40[:, 2] / 1000, lw=2, label=r'$T_l$')
ax[0, 1].plot(EMPPC80[:, 0] - delay, EMPPC80[:, 1] / 1000, lw=2)
ax[0, 1].plot(EMPPC80[:, 0] - delay, EMPPC80[:, 2] / 1000, lw=2)
ax[0, 2].plot(EMPPC130[:, 0] - delay, EMPPC130[:, 1] / 1000, lw=2)
ax[0, 2].plot(EMPPC130[:, 0] - delay, EMPPC130[:, 2] / 1000, lw=2)

# ---------------- Frequency shifts ----------------
# 40 J/m^2
ax[1, 0].plot(FO40[:, 0] - delay,
              FO40[:, 2] - FO40[0, 2] + EMPPC40v[:, 3] - EMPPC40v[0, 3],
              color='k', lw=lw_theory, label='Theory (vertex)')
ax[1, 0].plot(FO40[:, 0] - delay,
              FO40[:, 2] - FO40[0, 2] + EMPPC40[:, 3] - EMPPC40[0, 3],
              color='k', lw=lw_theory, ls='--', label='Theory (no vertex)')
ax[1, 0].errorbar(exp40inoue[:, 0] + delayI,
                  exp40inoue[:, 1] - exp40inoue[0, 1],
                  yerr=1, fmt='o', label='Inoue (2012)', **exp_style)
ax[1, 0].errorbar(exp40WatanabeFS[:, 0] + delayWFS,
                  exp40WatanabeFS[:, 1] - exp40WatanabeFS[0, 1],
                  yerr=1, fmt='s', color='tab:red', label='Watanabe (2010)', **exp_style)

# 80 J/m^2  (offsets and baseline as in the original notebook)
ax[1, 1].plot(FO80[:, 0] - delay,
              FO80[:, 2] - FO80[0, 2] + EMPPC80v[:, 3] - EMPPC80v[0, 3],
              color='k', lw=lw_theory)
ax[1, 1].plot(FO80[:, 0] - delay,
              FO80[:, 2] - FO80[0, 2] + EMPPC80[:, 3] - EMPPC80[0, 3],
              color='k', lw=lw_theory, ls='--')
ax[1, 1].errorbar(exp80inoue[:, 0] + delayI,
                  exp80inoue[:, 1] - exp40inoue[0, 1],
                  yerr=1, fmt='o', **exp_style)
ax[1, 1].errorbar(exp80WatanabeFS[:, 0] + delayWFS,
                  exp80WatanabeFS[:, 1] - exp80WatanabeFS[0, 1],
                  yerr=1, fmt='s', color='tab:red', **exp_style)

# 130 J/m^2  (first-order baseline FO80[0] as in the original notebook)
ax[1, 2].plot(FO130[:, 0] - delay,
              FO130[:, 2] - FO80[0, 2] + EMPPC130v[:, 3] - EMPPC130v[0, 3],
              color='k', lw=lw_theory)
ax[1, 2].plot(FO130[:, 0] - delay,
              FO130[:, 2] - FO80[0, 2] + EMPPC130[:, 3] - EMPPC130[0, 3],
              color='k', lw=lw_theory, ls='--')
ax[1, 2].errorbar(exp130inoue[:, 0] + delayI,
                  exp130inoue[:, 1] - exp130inoue[0, 1],
                  yerr=1, fmt='o', **exp_style)
ax[1, 2].errorbar(exp130WatanabeFS[:, 0] + delayWFS,
                  exp130WatanabeFS[:, 1] - exp130WatanabeFS[0, 1],
                  yerr=1, fmt='s', color='tab:red', **exp_style)

# ---------------- Linewidths ----------------
ax[2, 0].plot(FO40[:, 0] - delay,
              FO40[:, 3] - FO40[0, 3] + EMPPC40v[:, 4] - EMPPC40v[0, 4],
              color='k', lw=lw_theory)
ax[2, 0].plot(FO40[:, 0] - delay,
              FO40[:, 3] - FO40[0, 3] + EMPPC40[:, 4] - EMPPC40[0, 4],
              color='k', lw=lw_theory, ls='--')
ax[2, 0].errorbar(exp40WatanabeLW[:, 0] + delayWLW,
                  exp40WatanabeLW[:, 1] - exp40WatanabeLW[0, 1],
                  yerr=0.5, fmt='s', color='tab:red', **exp_style)

ax[2, 1].plot(FO80[:, 0] - delay,
              FO80[:, 3] - FO80[0, 3] + EMPPC80v[:, 4] - EMPPC80v[0, 4],
              color='k', lw=lw_theory)
ax[2, 1].plot(FO80[:, 0] - delay,
              FO80[:, 3] - FO80[0, 3] + EMPPC80[:, 4] - EMPPC80[0, 4],
              color='k', lw=lw_theory, ls='--')
ax[2, 1].errorbar(exp80WatanabeLW[:, 0] + delayWLW,
                  exp80WatanabeLW[:, 1] - exp80WatanabeLW[0, 1],
                  yerr=0.5, fmt='s', color='tab:red', **exp_style)

ax[2, 2].plot(FO130[:, 0] - delay,
              FO130[:, 3] - FO80[0, 3] + EMPPC130v[:, 4] - EMPPC130v[0, 4],
              color='k', lw=lw_theory)
ax[2, 2].plot(FO130[:, 0] - delay,
              FO130[:, 3] - FO80[0, 3] + EMPPC130[:, 4] - EMPPC130[0, 4],
              color='k', lw=lw_theory, ls='--')
ax[2, 2].errorbar(exp130WatanabeLW[:, 0] + delayWLW,
                  exp130WatanabeLW[:, 1] - exp130WatanabeLW[0, 1],
                  yerr=0.5, fmt='s', color='tab:red', **exp_style)

# ==========================================================
# Limits, ticks, labels
# ==========================================================

for j in range(3):
    ax[0, j].set_ylim(tempmin, tempmax)
ax[1, 0].set_ylim(-9, maxfreq)
ax[1, 1].set_ylim(-15, maxfreq)
ax[1, 2].set_ylim(minfreq, maxfreq)
ax[2, 0].set_ylim(-1.5, 2)
ax[2, 1].set_ylim(minwidth, 5)
ax[2, 2].set_ylim(minwidth, maxwidth)

for a in ax.flat:
    a.set_xlim(tmin, tmax)
    aps_ticks(a)

ax[0, 0].set_ylabel(r'$T$ (10$^3$ K)')
ax[1, 0].set_ylabel(r'$\Delta\omega$ (cm$^{-1}$)')
ax[2, 0].set_ylabel(r'$\Delta\gamma$ (cm$^{-1}$)')
for j in range(3):
    ax[2, j].set_xlabel('Time (ps)')

for lab, axi in zip('abcdefghi', ax.flat):
    axi.text(0.05, 0.93, f'({lab})', transform=axi.transAxes,
             fontsize=fs, va='top')

# ==========================================================
# Legends and save
# ==========================================================

ax[0, 0].legend(frameon=False, loc='upper right')
handles, labels = ax[1, 0].get_legend_handles_labels()
fig.legend(handles, labels, ncol=4, frameon=False, loc='upper center',
           bbox_to_anchor=(0.55, 0.99))

save(fig, "panel-comparison-exp-COPt111.pdf")
