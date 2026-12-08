# CP2K GW RI-RS 2D Benchmark

Basis-set and parameter benchmark of periodic G0W0 with real-space RI (RI-RS, `AUTO_RI`) in CP2K
2026.2-dev (commit `d002a77`) for 2D materials. It is the basis for choosing the settings of a
high-throughput G0W0 screening of 2D materials.

## Summary

- All 120 cases (6 materials x 5 basis sets x GPW/GAPW x 2 RI-RS/k settings) completed on ROSI.
- **GPW vs GAPW:** gaps agree within 2 meV, so GPW (cheaper, simpler) is used.
- **RI-RS and k-mesh:** with aug-TZVP tier-1, `RI_AO_RATIO 3 / RS_AO_RATIO 8 / 10x10` and
  `4 / 10 / 16x16` agree within 9 meV. With CP2K master (AUTO_RI fix), `RI_AO_RATIO 3` agrees with 5
  within 8 meV, so 3 is used for the screening ([details](#ri_ao_ratio-with-cp2k-master-cacc660a7e)).
- **Basis set:** **`aug-TZVP-MOLOPT-GTH-tier-1` is selected for the screening.** Going to TZVP
  tier-2 changes the G0W0+SOC gap by -0.015 to +0.074 eV at 1.6-2.1x the cost, whereas the
  smaller basis sets deviate by up to 0.26 eV (DZVP tier-1) and 0.45 eV (SZV tier-2, h-BN).

### Basis-set choice

G0W0+SOC indirect gap with aug-TZVP tier-1 and the deviation of the other basis sets from it
(GPW, `RI_AO_RATIO 4`, `RS_AO_RATIO 10`, 16x16 k-mesh):

<!-- basis-choice:start -->
| Material | G0W0+SOC gap, TZVP-1 (eV) | TZVP-2 − TZVP-1 (eV) | DZVP-2 − TZVP-1 (eV) | DZVP-1 − TZVP-1 (eV) | SZV-2 − TZVP-1 (eV) | CP2K time TZVP-1 (s) | time TZVP-2 / TZVP-1 |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 2D_MoS2 | 2.342 | -0.015 | -0.029 | +0.049 | +0.017 | 2050 | 1.82 |
| 2D_MoSe2 | 1.978 | -0.007 | -0.002 | -0.011 | -0.055 | 2094 | 1.60 |
| 2D_WS2 | 2.370 | +0.020 | +0.005 | +0.033 | +0.032 | 1998 | 1.85 |
| 2D_WSe2 | 1.949 | +0.013 | +0.023 | +0.025 | -0.014 | 2048 | 2.10 |
| h-BN | 7.061 | +0.074 | -0.221 | -0.259 | +0.455 | 281 | 2.10 |
| O2Sn2 | 5.000 | +0.026 | +0.077 | +0.093 | +0.003 | 708 | 1.97 |
<!-- basis-choice:end -->

Full results for all 120 cases: [`RESULTS.md`](RESULTS.md). Gap plots: [below](#gap-plots).

### RI_AO_RATIO with CP2K master (cacc660a7e)

In commit `d002a77` (used for the 120 cases above) AUTO_RI often generated fewer RI functions than
requested, so `RI_AO_RATIO 4` behaved like 3. This was fixed in CP2K master (PR #6775). The
TZVP tier-1 / GPW / `RS_AO_RATIO 10` / 16x16 cases were therefore repeated with master `cacc660a7e`
(2026-12-08) on Otus, with the basis and potentials from CP2K master `data/`
(`BASIS_AUG_MOLOPT_GTH`, `GTH_SOC_POTENTIALS`) and `RI_AO_RATIO` 3, 4 and 5:

<!-- ri-ratio:start -->
| Material | G0W0+SOC, RI 3 / 4 / 5 (eV) | max \|3 − 5\| G0W0, +SOC (meV) | RI functions 3 / 4 / 5 | time RI 3 / RI 4 | RI 4: cacc660a7e − d002a77 (meV) |
|:--|:--|--:|:--|--:|--:|
| 2D_MoS2 | 2.347 / 2.346 / 2.346 | 1 | 444 / 593 / 740 | 0.71 | +4 |
| 2D_MoSe2 | 1.978 / 1.981 / 1.981 | 3 | 444 / 592 / 740 | 0.92 | +3 |
| 2D_WS2 | 2.379 / 2.379 / 2.378 | 3 | 444 / 592 / 740 | 0.95 | +9 |
| 2D_WSe2 | 1.951 / 1.951 / 1.951 | 1 | 444 / 592 / 740 | 1.02 | +2 |
| h-BN | 7.073 / 7.070 / 7.065 | 8 | 270 / 360 / 450 | 0.73 | +9 |
| O2Sn2 | 5.000 / 5.001 / 5.001 | 1 | 456 / 608 / 760 | 0.80 | +1 |
<!-- ri-ratio:end -->

**`RI_AO_RATIO 3` is sufficient:** it agrees with ratio 5 within 8 meV (≤ 3 meV except h-BN) at
0.7-1.0x the cost of ratio 4. The fix is visible in the number of RI functions, which now scales with
the requested ratio. At ratio 4 the new code changes the G0W0+SOC gaps by only +1 to +9 meV
compared with `d002a77`. Inputs, outputs and the job script are in
[`ri_aoratio_cacc660a7e/`](ri_aoratio_cacc660a7e/) (table: [`RESULTS.md`](ri_aoratio_cacc660a7e/RESULTS.md)).

## Scope

Materials:

- `2D_MoS2`, `2D_MoSe2`, `2D_WS2`, `2D_WSe2`
- `h-BN`
- `O2Sn2`

Basis sets:

- `aug-SZV-MOLOPT-GTH-tier-2`
- `aug-DZVP-MOLOPT-GTH-tier-1`
- `aug-DZVP-MOLOPT-GTH-tier-2`
- `aug-TZVP-MOLOPT-GTH-tier-1`
- `aug-TZVP-MOLOPT-GTH-tier-2`

For each material and basis set, both `GPW` and `GAPW` are run with two GW/grid settings:

| Label | RI_AO_RATIO | RS_AO_RATIO | k-mesh | KPOINTS_W | NUM_TIME_FREQ_POINTS |
|:--|--:|--:|:--|:--|--:|
| `ri3rs8_k10` | 3 | 8 | 10x10x1 | 10 10 1 | 30 |
| `ri4rs10_k16` | 4 | 10 | 16x16x1 | 16 16 1 | 30 |

Total: 120 calculations.

## Input construction

The geometry, cell, coordinates, pseudopotential charges, SCF settings, and bandstructure path are taken from:

- `/bigdata/casus/fwuk/tahmas41/from_Jan/CP2K_GW_RIRS_Bandstructures_3D_2D`
- `/bigdata/casus/fwuk/tahmas41/from_Jan/CP2K_GW_hBN_O2Sn2_basis_convergence`

The basis files and potentials are taken from the h-BN/O2Sn2 basis-convergence project:

- `BASIS_GTH_MOLOPT_AUG_for_excited_states`
- `BASIS_GTH_MOLOPT_AUG_for_excited_states_RI`
- `GTH_SOC_POTENTIALS`

Note: in `BASIS_GTH_MOLOPT_AUG_for_excited_states`, five lines contain two numbers without a
separating space (a negative number fills the column), which CP2K cannot parse: I, Zr and Ag
`aug-TZVP-MOLOPT-GTH-tier-1`, Cr `aug-DZVP-MOLOPT-GTH-tier-1`, Ba `aug-DZVP-MOLOPT-GTH-tier-1-SR`.
None of the benchmark elements is affected. With `AUTO_RI` the `_RI` file is not read.

The GW block follows the h-BN setup: `G0W0`, `NUM_TIME_FREQ_POINTS 30`, explicit `KPOINTS_W`, `RI_AO_RATIO`, and `RS_AO_RATIO`.

Generated inputs are stored under [`inputs/`](inputs/).

## ROSI runtime setup

- Partition `cpu-genoa-casus`, one node per calculation
- CP2K commit `d002a77`, `8 MPI x 4 OpenMP`, `--mem-per-cpu=7800M`, `--time=02:00:00`
- Launch command:

```bash
mpirun -np 8 --map-by ppr:4:socket:PE=4 --bind-to core cp2k.psmp -i run.inp > run.out 2>&1
```

The submission also requests `--ntasks-per-socket=4`, so each MPI rank gets four cores on one
socket. Explicit rank/core binding is essential: without it, ScaLAPACK `pzheevd` is roughly 50-90x
slower. Without `--ntasks-per-socket`, use node-level mapping
(`--map-by ppr:8:node:PE=4 --bind-to core`) instead: on shared nodes SLURM may give all cores on
one socket, and `ppr:4:socket` then fails to start.

## Otus runtime setup

- GCC build: `/scratch/hpc-prf-nniap/hpchota/cp2k_master_otus/install_gcc/bin/cp2k.psmp`
- Environment: `/scratch/hpc-prf-nniap/hpchota/cp2k_master_otus/env_cp2k_gcc.sh`
- One node per calculation
- `8 MPI x 4 OpenMP`
- `--time=02:00:00`

## SCF convergence note

The `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` case oscillated with the source Broyden settings. It uses `MAX_SCF 500`, `ALPHA 0.05`, `BETA 1.0`, and `NBROYDEN 20`; this override is also applied by the generator.

## Repository layout

- `inputs/<case>/run.inp`: generated CP2K input
- `metadata/manifest.tsv`: full case manifest
- `metadata/submit_array.sh`: ROSI Slurm array script
- `scripts/generate_gw2d_benchmark.py`: input generator
- `results/<case>/run.out`: CP2K output of every case (bandstructure files are kept on ROSI only)
- `scripts/sync_results.sh`: copies `run.out` of completed cases from ROSI
- `scripts/make_results_table.py`: generates `RESULTS.md` and the basis-choice table in this README
- `scripts/plot_gw_gaps.py`: plots gaps by structure, one line per basis/method/RI-RS setting
- `ri_aoratio_cacc660a7e/`: RI_AO_RATIO 3/4/5 cases with CP2K master `cacc660a7e` (inputs, outputs, manifest, job script)
- `scripts/make_ri_table.py`: generates the RI_AO_RATIO table in this README and `ri_aoratio_cacc660a7e/RESULTS.md`

## Gap plots

Each structure has its own panel. The x-axis lists all 20 basis/method/RI-RS settings, and the y-axis is the gap in eV. Each panel uses a zoomed y-range to make setting-to-setting differences visible.

- [G0W0 overview](plots/gap_by_setting_gw.png)
- [G0W0+SOC overview](plots/gap_by_setting_gw_soc.png)
- [SCF overview](plots/gap_by_setting_scf.png)
- [SCF+SOC overview](plots/gap_by_setting_scf_soc.png)
- Individual structure plots: [`plots/by_structure/`](plots/by_structure/)

Basis labels: `SZV-2` = `aug-SZV-MOLOPT-GTH-tier-2`, `DZVP-1/2` = `aug-DZVP-MOLOPT-GTH-tier-1/2`, and `TZVP-1/2` = `aug-TZVP-MOLOPT-GTH-tier-1/2`.

Regenerate with:

```bash
python3 scripts/make_results_table.py
python3 scripts/plot_gw_gaps.py --no-html --title "CP2K RI-RS GW benchmark (ROSI)"
```
