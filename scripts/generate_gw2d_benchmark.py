from pathlib import Path
import re

SRC_BS = Path('/bigdata/casus/fwuk/tahmas41/from_Jan/CP2K_GW_RIRS_Bandstructures_3D_2D')
SRC_HBN = Path('/bigdata/casus/fwuk/tahmas41/from_Jan/CP2K_GW_hBN_O2Sn2_basis_convergence')
OUT = Path('/bigdata/casus/fwuk/tahmas41/gw_benchmark_2d_20261201')
BASIS = SRC_HBN / 'BASIS_GTH_MOLOPT_AUG_for_excited_states'
BASIS_RI = SRC_HBN / 'BASIS_GTH_MOLOPT_AUG_for_excited_states_RI'
POTENTIAL = SRC_HBN / 'GTH_SOC_POTENTIALS'
CP2K = '/bigdata/casus/fwuk/tahmas41/cp2k_master_20261126/install/bin/cp2k.psmp'
ENV = '/bigdata/casus/fwuk/tahmas41/cp2k_master_20261126/env_cp2k.sh'

sources = []
for material in ['2D_MoS2', '2D_MoSe2', '2D_WS2', '2D_WSe2']:
    for basis_dir in sorted((SRC_BS / material).iterdir()):
        if basis_dir.is_dir() and (basis_dir / 'input.inp').is_file():
            basis = basis_dir.name.replace('_k16', '')
            sources.append((material, basis, basis_dir / 'input.inp'))
for material in ['h-BN', 'O2Sn2']:
    for basis_dir in sorted((SRC_HBN / material).iterdir()):
        if basis_dir.is_dir() and (basis_dir / 'G0W0' / 'run.inp').is_file():
            sources.append((material, basis_dir.name, basis_dir / 'G0W0' / 'run.inp'))

settings = [('ri3rs8_k10', 3, 8, 10), ('ri4rs10_k16', 4, 10, 16)]
methods = ['gpw', 'gapw']


def safe_name(value):
    return re.sub(r'[^A-Za-z0-9_]', '_', value)


def transform(text, material, basis, method, ri, rs, nk, project):
    lines = text.splitlines()
    out = []
    for raw in lines:
        stripped = raw.strip()
        lower = stripped.lower()
        if stripped.startswith('PROJECT '):
            out.append('  PROJECT ' + project)
            continue
        if stripped.startswith('BASIS_SET_FILE_NAME ') or stripped.startswith('POTENTIAL_FILE_NAME ') or stripped.startswith('SORT_BASIS '):
            continue
        if stripped.startswith('SCHEME MONKHORST-PACK '):
            out.append('      SCHEME MONKHORST-PACK ' + str(nk) + ' ' + str(nk) + ' 1')
            continue
        if lower.startswith('method gpw') or lower.startswith('method gapw'):
            continue
        if stripped.startswith('KPOINTS_W ') or stripped.startswith('NUM_TIME_FREQ_POINTS ') or stripped.startswith('RI_AO_RATIO ') or stripped.startswith('RS_AO_RATIO '):
            continue
        if stripped.startswith('BASIS_SET ') and not stripped.startswith('BASIS_SET ORB ') and not stripped.startswith('BASIS_SET RI ') and not stripped.startswith('BASIS_SET AUX '):
            indent = raw[:len(raw) - len(raw.lstrip())]
            out.append(indent + 'BASIS_SET ORB ' + stripped[len('BASIS_SET '):])
            continue
        out.append(raw)
        if stripped == '&DFT':
            out.append('    BASIS_SET_FILE_NAME ' + str(BASIS))
            out.append('    BASIS_SET_FILE_NAME ' + str(BASIS_RI))
            out.append('    POTENTIAL_FILE_NAME ' + str(POTENTIAL))
            out.append('    SORT_BASIS EXP')
        elif stripped == '&QS':
            out.append('      METHOD ' + method.upper())
        elif stripped == '&GW':
            out.append('        KPOINTS_W ' + str(nk) + ' ' + str(nk) + ' 1')
            out.append('        NUM_TIME_FREQ_POINTS 30')
        elif stripped == '&AUTO_RI':
            out.append('          RI_AO_RATIO ' + str(ri))
        elif stripped == '&GRID_OPTIMIZATION':
            out.append('            RS_AO_RATIO ' + str(rs))
    return '\n'.join(out) + '\n'


OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'logs').mkdir(parents=True, exist_ok=True)

cases = []
for material, basis, source in sources:
    for method in methods:
        for setting, ri, rs, nk in settings:
            case_id = safe_name(material) + '__' + safe_name(basis) + '__' + method + '__' + setting
            project = case_id
            case_dir = OUT / case_id
            case_dir.mkdir(parents=True, exist_ok=True)
            text = transform(source.read_text(errors='ignore'), material, basis, method, ri, rs, nk, project)
            if case_id == 'O2Sn2__aug_DZVP_MOLOPT_GTH_tier_1__gapw__ri4rs10_k16':
                text = text.replace('MAX_SCF 200', 'MAX_SCF 500')
                text = text.replace('ALPHA 0.1', 'ALPHA 0.05')
                text = text.replace('BETA 1.5', 'BETA 1.0')
                text = text.replace('NBROYDEN 10', 'NBROYDEN 20')
            (case_dir / 'run.inp').write_text(text)
            cases.append({
                'case_id': case_id,
                'material': material,
                'basis': basis,
                'method': method.upper(),
                'ri': ri,
                'rs': rs,
                'nk': nk,
                'source': str(source),
                'dir': str(case_dir),
            })

with (OUT / 'manifest.tsv').open('w') as handle:
    handle.write('case_id\tmaterial\tbasis\tmethod\tri\trs\tnk\tsource\tdir\n')
    for case in cases:
        handle.write('\t'.join(str(case[key]) for key in ['case_id', 'material', 'basis', 'method', 'ri', 'rs', 'nk', 'source', 'dir']) + '\n')

with (OUT / 'manifest_paths.txt').open('w') as handle:
    for case in cases:
        handle.write(case['dir'] + '\n')

array_script = f'''#!/bin/bash
#SBATCH --job-name=gw2d-bench
#SBATCH --array=0-{len(cases) - 1}%8
#SBATCH --output={OUT}/logs/gw2d_%A_%a.out
#SBATCH --error={OUT}/logs/gw2d_%A_%a.err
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
source {ENV}
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
export OMP_PLACES=cores
export OMP_PROC_BIND=true
export OMP_STACKSIZE=256M
mapfile -t CASE_DIRS < {OUT}/manifest_paths.txt
CASE_DIR=${{CASE_DIRS[$SLURM_ARRAY_TASK_ID]}}
cd "$CASE_DIR"
PROCS_PER_SOCKET=$(( SLURM_NTASKS / 2 ))
(( PROCS_PER_SOCKET > 0 )) || PROCS_PER_SOCKET=1
mpirun -np "$SLURM_NTASKS" --map-by ppr:${{PROCS_PER_SOCKET}}:socket:PE=${{SLURM_CPUS_PER_TASK}} --bind-to core {CP2K} -i run.inp > run.out 2>&1
'''
(OUT / 'submit_array.sh').write_text(array_script)
print('CASES', len(cases))
print('OUT', OUT)
print('SCRIPT', OUT / 'submit_array.sh')
