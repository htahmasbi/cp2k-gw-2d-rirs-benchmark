#!/bin/bash
#SBATCH --array=0-17%8
#SBATCH --no-requeue
#SBATCH --job-name=gw2d_ri_cacc660a7e
#SBATCH --output=/scratch/hpc-prf-nniap/hpchota/gw_benchmark_2d_cacc660a7e_ri/logs/gw2d_%A_%a.out
#SBATCH --error=/scratch/hpc-prf-nniap/hpchota/gw_benchmark_2d_cacc660a7e_ri/logs/gw2d_%A_%a.err
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=8
#SBATCH --cpus-per-task=4
#SBATCH --time=02:00:00
#SBATCH --mem-per-cpu=7800M
#SBATCH --partition=largemem
#SBATCH --account=hpc-prf-nniap
set -euo pipefail
source "/scratch/hpc-prf-nniap/hpchota/cp2k_master_20261208_otus/env_cp2k_gcc.sh"
mapfile -t CASE_DIRS < "/scratch/hpc-prf-nniap/hpchota/gw_benchmark_2d_cacc660a7e_ri/manifest_paths.txt"
cd "${CASE_DIRS[$SLURM_ARRAY_TASK_ID]}"
srun "/scratch/hpc-prf-nniap/hpchota/cp2k_master_20261208_otus/install_gcc/bin/cp2k.psmp" -i run.inp > run.out 2>&1
