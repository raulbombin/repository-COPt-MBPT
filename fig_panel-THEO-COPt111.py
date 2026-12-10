#!/usr/bin/env python3
"""
Fig. 5: decomposition of the transient IS-mode changes of CO/Pt(111) into
the first-order nonadiabatic coupling (NC) and the vertex-corrected EMPPC
term, for a 400 nm, 150 fs pump pulse.

    rows:    (a-c) Te, Tl   (d-f) frequency shift   (g-i) linewidth change
    columns: F = 40, 80, 130 J/m^2

Reads   data-simulations/IS_laser_F{040,080,130}_vertex/
Writes  figures/panel-THEO-COPt111.pdf

Run from anywhere:  python fig_panel_theo.py
"""
import matplotlib.pyplot as plt

from common import (load_simulation, set_aps_style, aps_ticks, save,
                    FO_FREQ, FO_WIDTH, EM_FREQ, EM_WIDTH)

# The first-order term does not depend on the vertex correction, so FO is
# taken from the same (vertex) run as the EMPPC term.
FO40,  EMPPC40v  = load_simulation("IS_laser_F040_vertex")
FO80,  EMPPC80v  = load_simulation("IS_laser_F080_vertex")
FO130, EMPPC130v = load_simulation("IS_laser_F130_vertex")

# ==========================================================
# Style and limits
# ==========================================================

fs = 10
set_aps_style(fs)
lw_total = 2.0
lw_comp = 1.7

tmin, tmax = -1.5, 6.0
tempmin, tempmax = 0, 7
minfreq, maxfreq = -20, 4
minwidth, maxwidth = -3, 8

delay = 0.0


def plot_components(ax, FO, EMPPCv, fo_col, em_col):
    """NC, EMPPC (vertex) and their sum, relative to t -> -inf."""
    fo = FO[:, fo_col] - FO[0, fo_col]
    empv = EMPPCv[:, em_col] - EMPPCv[0, em_col]
    time = FO[:, 0] - delay

    ax.plot(time, fo, color='tab:blue', lw=lw_comp, label='NC')
    ax.plot(time, empv, color='tab:orange', lw=lw_comp, label='EMPPC')
    ax.plot(time, fo + empv, color='k', lw=lw_total, label='Total (vertex)')


# ==========================================================
# Figure
# ==========================================================

fig, ax = plt.subplots(3, 3, figsize=(9.0, 5.0), sharex=True)
plt.subplots_adjust(left=0.10, right=0.99, bottom=0.10, top=0.88,
                    wspace=0.22, hspace=0.05)

ax[0, 0].set_title(r'$F=40$ J/m$^2$')
ax[0, 1].set_title(r'$F=80$ J/m$^2$')
ax[0, 2].set_title(r'$F=130$ J/m$^2$')

# ---------------- Temperatures ----------------
ax[0, 0].plot(EMPPC40v[:, 0] - delay, EMPPC40v[:, 1] / 1000, lw=2, label=r'$T_e$')
ax[0, 0].plot(EMPPC40v[:, 0] - delay, EMPPC40v[:, 2] / 1000, lw=2, label=r'$T_l$')
ax[0, 1].plot(EMPPC80v[:, 0] - delay, EMPPC80v[:, 1] / 1000, lw=2)
ax[0, 1].plot(EMPPC80v[:, 0] - delay, EMPPC80v[:, 2] / 1000, lw=2)
ax[0, 2].plot(EMPPC130v[:, 0] - delay, EMPPC130v[:, 1] / 1000, lw=2)
ax[0, 2].plot(EMPPC130v[:, 0] - delay, EMPPC130v[:, 2] / 1000, lw=2)

# ---------------- Frequency shift ----------------
plot_components(ax[1, 0], FO40,  EMPPC40v,  FO_FREQ, EM_FREQ)
plot_components(ax[1, 1], FO80,  EMPPC80v,  FO_FREQ, EM_FREQ)
plot_components(ax[1, 2], FO130, EMPPC130v, FO_FREQ, EM_FREQ)

# ---------------- Linewidth ----------------
plot_components(ax[2, 0], FO40,  EMPPC40v,  FO_WIDTH, EM_WIDTH)
plot_components(ax[2, 1], FO80,  EMPPC80v,  FO_WIDTH, EM_WIDTH)
plot_components(ax[2, 2], FO130, EMPPC130v, FO_WIDTH, EM_WIDTH)

# ==========================================================
# Limits, ticks, labels
# ==========================================================

for j in range(3):
    ax[0, j].set_ylim(tempmin, tempmax)
ax[1, 0].set_ylim(-9, maxfreq)
ax[1, 1].set_ylim(-12, maxfreq)
ax[1, 2].set_ylim(minfreq, maxfreq)
ax[2, 0].set_ylim(-1, 2)
ax[2, 1].set_ylim(-2, 4)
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
             va='top', fontsize=fs)

# ==========================================================
# Legends and save
# ==========================================================

ax[0, 0].legend(frameon=False, loc='upper right')
handles, labels = ax[1, 0].get_legend_handles_labels()
fig.legend(handles, labels, ncol=4, frameon=False, loc='upper center',
           bbox_to_anchor=(0.55, 0.99))

save(fig, "panel-THEO-COPt111.pdf")
