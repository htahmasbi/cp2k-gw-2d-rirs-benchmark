#!/usr/bin/env python3
import argparse
import sys
from itertools import product
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.graph_objects as go

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_results_table as mrt

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = ROOT / "plots"

BASIS_ORDER = ["aug-SZ2", "aug-DZ1", "aug-DZ2", "aug-TZ1", "aug-TZ2"]
METHOD_ORDER = ["GPW", "GAPW"]
SETTING_ORDER = [("3", "8"), ("4", "10")]

METRICS = {
    "scf": ("SCF gap", "SCF indirect gap (eV)"),
    "scf_soc": ("SCF+SOC gap", "SCF+SOC indirect gap (eV)"),
    "gw": ("G0W0 gap", "G0W0 indirect gap (eV)"),
    "gw_soc": ("G0W0+SOC gap", "G0W0+SOC indirect gap (eV)"),
}

ROW_INDEX = {
    "gw": 0,
    "gw_soc": 1,
    "scf": 6,
    "scf_soc": 7,
}

CONFIGS = [
    (basis, method, ri, rs)
    for basis, method, (ri, rs) in product(
        BASIS_ORDER, METHOD_ORDER, SETTING_ORDER
    )
]

COLORS = [
    matplotlib.colors.to_hex(matplotlib.colormaps["tab20"](i / 19))
    for i in range(len(CONFIGS))
]


def as_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def config_label(config):
    basis, method, ri, rs = config
    return f"{basis} | {method} | {ri}/{rs}"


def read_values():
    rows = mrt.read_manifest()
    materials = []
    values = {}

    for row in rows:
        material = row["material"]
        if material not in materials:
            materials.append(material)

        config = (row["basis"], row["method"], row["ri"], row["rs"])
        raw = mrt.row_values(row)
        for metric, index in ROW_INDEX.items():
            values[(metric, material, config)] = as_float(raw[index])

    return materials, values


def offsets(dodge):
    if not dodge:
        return [0.0] * len(CONFIGS)

    width = 0.72
    step = width / (len(CONFIGS) - 1)
    return [(i - (len(CONFIGS) - 1) / 2) * step for i in range(len(CONFIGS))]


def make_static(metric, materials, values, output_dir, dpi, title):
    fig, ax = plt.subplots(figsize=(15, 8))
    x_offsets = offsets(True)
    ylabel = METRICS[metric][1]

    for index, config in enumerate(CONFIGS):
        xs = []
        ys = []
        for material_index, material in enumerate(materials):
            value = values.get((metric, material, config))
            if value is None:
                continue
            xs.append(material_index + x_offsets[index])
            ys.append(value)

        if not ys:
            continue

        ax.plot(
            xs,
            ys,
            color=COLORS[index],
            marker="o",
            markersize=4,
            linewidth=1.1,
            alpha=0.82,
            label=config_label(config),
        )

    ax.set_xticks(range(len(materials)), materials, rotation=20, ha="right")
    ax.set_xlim(-0.6, len(materials) - 0.4)
    ax.set_xlabel("Structure")
    ax.set_ylabel(ylabel)
    ax.set_title(f"{title}: {ylabel}")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(
        loc="upper left",
        bbox_to_anchor=(1.01, 1.0),
        frameon=False,
        fontsize=7.5,
    )
    fig.savefig(
        output_dir / f"gw_gaps_by_structure_{metric}.png",
        dpi=dpi,
        bbox_inches="tight",
    )
    plt.close(fig)


def make_interactive(metrics, materials, values, output_dir, title):
    traces = []
    trace_metrics = []
    x_offsets = offsets(True)

    for metric in metrics:
        for index, config in enumerate(CONFIGS):
            xs = []
            ys = []
            labels = []
            for material_index, material in enumerate(materials):
                value = values.get((metric, material, config))
                if value is None:
                    continue
                xs.append(material_index + x_offsets[index])
                ys.append(value)
                labels.append(material)

            traces.append(
                go.Scatter(
                    x=xs,
                    y=ys,
                    mode="lines+markers",
                    name=config_label(config),
                    legendgroup=config_label(config),
                    line={"color": COLORS[index], "width": 1.2},
                    marker={"color": COLORS[index], "size": 6},
                    opacity=0.85,
                    visible=(metric == metrics[0]),
                    showlegend=(metric == metrics[0]),
                    customdata=labels,
                    hovertemplate=(
                        "<b>%{customdata}</b><br>"
                        + config_label(config)
                        + "<br>"
                        + METRICS[metric][1]
                        + ": %{y:.3f} eV<extra></extra>"
                    ),
                )
            )
            trace_metrics.append(metric)

    buttons = []
    for metric in metrics:
        visible = [item == metric for item in trace_metrics]
        buttons.append(
            {
                "label": METRICS[metric][0],
                "method": "update",
                "args": [
                    {"visible": visible, "showlegend": visible},
                    {
                        "title.text": f"{title}: {METRICS[metric][1]}",
                        "yaxis.title.text": METRICS[metric][1],
                    },
                ],
            }
        )

    fig = go.Figure(data=traces)
    fig.update_layout(
        template="plotly_white",
        title=f"{title}: {METRICS[metrics[0]][1]}",
        xaxis={
            "title": "Structure",
            "tickmode": "array",
            "tickvals": list(range(len(materials))),
            "ticktext": materials,
            "range": [-0.6, len(materials) - 0.4],
        },
        yaxis={"title": METRICS[metrics[0]][1]},
        hovermode="closest",
        width=1300,
        height=750,
        legend={"x": 1.02, "y": 1, "font": {"size": 10}},
        margin={"r": 250},
        updatemenus=[
            {
                "buttons": buttons,
                "direction": "down",
                "showactive": True,
                "x": 0.0,
                "y": 1.15,
                "xanchor": "left",
                "yanchor": "top",
            }
        ],
    )
    fig.write_html(
        output_dir / "gw_gaps_by_structure.html",
        include_plotlyjs="cdn",
    )


def main():
    parser = argparse.ArgumentParser(
        description="Plot benchmark gaps by structure, one line per input setting."
    )
    parser.add_argument(
        "--metrics",
        nargs="+",
        choices=list(METRICS),
        default=list(METRICS),
        help="Gap quantities to plot.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory for generated plots.",
    )
    parser.add_argument(
        "--title",
        default="CP2K GW benchmark",
        help="Title prefix for the figures.",
    )
    parser.add_argument("--dpi", type=int, default=200, help="Static image DPI.")
    parser.add_argument("--no-html", action="store_true", help="Skip interactive HTML.")
    parser.add_argument("--no-static", action="store_true", help="Skip static PNGs.")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    materials, values = read_values()

    if not args.no_static:
        for metric in args.metrics:
            make_static(
                metric,
                materials,
                values,
                args.output_dir,
                args.dpi,
                args.title,
            )

    if not args.no_html:
        make_interactive(
            args.metrics,
            materials,
            values,
            args.output_dir,
            args.title,
        )

    print(f"Wrote plots to {args.output_dir}")


if __name__ == "__main__":
    main()
