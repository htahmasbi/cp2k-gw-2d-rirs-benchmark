#!/usr/bin/env python3
"""RI_AO_RATIO 3/4/5 comparison with CP2K master cacc660a7e (README section + ri_aoratio_cacc660a7e/RESULTS.md).

Reads ri_aoratio_cacc660a7e/results/<case>/run.out and the d002a77 reference values from
results/<case>/run.out (same input, RI_AO_RATIO 4) for comparison.
"""

from pathlib import Path

import make_results_table as mrt

ROOT = Path(__file__).resolve().parents[1]
RI_DIR = ROOT / "ri_aoratio_cacc660a7e"
MATERIALS = [
    ("2D_MoS2", "2D_MoS2__aug_TZ1"),
    ("2D_MoSe2", "2D_MoSe2__aug_TZ1"),
    ("2D_WS2", "2D_WS2__aug_TZ1"),
    ("2D_WSe2", "2D_WSe2__aug_TZ1"),
    ("h-BN", "h_BN__aug_TZVP_MOLOPT_GTH_tier_1"),
    ("O2Sn2", "O2Sn2__aug_TZVP_MOLOPT_GTH_tier_1"),
]


def values(path):
    lines = path.read_text(errors="ignore").splitlines()
    n_ri = next((line.split()[-1] for line in lines if "AUTO_RI| Number of automatic RI functions" in line), "-")
    return {
        "gw": float(mrt.labelled_value(lines, "G0W0 indirect band gap (eV):")),
        "soc": float(mrt.labelled_value(lines, "G0W0+SOC indirect band gap (eV):")),
        "time": float(mrt.timer(lines, "CP2K")),
        "n_ri": n_ri,
    }


def main():
    rows = ["| Material | G0W0+SOC, RI 3 / 4 / 5 (eV) | max \\|3 − 5\\| G0W0, +SOC (meV) | RI functions 3 / 4 / 5 "
            "| time RI 3 / RI 4 | RI 4: cacc660a7e − d002a77 (meV) |",
            "|:--|:--|--:|:--|--:|--:|"]
    detail = ["| Case | G0W0 gap | G0W0+SOC gap | RI functions | CP2K (s) |", "|:--|--:|--:|--:|--:|"]
    for material, base in MATERIALS:
        v = {ri: values(RI_DIR / "results" / f"{base}__gpw__ri{ri}rs10_k16" / "run.out") for ri in (3, 4, 5)}
        old = values(ROOT / "results" / f"{base}__gpw__ri4rs10_k16" / "run.out")
        d35 = max(abs(v[3]["gw"] - v[5]["gw"]), abs(v[3]["soc"] - v[5]["soc"])) * 1000
        rows.append(
            f"| {material} | {v[3]['soc']:.3f} / {v[4]['soc']:.3f} / {v[5]['soc']:.3f} | {d35:.0f} "
            f"| {v[3]['n_ri']} / {v[4]['n_ri']} / {v[5]['n_ri']} | {v[3]['time'] / v[4]['time']:.2f} "
            f"| {(v[4]['soc'] - old['soc']) * 1000:+.0f} |"
        )
        for ri in (3, 4, 5):
            detail.append(f"| `{base}__gpw__ri{ri}rs10_k16` | {v[ri]['gw']:.3f} | {v[ri]['soc']:.3f} "
                          f"| {v[ri]['n_ri']} | {v[ri]['time']:.0f} |")
    table = "\n".join(rows)
    (RI_DIR / "RESULTS.md").write_text(
        "# RI_AO_RATIO comparison, CP2K master cacc660a7e (Otus)\n\n"
        "aug-TZVP-MOLOPT-GTH-tier-1, GPW, RS_AO_RATIO 10, 16x16 k-mesh; basis and potentials from CP2K master "
        "`data/`. Indirect gaps in eV.\n\n" + "\n".join(detail) + "\n"
    )
    readme = (ROOT / "README.md").read_text()
    readme = mrt.replace_between(readme, "<!-- ri-ratio:start -->", "<!-- ri-ratio:end -->", table)
    (ROOT / "README.md").write_text(readme)
    print(table)


if __name__ == "__main__":
    main()
