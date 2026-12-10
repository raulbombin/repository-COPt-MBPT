"""
Shared helpers for the figure scripts: paths, data loading and plot style.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator

REPO = Path(__file__).resolve().parent
SIM = REPO / "data-simulations"
EXP = REPO / "data-exps"
OUT = REPO / "figures"

# Phonon modes summed in the EMPPC term (global numbering 01-60).
EMPPC_MODES = [8, 9, 10, 11] + list(range(13, 61))

# Column indices
FO_FREQ, FO_WIDTH = 2, 3          # first-order file (4 columns)
EM_FREQ, EM_WIDTH = 3, 4          # EMPPC array (5 columns)


def load_simulation(name, modes=EMPPC_MODES):
    """Return (FO, EMPPC) for data-simulations/<name>.

    FO    (first order):  0 time (ps), 1 Te (K),
                          2 frequency shift (cm^-1), 3 linewidth (cm^-1)
    EMPPC (sum of modes): 0 time (ps), 1 Te (K), 2 Tl (K),
                          3 frequency shift (cm^-1), 4 linewidth (cm^-1)
    """
    folder = SIM / name

    FO = np.loadtxt(folder / "results_first_order_muT.dat")

    first = np.loadtxt(folder / f"mode{modes[-1]:02d}.dat")
    times, Tes, Tls = first[:, 0].copy(), first[:, 1].copy(), first[:, 2].copy()

    EMPPC = np.zeros_like(first)
    for m in modes:
        EMPPC += np.loadtxt(folder / f"mode{m:02d}.dat")

    # restore time (fs -> ps), Te and Tl, which were summed with the modes
    EMPPC[:, 0] = times * 0.001
    EMPPC[:, 1] = Tes
    EMPPC[:, 2] = Tls
    FO[:, 0] = FO[:, 0] * 0.001

    # factors for frequency shift and linewidth
    FO[:, FO_FREQ] = 2.0 * FO[:, FO_FREQ]
    FO[:, FO_WIDTH] = -4.0 * FO[:, FO_WIDTH]
    EMPPC[:, EM_FREQ] = 2.0 * EMPPC[:, EM_FREQ]
    EMPPC[:, EM_WIDTH] = -4.0 * EMPPC[:, EM_WIDTH]

    return FO, EMPPC


def load_exp(fname):
    return np.loadtxt(EXP / fname)


def set_aps_style(fs=10):
    plt.rcParams.update({
        "font.family": "serif",
        "mathtext.fontset": "cm",
        "font.size": fs,
        "axes.labelsize": fs,
        "xtick.labelsize": fs - 1,
        "ytick.labelsize": fs - 1,
        "legend.fontsize": fs - 1,
        "axes.linewidth": 1.0,
    })


def aps_ticks(a):
    a.tick_params(which='major', direction='in', top=True, right=True,
                  length=4, width=1.0)
    a.tick_params(which='minor', direction='in', top=True, right=True, length=2)
    a.xaxis.set_minor_locator(AutoMinorLocator())
    a.yaxis.set_minor_locator(AutoMinorLocator())


def save(fig, filename):
    OUT.mkdir(exist_ok=True)
    outfile = OUT / filename
    fig.savefig(outfile, bbox_inches='tight')
    print(f"Saved {outfile}")
