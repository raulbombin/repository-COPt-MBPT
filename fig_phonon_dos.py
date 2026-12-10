#!/usr/bin/env python3
"""
Fig. 1: (a) total phonon density of states F(w) (blue) and its projection
onto the CO modes (red); (b) Eliashberg function a2F(w), for 0.33 ML
CO/Pt(111) in the (sqrt3 x sqrt3)R30-(top) phase. Broken w axis.

Reads   data-simulations/phonons/COPt.phdos.01.100.000       (total ph-DOS)
        data-simulations/phonons/COPt.phdos_proj             (projected ph-DOS)
        data-simulations/phonons/COPt.a2f.01.100.000-clean   (Eliashberg)
Writes  figures/phonondos.pdf

Run from anywhere:  python fig_phonon_dos.py
"""
import matplotlib.pyplot as plt
import numpy as np

from common import SIM, save

PHONONS = SIM / "phonons"
meV2cm1 = 8.065610

# Columns of COPt.phdos_proj (0-based) summed for the CO-projected ph-DOS
CO_COLUMNS = [9, 10, 58, 59, 60, 61]

# ==========================================================
# Data
# ==========================================================

dos_data = np.loadtxt(PHONONS / "COPt.phdos.01.100.000")
dos_data_ph = np.loadtxt(PHONONS / "COPt.phdos_proj", skiprows=1)
a2f_data = np.loadtxt(PHONONS / "COPt.a2f.01.100.000-clean")

energy = dos_data[:, 0] * meV2cm1            # total ph-DOS
dos = dos_data[:, 1]

energyph = dos_data_ph[:, 0] * meV2cm1       # CO-projected ph-DOS
dosphCO = dos_data_ph[:, CO_COLUMNS].sum(axis=1)

omega = a2f_data[:, 0] * meV2cm1             # Eliashberg function
a2f = a2f_data[:, 2]

# ==========================================================
# Style
# ==========================================================

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 16,
    "axes.linewidth": 1.0,
})
fs = 14
color_dos = 'tab:blue'
color_dosph = 'red'
color_a2f = 'tab:green'

# ==========================================================
# Figure: 2 x 2 with broken x axis
# ==========================================================

fig, axs = plt.subplots(2, 2, figsize=(5, 4.5), sharey='row',
                        gridspec_kw={'width_ratios': [1, 1]})
(ax1, ax2), (ax3, ax4) = axs

# (a) phonon DOS
for a in (ax1, ax2):
    a.plot(energy, dos, color=color_dos, linewidth=0.2)
    a.fill_between(energy, dos, 0, color=color_dos, alpha=0.6)
    a.fill_between(energyph, dosphCO, 0, color=color_dosph, alpha=1.0)
ax1.set_xlim(0, 550)
ax2.set_xlim(1950, 2250)
ax1.set_ylim(0,)
ax1.set_ylabel(r"$F(\omega)$", fontsize=fs)

# (b) Eliashberg function
for a in (ax3, ax4):
    a.plot(omega, a2f, color=color_a2f)
    a.fill_between(omega, a2f, 0, color=color_a2f, alpha=0.6)
ax3.set_xlim(0, 550)
ax4.set_xlim(1950, 2250)
ax3.set_ylim(0,)
ax3.set_ylabel(r"$\alpha^2F(\omega)$", fontsize=fs)
fig.supxlabel(r'$\omega$ (cm$^{-1}$)', y=0.0, fontsize=fs)

for left, right in ((ax1, ax2), (ax3, ax4)):
    left.spines['right'].set_visible(False)
    right.spines['left'].set_visible(False)

for a in (ax1, ax2, ax3, ax4):
    a.tick_params(direction='in', top=True, right=True)
ax1.tick_params(labelbottom=False, labelright=False, labelsize=fs)
ax2.tick_params(labelbottom=False, labelright=False, labelsize=fs)
ax3.tick_params(labelright=False, labelsize=fs)
ax4.tick_params(labelright=False, labelsize=fs)

# Diagonal break marks
d = 0.015


def add_break(ax_left, ax_right):
    kw = dict(transform=ax_left.transAxes, color='k', clip_on=False)
    ax_left.plot((1 - d, 1 + d), (-d, +d), **kw)
    ax_left.plot((1 - d, 1 + d), (1 - d, 1 + d), **kw)
    kw.update(transform=ax_right.transAxes)
    ax_right.plot((-d, +d), (-d, +d), **kw)
    ax_right.plot((-d, +d), (1 - d, 1 + d), **kw)


add_break(ax1, ax2)
add_break(ax3, ax4)

plt.subplots_adjust(hspace=0.0, wspace=0.05)

ax2.text(0.81, 0.93, "(a)", transform=ax2.transAxes, fontsize=fs, va='top', ha='left')
ax4.text(0.81, 0.93, "(b)", transform=ax4.transAxes, fontsize=fs, va='top', ha='left')

save(fig, "phonondos.pdf")
