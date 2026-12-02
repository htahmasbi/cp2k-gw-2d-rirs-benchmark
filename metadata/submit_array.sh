#!/bin/bash
#SBATCH --job-name=gw2d-bench
#SBATCH --array=0-119%8
#SBATCH --output=/bigdata/casus/fwuk/tahmas41/gw_benchmark_2d_20261201/logs/gw2d_%A_%a.out
#SBATCH --error=/bigdata/casus/fwuk/tahmas41/gw_benchmark_2d_20261201/logs/gw2d_%A_%a.err
#SBATCH --get-user-env
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=8
#SBATCH --ntasks-per-socket=4
#SBATCH --cpus-per-task=4
#SBATCH --time=02:00:00
#SBATCH --mem-per-cpu=7800M
#SBATCH --account=casus
#SBATCH --partition=cpu-genoa-casus
source /etc/profile.d/lmod.sh
source /bigdata/casus/fwuk/tahmas41/cp2k_master_20261126/env_cp2k.sh
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
export OMP_PLACES=cores
export OMP_PROC_BIND=true
export OMP_STACKSIZE=256M
mapfile -t CASE_DIRS < /bigdata/casus/fwuk/tahmas41/gw_benchmark_2d_20261201/manifest_paths.txt
CASE_DIR=${CASE_DIRS[$SLURM_ARRAY_TASK_ID]}
cd "$CASE_DIR"
PROCS_PER_SOCKET=$(( SLURM_NTASKS / 2 ))
(( PROCS_PER_SOCKET > 0 )) || PROCS_PER_SOCKET=1
mpirun -np "$SLURM_NTASKS" --map-by ppr:${PROCS_PER_SOCKET}:socket:PE=${SLURM_CPUS_PER_TASK} --bind-to core /bigdata/casus/fwuk/tahmas41/cp2k_master_20261126/install/bin/cp2k.psmp -i run.inp > run.out 2>&1
