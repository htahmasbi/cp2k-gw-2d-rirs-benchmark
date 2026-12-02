# CP2K GW RI-RS 2D Benchmark

Benchmark of periodic G0W0 RI-RS calculations for 2D materials on ROSI and Otus.

## Status

- Otus: full array `4556676`, all 120 cases completed; one GAPW case required a slower Broyden mix and was rerun as `4557481`.
- ROSI: full array `956801` queued with the intended `8 MPI x 4 OpenMP` layout; results will replace the Otus table once complete.
- The results tables currently contain Otus results.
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
mpirun -np 8 --map-by ppr:4:socket:PE=4 --bind-to core cp2k.psmp -i run.inp > run.out 2>&1
```

The submission also requests `--ntasks-per-socket=4`, so each MPI rank gets four cores on one socket. Explicit MPI rank/core binding is required on ROSI; without it, ScaLAPACK `pzheevd` is roughly 50-90 times slower.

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
- `scripts/sync_results.sh`: copies completed outputs and bandstructure files from ROSI
- `scripts/make_results_table.py`: generates `RESULTS.md` and updates this README
- `scripts/plot_gw_gaps.py`: plots gaps by structure, one line per basis/method/RI-RS setting

## Gap plots

Each structure has its own panel. The x-axis lists all 20 basis/method/RI-RS settings, and the y-axis is the gap in eV. Each panel uses a zoomed y-range to make setting-to-setting differences visible.

- [Interactive HTML](plots/gap_by_setting.html): switch between `SCF`, `SCF+SOC`, `G0W0`, and `G0W0+SOC`
- [G0W0 overview](plots/gap_by_setting_gw.png)
- [G0W0+SOC overview](plots/gap_by_setting_gw_soc.png)
- [SCF overview](plots/gap_by_setting_scf.png)
- [SCF+SOC overview](plots/gap_by_setting_scf_soc.png)
- Individual structure plots: [`plots/by_structure/`](plots/by_structure/)

Basis labels: `SZV-2` = `aug-SZV-MOLOPT-GTH-tier-2`, `DZVP-1/2` = `aug-DZVP-MOLOPT-GTH-tier-1/2`, and `TZVP-1/2` = `aug-TZVP-MOLOPT-GTH-tier-1/2`.

Regenerate with:

```bash
python3 scripts/plot_gw_gaps.py --title "Otus CP2K GW benchmark"
```

## Results

| Case | Material | Basis | Method | RI/RS | k | G0W0 gap | G0W0+SOC gap | CP2K (s) | run_gw (s) | compute_W0 (s) | cp_cfm_heevd (s) | SCF gap | SCF+SOC gap | Band file | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `2D_MoS2__aug_DZ1__gpw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.463 | 2.383 | 139.279 | 126.210 | 5.517 | 3.776 | 1.685 | 1.621 | yes | done |
| `2D_MoS2__aug_DZ1__gpw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.471 | 2.391 | 223.256 | 205.430 | 16.504 | 9.328 | 1.685 | 1.621 | yes | done |
| `2D_MoS2__aug_DZ1__gapw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.463 | 2.383 | 151.438 | 137.379 | 6.055 | 3.994 | 1.685 | 1.621 | yes | done |
| `2D_MoS2__aug_DZ1__gapw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.471 | 2.391 | 264.148 | 244.402 | 22.341 | 11.334 | 1.685 | 1.621 | yes | done |
| `2D_MoS2__aug_DZ2__gpw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.397 | 2.318 | 364.023 | 337.387 | 12.072 | - | 1.665 | 1.599 | yes | done |
| `2D_MoS2__aug_DZ2__gpw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.391 | 2.313 | 530.143 | 499.589 | 27.952 | 13.168 | 1.665 | 1.599 | yes | done |
| `2D_MoS2__aug_DZ2__gapw__ri3rs8_k10` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.397 | 2.318 | 349.112 | 322.317 | 13.183 | 6.017 | 1.665 | 1.599 | yes | done |
| `2D_MoS2__aug_DZ2__gapw__ri4rs10_k16` | 2D_MoS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.391 | 2.313 | 550.758 | 517.966 | 45.289 | 18.082 | 1.665 | 1.599 | yes | done |
| `2D_MoS2__aug_SZ2__gpw__ri3rs8_k10` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.433 | 2.352 | 74.662 | 61.138 | 6.069 | 1.867 | 1.663 | 1.635 | yes | done |
| `2D_MoS2__aug_SZ2__gpw__ri4rs10_k16` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.439 | 2.359 | 102.679 | 88.075 | 12.419 | 4.465 | 1.663 | 1.635 | yes | done |
| `2D_MoS2__aug_SZ2__gapw__ri3rs8_k10` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.433 | 2.352 | 75.052 | 61.373 | 6.028 | 1.884 | 1.663 | 1.635 | yes | done |
| `2D_MoS2__aug_SZ2__gapw__ri4rs10_k16` | 2D_MoS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.439 | 2.359 | 95.107 | 80.158 | 11.357 | 3.890 | 1.663 | 1.635 | yes | done |
| `2D_MoS2__aug_TZ1__gpw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.414 | 2.333 | 716.752 | 689.380 | 18.842 | - | 1.674 | 1.599 | yes | done |
| `2D_MoS2__aug_TZ1__gpw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.422 | 2.342 | 1072.522 | 1039.206 | 36.698 | - | 1.674 | 1.599 | yes | done |
| `2D_MoS2__aug_TZ1__gapw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.414 | 2.333 | 655.996 | 629.623 | 15.874 | - | 1.674 | 1.599 | yes | done |
| `2D_MoS2__aug_TZ1__gapw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.422 | 2.342 | 945.824 | 912.444 | 31.607 | - | 1.674 | 1.599 | yes | done |
| `2D_MoS2__aug_TZ2__gpw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.397 | 2.317 | 1163.139 | 1118.439 | 24.181 | - | 1.673 | 1.602 | yes | done |
| `2D_MoS2__aug_TZ2__gpw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.407 | 2.327 | 1664.628 | 1614.516 | 50.923 | - | 1.673 | 1.602 | yes | done |
| `2D_MoS2__aug_TZ2__gapw__ri3rs8_k10` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.397 | 2.317 | 1264.691 | 1217.237 | 26.602 | - | 1.673 | 1.602 | yes | done |
| `2D_MoS2__aug_TZ2__gapw__ri4rs10_k16` | 2D_MoS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.407 | 2.327 | 1825.531 | 1773.290 | 56.755 | - | 1.673 | 1.602 | yes | done |
| `2D_MoSe2__aug_DZ1__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.065 | 1.956 | 150.020 | 136.140 | 5.957 | 3.377 | 1.466 | 1.357 | yes | done |
| `2D_MoSe2__aug_DZ1__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.076 | 1.967 | 261.315 | 244.234 | 20.951 | 10.075 | 1.466 | 1.357 | yes | done |
| `2D_MoSe2__aug_DZ1__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.065 | 1.956 | 166.900 | 150.922 | 7.707 | 4.152 | 1.466 | 1.357 | yes | done |
| `2D_MoSe2__aug_DZ1__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.076 | 1.967 | 261.237 | 244.056 | 20.809 | 10.061 | 1.466 | 1.357 | yes | done |
| `2D_MoSe2__aug_DZ2__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.078 | 1.969 | 318.100 | 299.411 | 11.634 | 5.594 | 1.457 | 1.348 | yes | done |
| `2D_MoSe2__aug_DZ2__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.085 | 1.976 | 539.082 | 515.073 | 33.452 | 15.025 | 1.457 | 1.348 | yes | done |
| `2D_MoSe2__aug_DZ2__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.078 | 1.969 | 366.147 | 343.702 | 12.140 | - | 1.457 | 1.348 | yes | done |
| `2D_MoSe2__aug_DZ2__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.085 | 1.976 | 529.965 | 503.057 | 47.315 | 19.238 | 1.457 | 1.348 | yes | done |
| `2D_MoSe2__aug_SZ2__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.031 | 1.918 | 68.511 | 57.952 | 5.204 | 1.819 | 1.446 | 1.334 | yes | done |
| `2D_MoSe2__aug_SZ2__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.035 | 1.923 | 97.482 | 85.328 | 11.722 | 4.425 | 1.446 | 1.334 | yes | done |
| `2D_MoSe2__aug_SZ2__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.031 | 1.918 | 65.047 | 55.473 | 4.616 | 2.128 | 1.446 | 1.334 | yes | done |
| `2D_MoSe2__aug_SZ2__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.035 | 1.923 | 91.730 | 80.825 | 12.248 | 4.559 | 1.446 | 1.334 | yes | done |
| `2D_MoSe2__aug_TZ1__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.082 | 1.972 | 674.892 | 650.007 | 18.480 | - | 1.448 | 1.339 | yes | done |
| `2D_MoSe2__aug_TZ1__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.088 | 1.978 | 1081.147 | 1051.932 | 43.866 | 21.926 | 1.449 | 1.339 | yes | done |
| `2D_MoSe2__aug_TZ1__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.082 | 1.972 | 693.328 | 669.958 | 18.732 | - | 1.448 | 1.339 | yes | done |
| `2D_MoSe2__aug_TZ1__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.088 | 1.978 | 1080.968 | 1051.462 | 43.883 | 21.978 | 1.449 | 1.339 | yes | done |
| `2D_MoSe2__aug_TZ2__gpw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.073 | 1.963 | 1048.183 | 1014.489 | 22.768 | - | 1.451 | 1.343 | yes | done |
| `2D_MoSe2__aug_TZ2__gpw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.081 | 1.971 | 1607.348 | 1565.632 | 64.952 | - | 1.451 | 1.343 | yes | done |
| `2D_MoSe2__aug_TZ2__gapw__ri3rs8_k10` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.073 | 1.963 | 1175.756 | 1141.847 | 26.632 | - | 1.451 | 1.343 | yes | done |
| `2D_MoSe2__aug_TZ2__gapw__ri4rs10_k16` | 2D_MoSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.081 | 1.971 | 1741.222 | 1703.635 | 69.850 | - | 1.451 | 1.343 | yes | done |
| `2D_WS2__aug_DZ1__gpw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.662 | 2.393 | 141.767 | 129.182 | 5.120 | 4.131 | 1.821 | 1.550 | yes | done |
| `2D_WS2__aug_DZ1__gpw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.672 | 2.403 | 247.376 | 230.952 | 17.103 | 9.223 | 1.821 | 1.550 | yes | done |
| `2D_WS2__aug_DZ1__gapw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.662 | 2.393 | 145.905 | 133.989 | 6.183 | 4.110 | 1.821 | 1.550 | yes | done |
| `2D_WS2__aug_DZ1__gapw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.672 | 2.403 | 270.147 | 254.806 | 19.693 | 10.474 | 1.821 | 1.550 | yes | done |
| `2D_WS2__aug_DZ2__gpw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.628 | 2.361 | 296.015 | 279.609 | 8.592 | - | 1.810 | 1.541 | yes | done |
| `2D_WS2__aug_DZ2__gpw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.642 | 2.375 | 459.402 | 439.192 | 25.222 | 12.847 | 1.810 | 1.541 | yes | done |
| `2D_WS2__aug_DZ2__gapw__ri3rs8_k10` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.628 | 2.361 | 305.089 | 287.300 | 9.044 | - | 1.810 | 1.541 | yes | done |
| `2D_WS2__aug_DZ2__gapw__ri4rs10_k16` | 2D_WS2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.642 | 2.375 | 497.102 | 474.416 | 24.565 | 12.555 | 1.810 | 1.541 | yes | done |
| `2D_WS2__aug_SZ2__gpw__ri3rs8_k10` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.660 | 2.390 | 49.251 | 41.644 | 3.660 | 1.739 | 1.794 | 1.526 | yes | done |
| `2D_WS2__aug_SZ2__gpw__ri4rs10_k16` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.671 | 2.402 | 87.494 | 78.125 | 11.060 | 4.939 | 1.794 | 1.526 | yes | done |
| `2D_WS2__aug_SZ2__gapw__ri3rs8_k10` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.660 | 2.390 | 46.632 | 39.426 | 3.316 | 2.010 | 1.794 | 1.526 | yes | done |
| `2D_WS2__aug_SZ2__gapw__ri4rs10_k16` | 2D_WS2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.671 | 2.402 | 77.360 | 68.710 | 9.817 | 4.432 | 1.794 | 1.526 | yes | done |
| `2D_WS2__aug_TZ1__gpw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.664 | 2.365 | 618.004 | 594.587 | 16.350 | - | 1.809 | 1.539 | yes | done |
| `2D_WS2__aug_TZ1__gpw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.676 | 2.370 | 1051.549 | 1022.429 | 31.759 | - | 1.809 | 1.539 | yes | done |
| `2D_WS2__aug_TZ1__gapw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.664 | 2.365 | 668.443 | 642.536 | 21.229 | 10.883 | 1.809 | 1.539 | yes | done |
| `2D_WS2__aug_TZ1__gapw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.676 | 2.370 | 1011.092 | 978.187 | 31.380 | - | 1.809 | 1.539 | yes | done |
| `2D_WS2__aug_TZ2__gpw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.644 | 2.375 | 1234.760 | 1189.303 | - | - | 1.812 | 1.543 | yes | done |
| `2D_WS2__aug_TZ2__gpw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.659 | 2.390 | 1730.215 | 1681.174 | 62.574 | - | 1.812 | 1.543 | yes | done |
| `2D_WS2__aug_TZ2__gapw__ri3rs8_k10` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.644 | 2.375 | 1230.614 | 1184.106 | - | - | 1.812 | 1.543 | yes | done |
| `2D_WS2__aug_TZ2__gapw__ri4rs10_k16` | 2D_WS2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.659 | 2.390 | 1616.536 | 1568.194 | 50.716 | - | 1.812 | 1.543 | yes | done |
| `2D_WSe2__aug_DZ1__gpw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.264 | 1.962 | 141.904 | 132.255 | 5.565 | 4.014 | 1.561 | 1.255 | yes | done |
| `2D_WSe2__aug_DZ1__gpw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.277 | 1.974 | 248.372 | 236.873 | 17.929 | 9.415 | 1.561 | 1.255 | yes | done |
| `2D_WSe2__aug_DZ1__gapw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.264 | 1.962 | 155.462 | 145.584 | 6.911 | 4.172 | 1.561 | 1.255 | yes | done |
| `2D_WSe2__aug_DZ1__gapw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.277 | 1.974 | 235.595 | 222.969 | 17.992 | 9.968 | 1.561 | 1.255 | yes | done |
| `2D_WSe2__aug_DZ2__gpw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.264 | 1.964 | 364.082 | 346.221 | 11.010 | - | 1.558 | 1.256 | yes | done |
| `2D_WSe2__aug_DZ2__gpw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.273 | 1.972 | 437.587 | 419.557 | 25.471 | 12.574 | 1.558 | 1.256 | yes | done |
| `2D_WSe2__aug_DZ2__gapw__ri3rs8_k10` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.264 | 1.964 | 325.197 | 310.027 | 10.653 | - | 1.558 | 1.256 | yes | done |
| `2D_WSe2__aug_DZ2__gapw__ri4rs10_k16` | 2D_WSe2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.273 | 1.972 | 492.565 | 470.832 | 42.213 | 17.595 | 1.558 | 1.256 | yes | done |
| `2D_WSe2__aug_SZ2__gpw__ri3rs8_k10` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.218 | 1.919 | 42.532 | 37.608 | 3.507 | 1.720 | 1.529 | 1.228 | yes | done |
| `2D_WSe2__aug_SZ2__gpw__ri4rs10_k16` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.235 | 1.935 | 80.091 | 72.849 | 13.021 | 5.469 | 1.529 | 1.228 | yes | done |
| `2D_WSe2__aug_SZ2__gapw__ri3rs8_k10` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.218 | 1.919 | 41.790 | 36.435 | 3.176 | 1.938 | 1.529 | 1.228 | yes | done |
| `2D_WSe2__aug_SZ2__gapw__ri4rs10_k16` | 2D_WSe2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.235 | 1.935 | 70.509 | 64.474 | 9.168 | 4.266 | 1.529 | 1.228 | yes | done |
| `2D_WSe2__aug_TZ1__gpw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 2.283 | 1.942 | 684.018 | 662.165 | 19.073 | - | 1.550 | 1.249 | yes | done |
| `2D_WSe2__aug_TZ1__gpw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 2.295 | 1.949 | 913.824 | 887.876 | 39.818 | 19.519 | 1.550 | 1.249 | yes | done |
| `2D_WSe2__aug_TZ1__gapw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 2.283 | 1.942 | 678.687 | 656.488 | 15.232 | - | 1.550 | 1.249 | yes | done |
| `2D_WSe2__aug_TZ1__gapw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 2.295 | 1.949 | 989.734 | 964.218 | 36.912 | - | 1.550 | 1.249 | yes | done |
| `2D_WSe2__aug_TZ2__gpw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 2.268 | 1.958 | 1145.612 | 1111.061 | 23.644 | - | 1.553 | 1.252 | yes | done |
| `2D_WSe2__aug_TZ2__gpw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 2.277 | 1.962 | 1631.543 | 1588.185 | 63.503 | - | 1.553 | 1.253 | yes | done |
| `2D_WSe2__aug_TZ2__gapw__ri3rs8_k10` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 2.268 | 1.958 | 1253.604 | 1213.360 | 33.766 | - | 1.553 | 1.252 | yes | done |
| `2D_WSe2__aug_TZ2__gapw__ri4rs10_k16` | 2D_WSe2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 2.277 | 1.962 | 1633.105 | 1588.293 | 63.278 | - | 1.553 | 1.253 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 6.817 | 6.817 | 20.076 | 11.884 | 1.362 | 1.158 | 4.661 | 4.661 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 6.802 | 6.802 | 32.930 | 25.153 | 3.689 | 2.908 | 4.661 | 4.661 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 6.818 | 6.818 | 21.719 | 11.585 | 1.336 | 1.116 | 4.661 | 4.661 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 6.802 | 6.802 | 32.665 | 22.533 | 3.109 | 2.424 | 4.661 | 4.661 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 6.860 | 6.860 | 46.993 | 35.559 | 2.729 | 1.863 | 4.697 | 4.697 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 6.840 | 6.840 | 65.899 | 52.774 | 6.289 | 4.244 | 4.697 | 4.697 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 6.862 | 6.862 | 45.370 | 28.443 | 2.282 | 1.702 | 4.697 | 4.697 | yes | done |
| `h_BN__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | h-BN | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 6.841 | 6.841 | 66.990 | 49.162 | 5.555 | 3.779 | 4.697 | 4.697 | yes | done |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 7.514 | 7.514 | 7.483 | 4.110 | 0.768 | 0.556 | 4.673 | 4.673 | yes | done |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 7.516 | 7.516 | 15.252 | 10.399 | 2.346 | 1.617 | 4.673 | 4.673 | yes | done |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 7.514 | 7.514 | 9.914 | 4.159 | 0.761 | 0.529 | 4.673 | 4.673 | yes | done |
| `h_BN__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | h-BN | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 7.516 | 7.516 | 17.478 | 10.447 | 2.374 | 1.619 | 4.673 | 4.673 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 7.060 | 7.060 | 117.292 | 102.855 | 4.475 | 3.149 | 4.698 | 4.698 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 7.061 | 7.061 | 179.225 | 156.805 | 9.392 | 6.962 | 4.698 | 4.698 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 7.060 | 7.060 | 129.968 | 98.963 | 4.591 | 3.081 | 4.697 | 4.697 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 7.061 | 7.061 | 162.831 | 132.707 | 8.109 | 6.144 | 4.697 | 4.697 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 7.140 | 7.140 | 242.745 | 214.306 | 9.100 | 4.929 | 4.699 | 4.699 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 7.135 | 7.135 | 283.480 | 257.138 | 16.200 | 9.664 | 4.699 | 4.699 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 7.140 | 7.140 | 246.632 | 195.556 | 7.517 | - | 4.699 | 4.699 | yes | done |
| `h_BN__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | h-BN | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 7.135 | 7.135 | 343.649 | 287.741 | 25.728 | 11.331 | 4.699 | 4.699 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 5.111 | 5.100 | 48.093 | 40.343 | 7.061 | 3.503 | 2.971 | 2.961 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 5.104 | 5.093 | 107.536 | 97.687 | 19.695 | 9.132 | 2.971 | 2.960 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 5.111 | 5.100 | 57.220 | 36.876 | 7.421 | 3.414 | 2.971 | 2.960 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 5.104 | 5.093 | 94.460 | 80.424 | 17.945 | 8.711 | 2.970 | 2.960 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 5.104 | 5.093 | 95.070 | 84.060 | 14.008 | 5.183 | 2.987 | 2.977 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 5.088 | 5.077 | 186.678 | 173.262 | 35.643 | 13.627 | 2.987 | 2.976 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 5.104 | 5.093 | 103.752 | 88.173 | 14.528 | 5.533 | 2.987 | 2.976 | yes | done |
| `O2Sn2__aug_DZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | O2Sn2 | aug-DZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 5.088 | 5.077 | 220.679 | 199.183 | 44.821 | 18.100 | 2.986 | 2.976 | yes | done |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 5.015 | 5.007 | 14.615 | 10.919 | 3.016 | 1.181 | 2.985 | 2.978 | yes | done |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 5.012 | 5.003 | 37.983 | 32.007 | 11.199 | 4.432 | 2.984 | 2.977 | yes | done |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 5.015 | 5.007 | 20.845 | 15.017 | 4.258 | 1.527 | 2.984 | 2.977 | yes | done |
| `O2Sn2__aug_SZV_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | O2Sn2 | aug-SZV-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 5.012 | 5.003 | 37.989 | 31.656 | 10.525 | 3.899 | 2.984 | 2.977 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 3/8 | 10 | 5.017 | 5.008 | 180.458 | 166.660 | 17.705 | 7.648 | 2.975 | 2.964 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gpw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GPW | 4/10 | 16 | 5.009 | 5.000 | 322.485 | 302.283 | 39.402 | 16.933 | 2.975 | 2.963 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 3/8 | 10 | 5.018 | 5.009 | 193.564 | 164.751 | 17.475 | 7.499 | 2.975 | 2.963 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-1 | GAPW | 4/10 | 16 | 5.009 | 5.000 | 350.285 | 322.226 | 41.835 | 17.389 | 2.974 | 2.962 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 3/8 | 10 | 5.047 | 5.038 | 405.265 | 378.220 | 25.814 | 9.317 | 2.984 | 2.972 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gpw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GPW | 4/10 | 16 | 5.035 | 5.026 | 693.381 | 659.682 | 98.915 | 37.081 | 2.984 | 2.972 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri3rs8_k10` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 3/8 | 10 | 5.048 | 5.038 | 395.620 | 347.043 | 33.072 | 11.919 | 2.984 | 2.972 | yes | done |
| `O2Sn2__aug_TZVP_MOLOPT_GTH_tier_2__gapw__ri4rs10_k16` | O2Sn2 | aug-TZVP-MOLOPT-GTH-tier-2 | GAPW | 4/10 | 16 | 5.036 | 5.026 | 775.693 | 712.482 | 99.418 | 33.059 | 2.983 | 2.971 | yes | done |

Detailed results will also be written to [`RESULTS.md`](RESULTS.md).
