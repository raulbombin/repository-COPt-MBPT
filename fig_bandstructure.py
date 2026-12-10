#!/usr/bin/env python3
"""
Fig. 7: (a) electronic DOS of 0.33 ML CO/Pt(111) (blue) with its projection
onto C and O (red); (b) band structure along Gamma-K-M-Gamma, coloured by
the C + O weight of each state.

Reads   data-simulations/bandstructure/bands.out                (QE bands.x)
        data-simulations/bandstructure/projwfc.dat.projwfc_up   (QE projwfc.x)
        data-simulations/bandstructure/dos.dat
        data-simulations/bandstructure/pdos.pdos_atm#*(C)_*, ...(O)_*
Writes  figures/bandstructure-COPt.pdf

Run from anywhere:  python fig_bandstructure.py
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

from common import SIM, save

BAND = SIM / "bandstructure"

fermi_energy = 5.32          # eV
carbon_atoms = [20]          # atom indices in projwfc output
oxygen_atoms = [19]

hs_indices = [0, 30, 56, 76]          # k-point index of each label
hs_labels = ["Γ", "K", "M", "Γ"]


# ==========================================================
# Readers
# ==========================================================

def read_bands(filename):
    """QE bands.x 'plot' file: header '&plot nbnd= N, nks= M /', then for each
    k-point a line with its 3 coordinates followed by N energies."""
    with open(filename) as f:
        header = f.readline()
        values = [float(x) for x in f.read().split()]
    head = header.replace(",", " ").replace("=", " ").split()
    nbnd = int(head[head.index("nbnd") + 1])
    nks = int(head[head.index("nks") + 1])
    data = np.array(values).reshape(nks, 3 + nbnd)
    return data[:, :3], data[:, 3:]


def read_proj(filename, nk, nb, carbon_atoms, oxygen_atoms):
    """Sum projwfc weights per (k, band) over C atoms, O atoms and all atoms."""
    carbon = np.zeros((nk, nb))
    oxygen = np.zeros((nk, nb))
    total_all = np.zeros((nk, nb))
    current_atom = None

    with open(filename) as f:
        for line in f:
            parts = line.split()
            # state header: state#, atom#, ...
            if len(parts) >= 4 and parts[0].isdigit() and parts[1].isdigit():
                current_atom = int(parts[1])
                continue
            # projection line: k, band, weight
            if len(parts) == 3:
                try:
                    k, b, w = int(parts[0]) - 1, int(parts[1]) - 1, float(parts[2])
                except ValueError:
                    continue
                if k < nk and b < nb and current_atom is not None:
                    total_all[k, b] += w
                    if current_atom in carbon_atoms:
                        carbon[k, b] += w
                    elif current_atom in oxygen_atoms:
                        oxygen[k, b] += w
    return carbon, oxygen, total_all


def read_dos(filename, fermi):
    data = np.loadtxt(filename)
    return data[:, 0] - fermi, data[:, 1]


def read_pdos(pattern, fermi):
    """Sum the pdos files matching pattern (spin-up / non-polarised column 1)."""
    files = sorted(BAND.glob(pattern))
    if not files:
        raise FileNotFoundError(f"no file matches {BAND / pattern}")
    total = None
    for f in files:
        data = np.loadtxt(f)
        energy = data[:, 0] - fermi
        total = data[:, 1].copy() if total is None else total + data[:, 1]
    return energy, total


# ==========================================================
# Data
# ==========================================================

dos_energy, dos_values = read_dos(BAND / "dos.dat", fermi_energy)
E_C, DOS_C = read_pdos("pdos.pdos_atm#*(C)_*", fermi_energy)
E_O, DOS_O = read_pdos("pdos.pdos_atm#*(O)_*", fermi_energy)
DOS_CO = DOS_C + DOS_O

kpoints, energies = read_bands(BAND / "bands.out")
nk, nb = energies.shape
carbon, oxygen, total_all = read_proj(BAND / "projwfc.dat.projwfc_up",
                                      nk, nb, carbon_atoms, oxygen_atoms)

# distance along the k-path
kdist = np.zeros(nk)
for i in range(1, nk):
    kdist[i] = kdist[i - 1] + np.linalg.norm(kpoints[i] - kpoints[i - 1])
hs_positions = [kdist[i] for i in hs_indices]

X = np.repeat(kdist, nb)
Y = energies.flatten() - fermi_energy
total_CO = (carbon + oxygen).flatten()        # C + O weight (colour scale 0-1)
mask = total_all.flatten() > 1e-3             # drop states with ~no projection

# ==========================================================
# Style
# ==========================================================

fs = 12
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 16,
    "axes.labelsize": 16,
    "axes.linewidth": 1.0,
    "xtick.labelsize": 16,
    "ytick.labelsize": 16,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.top": True,
    "ytick.right": True,
})

cmap = plt.get_cmap("coolwarm")
colorpt = cmap(0.0)
colorco = cmap(1.0)

fig, (ax2, ax1) = plt.subplots(1, 2, figsize=(5.5, 6.5), sharey=True,
                               gridspec_kw={'width_ratios': [1, 2.5], 'wspace': 0.05})

# ---------------- (a) DOS ----------------
ax2.plot(dos_values, dos_energy, color=colorpt, linewidth=1.0)
ax2.fill_betweenx(dos_energy, dos_values, color=colorpt, alpha=0.3)
ax2.plot(DOS_CO, E_C, color=colorco, linewidth=1.0)
ax2.fill_betweenx(E_C, DOS_CO, color=colorco, alpha=0.3)
ax2.axhline(0, color="black", linestyle="--", linewidth=0.8)

ax2.set_xlabel("DOS", fontsize=fs)
ax2.set_xlim(dos_values.max() * 1.05, 0)
ax2.set_ylabel(r"$\epsilon - \epsilon_{\rm F}$(eV)", fontsize=1.2 * fs)
ax2.tick_params(axis='y', which='both', labelleft=True, labelright=False,
                left=True, right=True, labelsize=fs)
ax2.tick_params(axis='x', which='both', labeltop=False, labelbottom=True,
                top=True, bottom=True, labelsize=fs)

# ---------------- (b) band structure ----------------
norm = plt.Normalize(vmin=0, vmax=1)
c_kb = total_CO.reshape(nk, nb)
for b in range(nb):
    points = np.array([kdist, energies[:, b] - fermi_energy]).T.reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    lc = LineCollection(segments, cmap="coolwarm", norm=norm)
    lc.set_array(c_kb[:-1, b])
    lc.set_linewidth(0.6)
    lc.set_alpha(0.9)
    ax1.add_collection(lc)

sc = ax1.scatter(X[mask], Y[mask], c=total_CO[mask], s=2, cmap="coolwarm",
                 vmin=0, vmax=1, linewidths=0)

ax1.axhline(0, color="black", linestyle="--", linewidth=0.8)
for pos in hs_positions:
    ax1.axvline(pos, color="black", linewidth=0.5)

ax1.tick_params(axis='y', which='both', labelleft=False, labelright=False,
                left=True, right=True)
ax1.tick_params(axis='x', which='both', labeltop=False, labelbottom=True,
                top=True, bottom=True)
ax1.set_xticks(hs_positions)
ax1.set_xticklabels(hs_labels, size=fs)
ax1.set_xlabel("k-path", fontsize=fs)
ax1.set_ylim(-10, 8)
ax1.set_xlim(kdist[0], kdist[-1])
ax1.set_ylabel("")

cbar = fig.colorbar(sc, ax=ax1, fraction=0.066, pad=0.04)
cbar.set_label(r"$\longleftarrow$ Pt character - CO character $\longrightarrow$")

ax2.text(0.03, 0.99, "(a)", transform=ax2.transAxes, fontsize=fs, va='top', ha='left')
ax1.text(0.03, 0.99, "(b)", transform=ax1.transAxes, fontsize=fs, va='top', ha='left')

save(fig, "bandstructure-COPt.pdf")
