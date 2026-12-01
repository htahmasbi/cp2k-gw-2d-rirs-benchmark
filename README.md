# CP2K GW RI-RS 2D Benchmark

Benchmark of periodic G0W0 RI-RS calculations for 2D materials on ROSI.

## Status

The ROSI job array has been submitted. Results will be added here after all jobs finish and pass QC.

- Smoke test: `939096` (completed)
- Full array: `939251`, indices `1-119`, 8 concurrent jobs
- Manifest: [`metadata/manifest.tsv`](metadata/manifest.tsv)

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

The GW block follows the h-BN setup: `G0W0`, `NUM_TIME_FREQ_POINTS 30`, explicit `KPOINTS_W`, `RI_AO_RATIO`, and `RS_AO_RATIO`.

Generated inputs are stored under [`inputs/`](inputs/).

## ROSI runtime setup

- CP2K commit: `d002a77`
- Executable: `/bigdata/casus/fwuk/tahmas41/cp2k_master_20261126/install/bin/cp2k.psmp`
- One node per calculation
- `8 MPI x 4 OpenMP`
- `--time=02:00:00`
- `--mem-per-cpu=7800M`
- Launch command:

```bash
mpirun --map-by ppr:8:node:PE=4 --bind-to core cp2k.psmp -i run.inp > run.out 2>&1
```

Explicit MPI rank/core binding is required on ROSI; without it, ScaLAPACK `pzheevd` is roughly 50-90 times slower.

## Repository layout

- `inputs/<case>/run.inp`: generated CP2K input
- `metadata/manifest.tsv`: full case manifest
- `metadata/submit_array.sh`: ROSI Slurm array script
- `scripts/generate_gw2d_benchmark.py`: input generator
- `scripts/sync_results.sh`: copies completed outputs and bandstructure files from ROSI
- `scripts/make_results_table.py`: generates `RESULTS.md` and updates this README

## Results

| Case | Material | Basis | Method | RI/RS | k | G0W0 gap | G0W0+SOC gap | CP2K (s) | run_gw (s) | compute_W0 (s) | cp_cfm_heevd (s) | SCF gap | SCF+SOC gap | Band file | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `2D_MoS2__aug_DZ1__gpw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ1__gpw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ1__gapw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ1__gapw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ2__gpw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ2__gpw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ2__gapw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_DZ2__gapw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_SZ2__gpw__ri3rs8_k10` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_SZ2__gpw__ri4rs10_k16` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_SZ2__gapw__ri3rs8_k10` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_SZ2__gapw__ri4rs10_k16` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ1__gpw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ1__gpw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ1__gapw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ1__gapw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ2__gpw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ2__gpw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ2__gapw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoS2__aug_TZ2__gapw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ1__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ1__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ1__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ1__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ2__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ2__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ2__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_DZ2__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_SZ2__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_SZ2__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_SZ2__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_SZ2__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ1__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ1__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ1__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ1__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ2__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ2__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ2__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_MoSe2__aug_TZ2__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ1__gpw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ1__gpw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ1__gapw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ1__gapw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ2__gpw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ2__gpw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ2__gapw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_DZ2__gapw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_SZ2__gpw__ri3rs8_k10` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_SZ2__gpw__ri4rs10_k16` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_SZ2__gapw__ri3rs8_k10` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_SZ2__gapw__ri4rs10_k16` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ1__gpw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ1__gpw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ1__gapw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ1__gapw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ2__gpw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ2__gpw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ2__gapw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WS2__aug_TZ2__gapw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ1__gpw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ1__gpw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ1__gapw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ1__gapw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ2__gpw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ2__gpw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ2__gapw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_DZ2__gapw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_SZ2__gpw__ri3rs8_k10` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_SZ2__gpw__ri4rs10_k16` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_SZ2__gapw__ri3rs8_k10` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_SZ2__gapw__ri4rs10_k16` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ1__gpw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ1__gpw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ1__gapw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ1__gapw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ2__gpw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ2__gpw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ2__gapw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `2D_WSe2__aug_TZ2__gapw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | pending | pending | pending | pending | pending | pending | pending | pending | no | pending |

Detailed results will also be written to [`RESULTS.md`](RESULTS.md).
