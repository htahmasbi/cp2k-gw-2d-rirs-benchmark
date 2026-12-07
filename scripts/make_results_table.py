from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "metadata" / "manifest.tsv"
README = ROOT / "README.md"
RESULTS = ROOT / "RESULTS.md"

BASIS_NAMES = {
    "aug-DZ1": "aug-DZVP-MOLOPT-GTH-tier-1",
    "aug-DZ2": "aug-DZVP-MOLOPT-GTH-tier-2",
    "aug-SZ2": "aug-SZV-MOLOPT-GTH-tier-2",
    "aug-TZ1": "aug-TZVP-MOLOPT-GTH-tier-1",
    "aug-TZ2": "aug-TZVP-MOLOPT-GTH-tier-2",
}


def read_manifest():
    lines = MANIFEST.read_text().splitlines()
    keys = lines[0].split("\t")
    return [dict(zip(keys, line.split("\t"))) for line in lines[1:] if line.strip()]


def timer(lines, name):
    for line in reversed(lines):
        parts = line.split()
        if len(parts) >= 6 and parts[0] == name:
            return parts[-2]
    return "-"


def labelled_value(lines, label):
    for line in reversed(lines):
        if label in line and ":" in line:
            value = line.rsplit(":", 1)[1].strip().split()
            if value:
                return value[0]
    return "-"


def row_values(row):
    case_id = row["case_id"]
    out = ROOT / "results" / case_id / "run.out"

    if not out.exists():
        return ["pending"] * 8 + ["pending"]

    lines = out.read_text(errors="ignore").splitlines()
    status = "done" if any("PROGRAM ENDED AT" in line for line in lines) else "running"

    return [
        labelled_value(lines, "G0W0 indirect band gap (eV):"),
        labelled_value(lines, "G0W0+SOC indirect band gap (eV):"),
        timer(lines, "CP2K"),
        timer(lines, "run_gw"),
        timer(lines, "compute_W0"),
        timer(lines, "cp_cfm_heevd"),
        labelled_value(lines, "SCF indirect band gap (eV):"),
        labelled_value(lines, "SCF+SOC indirect band gap (eV):"),
        status,
    ]


def make_table(rows):
    header = [
        "Case",
        "Material",
        "Basis",
        "Method",
        "RI/RS",
        "k",
        "G0W0 gap",
        "G0W0+SOC gap",
        "CP2K (s)",
        "run_gw (s)",
        "compute_W0 (s)",
        "cp_cfm_heevd (s)",
        "SCF gap",
        "SCF+SOC gap",
        "Status",
    ]
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(["---"] * len(header)) + "|"]

    for row in rows:
        values = [
            f"`{row['case_id']}`",
            row["material"],
            BASIS_NAMES.get(row["basis"], row["basis"]),
            row["method"],
            f"{row['ri']}/{row['rs']}",
            row["nk"],
        ] + row_values(row)
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines)


# Basis-set comparison shown in the README: GPW, RI_AO_RATIO 4, RS_AO_RATIO 10, 16x16 k-mesh.
REFERENCE = ("GPW", "4", "10", "16")
CHOSEN = "aug-TZVP-MOLOPT-GTH-tier-1"
COMPARED = [
    ("aug-TZVP-MOLOPT-GTH-tier-2", "TZVP-2"),
    ("aug-DZVP-MOLOPT-GTH-tier-2", "DZVP-2"),
    ("aug-DZVP-MOLOPT-GTH-tier-1", "DZVP-1"),
    ("aug-SZV-MOLOPT-GTH-tier-2", "SZV-2"),
]


def basis_choice_table(rows):
    """G0W0+SOC gap with the chosen basis and the deviation of the other basis sets from it."""
    data = {}
    materials = []
    for row in rows:
        if (row["method"], row["ri"], row["rs"], row["nk"]) != REFERENCE:
            continue
        values = row_values(row)
        try:
            gap, seconds = float(values[1]), float(values[2])
        except ValueError:
            continue
        if row["material"] not in materials:
            materials.append(row["material"])
        data[(row["material"], BASIS_NAMES.get(row["basis"], row["basis"]))] = (gap, seconds)

    header = ["Material", "G0W0+SOC gap, TZVP-1 (eV)"]
    header += [f"{label} − TZVP-1 (eV)" for _, label in COMPARED]
    header += ["CP2K time TZVP-1 (s)", "time TZVP-2 / TZVP-1"]
    lines = ["| " + " | ".join(header) + " |", "|:--|" + "|".join(["--:"] * (len(header) - 1)) + "|"]
    for material in materials:
        ref = data.get((material, CHOSEN))
        if ref is None:
            continue
        cells = [material, f"{ref[0]:.3f}"]
        for basis, _ in COMPARED:
            other = data.get((material, basis))
            cells.append(f"{other[0] - ref[0]:+.3f}" if other else "-")
        tz2 = data.get((material, "aug-TZVP-MOLOPT-GTH-tier-2"))
        cells += [f"{ref[1]:.0f}", f"{tz2[1] / ref[1]:.2f}" if tz2 else "-"]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def replace_between(text, start_marker, end_marker, body):
    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker, start)
    return text[:start] + "\n" + body + "\n" + text[end:]


def main():
    rows = read_manifest()
    RESULTS.write_text(
        "# Detailed results\n\nAll 120 cases, ROSI (`cpu-genoa-casus`, 1 node, 8 MPI x 4 OpenMP). "
        "Gaps are indirect gaps in eV; timings in seconds.\n\n" + make_table(rows) + "\n"
    )
    readme = README.read_text()
    readme = replace_between(
        readme, "<!-- basis-choice:start -->", "<!-- basis-choice:end -->", basis_choice_table(rows)
    )
    README.write_text(readme)


if __name__ == "__main__":
    main()
