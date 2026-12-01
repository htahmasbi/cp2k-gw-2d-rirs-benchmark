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
    band = ROOT / "results" / case_id / "bandstructure_SCF_and_G0W0"

    if not out.exists():
        return ["pending"] * 8 + ["no", "pending"]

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
        "yes" if band.exists() else "no",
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
        "Band file",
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


def main():
    rows = read_manifest()
    table = make_table(rows)
    RESULTS.write_text("# Detailed results\n\n" + table + "\n")

    readme = README.read_text()
    start = readme.index("## Results\n")
    end = readme.index("Detailed results will also be written")
    readme = readme[:start] + "## Results\n\n" + table + "\n\n" + readme[end:]
    README.write_text(readme)


if __name__ == "__main__":
    main()
