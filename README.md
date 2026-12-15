# Nonadiabatic vibrational dynamics of CO on Pt(111) — figure data and scripts

Data and Python scripts that reproduce the figures of

> R. Bombín, I. Fernández Tena, J. I. Juaristi, and M. Alducin,
> *Nonadiabatic vibrational dynamics of CO on Pt(111) studied with first-principles many-body perturbation theory*,
> [arXiv:2610.31727](https://arxiv.org/abs/2610.31727).

Reference numbers in brackets, e.g. [24], refer to the reference list of the paper.

## Requirements and usage

Python 3.11 with `numpy` and `matplotlib`. Each script can be run from any folder:

```bash
python fig_phonon_dos.py
```

The figures are written to `figures/`.

## Repository layout

```
.
├── common.py                  shared paths, data loading and plot style
├── fig_
.py                   one script per figure (see below)
├── data-simulations/          simulation outputs
│   ├── phonons/
│   ├── bandstructure/
│   ├── IS_thermal_{vertex,novertex}/
│   ├── ES_thermal_{vertex,novertex}/
│   ├── IS_laser_F{040,080,130}_{vertex,novertex}/
│   └── IS_TeTl_map_vertex/
├── data-exps/                 experimental data
└── figures/                   created by the scripts
```

## Scripts

| Figure | Script | Output | Content |
|---|---|---|---|
| Fig. 1 | `fig_phonon_dos.py` | `phonondos.pdf` | Phonon DOS with its CO projection, and Eliashberg function |
| Fig. 2 | `fig_thermal_IS.py` | `COPt111-heat.pdf` | Temperature dependence of the IS mode frequency shift and linewidth |
| Fig. 3 | `fig_thermal_ES.py` | `COPt111-heatES.pdf` | Temperature dependence of the ES mode frequency shift and linewidth |
| Fig. 4 | `fig_panel_comparison_exp.py` | `panel-comparison-exp-COPt111.pdf` | Transient IS changes after the laser pulse, theory vs. experiment |
| Fig. 5 | `fig_panel_theo.py` | `panel-THEO-COPt111.pdf` | Transient IS changes split into first-order NC and EMPPC terms |
| Fig. 6 | `fig_TeTl.py` | `COPt111-TeTl.pdf` | NC and EMPPC contributions to the IS mode as a function of Te, for several Tl |
| Fig. 7 | `fig_bandstructure.py` | `bandstructure-COPt.pdf` | Electronic DOS and band structure with CO character |

`common.py` is imported by all scripts. It defines the data paths, the phonon modes included in the EMPPC sum (`EMPPC_MODES`: modes 8–11 and 13–60), the function that reads and sums the simulation outputs, and the plot style. We do not include acoustic modes (1-3) and slab shear modes (4-7) and slab stretch mode (12)

## Experimental data (`data-exps/`)

The first column is the time delay (ps) for the pump-probe data and the temperature (K) for the thermal data. The second column is the IS or ES frequency or linewidth (cm⁻¹). For the frequency, the scripts plot the change with respect to the first point of each file.

| File | Quantity | Conditions | Reference | Used in |
|---|---|---|---|---|
| `inoue-FS-30-40Jm2.dat` | IS frequency vs. time | F = 40 J/m² | Inoue *et al.* [25] | Fig. 4 |
| `inoue-FS-50-80Jm2.dat` | IS frequency vs. time | F = 80 J/m² | Inoue *et al.* [25] | Fig. 4 |
| `inoue-FS-90-130Jm2.dat` | IS frequency vs. time | F = 130 J/m² | Inoue *et al.* [25] | Fig. 4 |
| `watanabe-FS-40Jm2.dat` | IS frequency vs. time | F = 40 J/m² | Watanabe *et al.* [24] | Fig. 4 |
| `Watanabe-FS-80Jm2.dat` | IS frequency vs. time | F = 80 J/m² | Watanabe *et al.* [24] | Fig. 4 |
| `Watanabe-FS-130Jm2.dat` | IS frequency vs. time | F = 130 J/m² | Watanabe *et al.* [24] | Fig. 4 |
| `watanabe-LW-40Jm2.dat` | IS linewidth vs. time | F = 40 J/m² | Watanabe *et al.* [24] | Fig. 4 |
| `watanabe-LW-80Jm2.dat` | IS linewidth vs. time | F = 80 J/m² | Watanabe *et al.* [24] | Fig. 4 |
| `watanabe-LW-130Jm2.dat` | IS linewidth vs. time | F = 130 J/m² | Watanabe *et al.* [24] | Fig. 4 |
| `Exp-IS-FS-Schweizer-0.50ML.dat` | IS frequency vs. T | θ = 0.50 ML | Schweizer *et al.* [11] | Fig. 2 |
| `Exp-IS-LW-Schweizer-0.50ML.dat` | IS linewidth vs. T | θ = 0.50 ML | Schweizer *et al.* [11] | Fig. 2 |
| `Exp-IS-FS-Roeterdink-0.05ML.dat` | IS frequency vs. T | θ = 0.05 ML | Roeterdink *et al.* [16] | Fig. 2 |
| `Exp-IS-FS-Roeterdink-0.20ML.dat` | IS frequency vs. T | θ = 0.20 ML | Roeterdink *et al.* [16] | Fig. 2 |
| `Exp-IS-FS-Roeterdink-0.5ML.dat` | IS frequency vs. T | θ = 0.50 ML | Roeterdink *et al.* [16] | Fig. 2 |
| `Exp-IS-LW-Roeterdink-0.05ML.dat` | IS linewidth vs. T | θ = 0.05 ML | Roeterdink *et al.* [16] | Fig. 2 |
| `Exp-IS-LW-Roeterdink-020ML.dat` | IS linewidth vs. T | θ = 0.20 ML | Roeterdink *et al.* [16] | Fig. 2 |
| `Exp-ES-FS-Malik-0.19ML.dat` | ES frequency vs. T | θ = 0.19 ML | Malik and Trenary [27] | Fig. 3 |
| `Exp-ES-LW-Malik-0.19ML.dat` | ES linewidth vs. T | θ = 0.19 ML | Malik and Trenary [27] | Fig. 3 |
| `Exp-ES-FS-Hoge-0.25ML.dat` | ES frequency vs. T | θ = 0.25 ML | Hoge *et al.* [28] | Fig. 3 |
| `Exp-ES-LW-Hoge-0.25ML.dat` | ES linewidth vs. T | θ = 0.25 ML | Hoge *et al.* [28] | Fig. 3 |

The IS linewidth of Crossley and King [26] (θ = 0.50 ML) in Fig. 2 is a single point, (T, γ) = (325 K, 6 cm⁻¹), written directly in `fig_thermal_IS.py`.

## Simulation outputs (`data-simulations/`)

### `bandstructure/`
Outputs of Quantum ESPRESSO (PW.X), used for Fig. 7.

| File | Content |
|---|---|
| `bandstructure/bands.out` | Band energies along Γ–K–M–Γ (`bands.x` output) |
| `bandstructure/projwfc.dat.projwfc_up` | Projections of the Kohn–Sham states on atomic orbitals (`projwfc.x` output) |
| `bandstructure/dos.dat` | Electronic DOS |
| `bandstructure/pdos.pdos_atm#*(C)_*`, `…(O)_*` | DOS projected on the C and O orbitals (`projwfc.x` output) |

### `phonons/`

Outputs of Quantum ESPRESSO (PHonon.x and EPW.x), used for Fig. 1 

| File | Content |
|---|---|
| `phonons/COPt.phdos.01.100.000` | Total phonon DOS. Columns used: 0 energy (meV), 1 DOS |
| `phonons/COPt.phdos_proj` | Projected phonon DOS (one header line). Column 0: energy (meV); columns 9, 10, 58–61 are summed for the CO projection |
| `phonons/COPt.a2f.01.100.000-clean` | Eliashberg function. Columns used: 0 energy (meV), 2 α²F(ω) |



### Phonon self-energy calculations

Each folder holds one calculation of the phonon self-energy of the mode under study:

| Folder | Mode | Conditions | Vertex correction | Used in |
|---|---|---|---|---|
| `IS_thermal_novertex` | IS | Te = Tl = T | no | Fig. 2 |
| `IS_thermal_vertex` | IS | Te = Tl = T | yes | Fig. 2 |
| `ES_thermal_novertex` | ES | Te = Tl = T | no | Fig. 3 |
| `ES_thermal_vertex` | ES | Te = Tl = T | yes | Fig. 3 |
| `IS_laser_F040_novertex`, `IS_laser_F040_vertex` | IS | laser pulse, F = 40 J/m² | no / yes | Figs. 4, 5 |
| `IS_laser_F080_novertex`, `IS_laser_F080_vertex` | IS | laser pulse, F = 80 J/m² | no / yes | Figs. 4, 5 |
| `IS_laser_F130_novertex`, `IS_laser_F130_vertex` | IS | laser pulse, F = 130 J/m² | no / yes | Figs. 4, 5 |
| `IS_TeTl_map_vertex` | IS | Te grid at Tl = 100, 200, …, 1300 K | yes | Fig. 6 |

For the laser runs, Te(t) and Tl(t) are given by the two-temperature model of Appendix D of the paper.

#### `results_first_order_muT.dat` — first-order (NC) term, Eq. (1)

| Column | Content |
|---|---|
| 0 | Time (fs) |
| 1 | Electronic temperature Te (K) |
| 2 | Real part of the first-order self-energy. ×2 gives the frequency shift (cm⁻¹) |
| 3 | Imaginary part of the first-order self-energy. ×(−4) gives the linewidth (cm⁻¹) |

#### `modeNN.dat` — EMPPC term, Eq. (2), contribution of phonon mode NN

`NN = 01 … 60` numbers the phonon modes of the slab. The EMPPC term is the sum over the modes listed in `EMPPC_MODES` in `common.py`.

| Column | Content |
|---|---|
| 0 | Time (fs) |
| 1 | Electronic temperature Te (K) |
| 2 | Lattice temperature Tl (K) |
| 3 | Real part of the contribution to the second-order self-energy. ×2 gives the frequency shift (cm⁻¹) |
| 4 | Imaginary part of the contribution to the second-order self-energy. ×(−4) gives the linewidth (cm⁻¹) |

In the thermal runs, Te = Tl = T and the time column is not used.

#### `IS_TeTl_map_vertex/modesXX-YY_TlNNNNK.dat` — EMPPC term on a (Te, Tl) grid

Each file holds the EMPPC term summed over phonon modes XX to YY, at fixed lattice temperature Tl = NNNN K, as a function of Te. The total EMPPC term at a given Tl is the sum of the five files `modes01-12`, `modes13-24`, `modes25-36`, `modes37-48` and `modes49-60` with that Tl. The columns are those of `modeNN.dat`, with column 1 (Te) as the variable. In `results_first_order_muT.dat` of this folder, column 1 is Te.


## Input files for Quantum Espresso package (`input/`)

Input files of the first-principles calculations behind the simulation outputs. The electronic structure and phonons are computed with Quantum ESPRESSO (`pw.x`, `ph.x`). The electron–phonon matrix elements are computed and interpolated with EPW, which calls Wannier90 as a library. The input variables are described in the [`pw.x`](https://www.quantum-espresso.org/Doc/INPUT_PW.html), [`ph.x`](https://www.quantum-espresso.org/Doc/INPUT_PH.html) and [EPW](https://docs.epw-code.org/doc/Inputs.html) documentation.

The pseudopotentials are not included. They are the PSlibrary ultrasoft PBE potentials `Pt.pbe-n-rrkjus_psl.1.0.0.UPF`, `C.pbe-n-rrkjus_psl.0.1.UPF` and `O.pbe-n-rrkjus_psl.0.1.UPF`.

### Workflow

The calculations run in the order below. Each step reads the output of the steps it depends on.

```
scf ──┬──> nscf ─────────────────────────┬──> epw wannier ──> epw eph ──> epw interp
      │                                  │                       ▲
      └──> ph prep ──> ph split ──> ph final ──> save/ ──────────┘
```

| Step | Input file | Code | Reads | Main output |
|---|---|---|---|---|
| 1. scf | `COPt.scf.in` | `pw.x` | pseudopotentials | ground-state charge density and wavefunctions |
| 2. nscf | `COPt.nscf.in` | `pw.x` | scf | Kohn–Sham states on the uniform k grid used by EPW |
| 3a. ph prep | `COPt.ph_prep.in` | `ph.x` | scf | displacement patterns and list of irreducible q points |
| 3b. ph split | `COPt.ph_split_q.in` | `ph.x` | scf, ph prep | dynamical matrix and perturbed potential, one q point per run |
| 3c. ph final | `COPt.ph_final.in` | `ph.x` | scf, ph prep, all ph split | complete set of dynamical matrices; `save/` folder for EPW |
| 4a. epw wannier | `COPt.epw.in` | `epw.x` | nscf | Wannier functions (`COPt.ukk`) |
| 4b. epw eph | `COPt.epw_eph.in` | `epw.x` | nscf, `save/`, `COPt.ukk` | e–ph matrix elements in the Wannier basis (`COPt.epmatwp`) |
| 4c. epw interp | `COPt.epw_eph_interp.in` | `epw.x` | output of 4b | e–ph matrix elements on the fine k and q grids (`gkk.dat`) |

### scf

- `COPt.scf.in`: ground-state DFT calculation of the relaxed CO/Pt(111) slab. Its output is the starting point of the nscf and phonon calculations.

### nscf

- `COPt.nscf.in`: computes the Kohn–Sham states from the scf charge density on the full uniform k grid required by EPW. The k grid is a multiple of the q grid of the phonon calculation.

### Phonons

The phonons on the coarse q grid are computed in three steps so that each irreducible q point runs as a separate job:

- `COPt.ph_prep.in`: does no linear-response calculation. It only fixes the displacement patterns and the list of irreducible q points, so that all later runs use the same patterns. The variable KKK has to be replaced for the apropiate q-grid
- `COPt.ph_split_q.in`: one run per irreducible q point, restarting from the prep run. Each run computes the dynamical matrix and the perturbed potential for its q point. The variables KKK and STRQ have to be replaced for the apropiate q-grid size and STRQ q-point number that is to be computed
- `COPt.ph_final.in`: run in a folder that collects the outputs of the scf, prep and all split runs. It gathers all q points into the complete set of dynamical matrices. The EPW post-processing script `pp.py` then collects the files read by EPW in the `save/` folder. The variable KKK has to be replaced for the apropiate q-grid

### EPW

- `COPt.epw_wannier.in`: Wannierization. Builds the Wannier functions from the nscf states and writes the rotation matrices to `COPt.ukk`. The Wannier-interpolated band structure is compared with the DFT one to check the Wannierization. The variable BANDS has to be provided.
- `COPt.epw_eph.in`: reads `COPt.ukk`, computes the e–ph matrix elements on the coarse k and q grids, transforms them to the Wannier and localized-phonon basis, and writes them to `COPt.epmatwp`.
- `COPt.epw_eph_interp.in`: reads `COPt.epmatwp`, interpolates the e–ph matrix elements on the fine k and q grids, and writes them to `gkk.dat`. These matrix elements are summed to give the first-order (Eq. 1) and EMPPC (Eq. 2) self-energies. The variables KKK and QQQ must to be set to the desired k and q grid sizes respectively
