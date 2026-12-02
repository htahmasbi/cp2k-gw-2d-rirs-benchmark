#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from matplotlib.lines import Line2D
from plotly.subplots import make_subplots

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_results_table as mrt

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = ROOT / "plots"

BASIS_ORDER = ["aug-SZ2", "aug-DZ1", "aug-DZ2", "aug-TZ1", "aug-TZ2"]
BASIS_ALIASES = {
    "aug-SZV-MOLOPT-GTH-tier-2": "aug-SZ2",
    "aug-DZVP-MOLOPT-GTH-tier-1": "aug-DZ1",
    "aug-DZVP-MOLOPT-GTH-tier-2": "aug-DZ2",
    "aug-TZVP-MOLOPT-GTH-tier-1": "aug-TZ1",
    "aug-TZVP-MOLOPT-GTH-tier-2": "aug-TZ2",
}
BASIS_LABELS = {
    "aug-SZ2": "SZV-2",
    "aug-DZ1": "DZVP-1",
    "aug-DZ2": "DZVP-2",
    "aug-TZ1": "TZVP-1",
    "aug-TZ2": "TZVP-2",
}
CLASSES = [
    ("GPW", "3", "8"),
    ("GPW", "4", "10"),
    ("GAPW", "3", "8"),
    ("GAPW", "4", "10"),
]
CONFIGS = [
    (basis, method, ri, rs)
    for basis in BASIS_ORDER
    for method, ri, rs in CLASSES
]
CONFIG_INDEX = {config: index for index, config in enumerate(CONFIGS)}

METHOD_COLORS = {"GPW": "#1f77b4", "GAPW": "#e07b00"}
SETTING_MARKERS = {("3", "8"): "o", ("4", "10"): "s"}
PLOTLY_SETTING_SYMBOLS = {("3", "8"): "circle", ("4", "10"): "square"}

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


def as_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def canonical_basis(value):
    return BASIS_ALIASES.get(value, value)


def config_label(config):
    basis, method, ri, rs = config
    return f"{BASIS_LABELS.get(basis, basis)} {method} {ri}/{rs}"


def class_label(method, ri, rs):
    return f"{method} {ri}/{rs}"


def read_values():
    rows = mrt.read_manifest()
    materials = []
    values = {}

    for row in rows:
        material = row["material"]
        if material not in materials:
            materials.append(material)

        config = (
            canonical_basis(row["basis"]),
            row["method"],
            row["ri"],
            row["rs"],
        )
        if config not in CONFIG_INDEX:
            continue

        raw = mrt.row_values(row)
        for metric, index in ROW_INDEX.items():
            values[(metric, material, config)] = as_float(raw[index])

    return materials, values


def legend_handles():
    handles = []
    for method, ri, rs in CLASSES:
        handles.append(
            Line2D(
                [0],
                [0],
                marker=SETTING_MARKERS[(ri, rs)],
                linestyle="None",
                markerfacecolor=METHOD_COLORS[method],
                markeredgecolor="white",
                markeredgewidth=0.5,
                markersize=8,
                label=class_label(method, ri, rs),
            )
        )
    return handles


def style_panel(ax, material, metric, values, tick_fontsize):
    xs = []
    ys = []
    colors = []
    markers = []

    for index, config in enumerate(CONFIGS):
        value = values.get((metric, material, config))
        if value is None:
            continue
        xs.append(index)
        ys.append(value)
        colors.append(METHOD_COLORS[config[1]])
        markers.append(SETTING_MARKERS[(config[2], config[3])])

    for group in range(len(BASIS_ORDER)):
        if group % 2 == 0:
            ax.axvspan(group * 4 - 0.5, group * 4 + 3.5, color="0.965", zorder=0)

    for boundary in range(1, len(BASIS_ORDER)):
        ax.axvline(boundary * 4 - 0.5, color="0.82", linewidth=0.7, zorder=1)

    for x, y, color, marker in zip(xs, ys, colors, markers):
        ax.scatter(
            [x],
            [y],
            s=52,
            marker=marker,
            color=color,
            edgecolor="white",
            linewidth=0.5,
            zorder=3,
        )

    ax.set_xticks(
        range(len(CONFIGS)),
        [config_label(config) for config in CONFIGS],
        rotation=90,
        fontsize=tick_fontsize,
    )
    ax.set_xlim(-0.6, len(CONFIGS) - 0.4)
    ax.set_xlabel("Basis | method | RI/RS")
    ax.set_ylabel(METRICS[metric][1])
    ax.grid(axis="y", alpha=0.25)
    ax.tick_params(axis="x", length=2, pad=2)

    if ys:
        span = max(max(ys) - min(ys), 0.1)
        ax.set_ylim(min(ys) - 0.12 * span, max(ys) + 0.22 * span)


def make_combined(metric, materials, values, output_dir, dpi, title):
    fig, axes = plt.subplots(3, 2, figsize=(20, 15), constrained_layout=True)

    for ax, material in zip(axes.flat, materials):
        style_panel(ax, material, metric, values, tick_fontsize=6.5)
        ax.set_title(material, fontsize=12)

    fig.legend(
        handles=legend_handles(),
        loc="upper center",
        bbox_to_anchor=(0.5, 0.975),
        ncol=4,
        frameon=False,
        fontsize=9,
    )
    fig.suptitle(f"{title}: {METRICS[metric][1]}", fontsize=15, y=1.0)
    fig.savefig(
        output_dir / f"gap_by_setting_{metric}.png",
        dpi=dpi,
        bbox_inches="tight",
    )
    plt.close(fig)


def make_individual(metric, materials, values, output_dir, dpi, title):
    metric_dir = output_dir / "by_structure" / metric
    metric_dir.mkdir(parents=True, exist_ok=True)

    for material in materials:
        fig, ax = plt.subplots(figsize=(14, 6), constrained_layout=True)
        style_panel(ax, material, metric, values, tick_fontsize=8)
        ax.set_title(f"{material}: {METRICS[metric][1]}", fontsize=14)
        ax.legend(
            handles=legend_handles(),
            title="Method | RI/RS",
            loc="upper left",
            bbox_to_anchor=(1.01, 1.0),
            frameon=False,
            fontsize=9,
        )
        fig.savefig(
            metric_dir / f"{material.replace('/', '_')}.png",
            dpi=dpi,
            bbox_inches="tight",
        )
        plt.close(fig)


def make_interactive(metrics, materials, values, output_dir, title):
    rows = 3
    cols = 2
    fig = make_subplots(
        rows=rows,
        cols=cols,
        subplot_titles=materials,
        vertical_spacing=0.12,
        horizontal_spacing=0.08,
    )

    trace_metrics = []
    trace_material_indexes = []

    for metric in metrics:
        for material_index, material in enumerate(materials):
            row = material_index // cols + 1
            col = material_index % cols + 1

            for class_index, (method, ri, rs) in enumerate(CLASSES):
                xs = []
                ys = []
                customdata = []

                for basis_index, basis in enumerate(BASIS_ORDER):
                    config = (basis, method, ri, rs)
                    value = values.get((metric, material, config))
                    if value is None:
                        continue
                    xs.append(basis_index * len(CLASSES) + class_index)
                    ys.append(value)
                    customdata.append([material, config_label(config)])

                label = class_label(method, ri, rs)
                fig.add_trace(
                    go.Scatter(
                        x=xs,
                        y=ys,
                        mode="markers",
                        name=label,
                        legendgroup=label,
                        showlegend=(metric == metrics[0] and material_index == 0),
                        visible=(metric == metrics[0]),
                        marker={
                            "color": METHOD_COLORS[method],
                            "symbol": PLOTLY_SETTING_SYMBOLS[(ri, rs)],
                            "size": 8,
                            "line": {"color": "white", "width": 0.6},
                        },
                        customdata=customdata,
                        hovertemplate=(
                            "<b>%{customdata[0]}</b><br>"
                            "%{customdata[1]}<br>"
                            + METRICS[metric][1]
                            + ": %{y:.3f} eV<extra></extra>"
                        ),
                    ),
                    row=row,
                    col=col,
                )
                trace_metrics.append(metric)
                trace_material_indexes.append(material_index)

    buttons = []
    for metric in metrics:
        visible = [item == metric for item in trace_metrics]
        showlegend = [
            item == metric and material_index == 0
            for item, material_index in zip(trace_metrics, trace_material_indexes)
        ]

        yaxis_updates = {}
        for index in range(1, len(materials) + 1):
            axis = "yaxis" if index == 1 else f"yaxis{index}"
            yaxis_updates[axis] = {
                "title": {"text": METRICS[metric][1]},
                "autorange": True,
            }

        buttons.append(
            {
                "label": METRICS[metric][0],
                "method": "update",
                "args": [
                    {"visible": visible, "showlegend": showlegend},
                    {
                        **yaxis_updates,
                        "title": {"text": f"{title}: {METRICS[metric][1]}"},
                    },
                ],
            }
        )

    fig.update_layout(
        template="plotly_white",
        title={"text": f"{title}: {METRICS[metrics[0]][1]}", "y": 0.985},
        width=1600,
        height=1550,
        hovermode="closest",
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "xanchor": "center",
            "x": 0.5,
        },
        margin={"t": 170, "r": 50, "b": 70, "l": 80},
        updatemenus=[
            {
                "buttons": buttons,
                "direction": "down",
                "showactive": True,
                "x": 0.0,
                "y": 1.12,
                "xanchor": "left",
                "yanchor": "top",
            }
        ],
    )
    fig.update_xaxes(
        tickmode="array",
        tickvals=list(range(len(CONFIGS))),
        ticktext=[config_label(config) for config in CONFIGS],
        tickangle=90,
        tickfont={"size": 8},
        title_text="Basis | method | RI/RS",
    )
    fig.update_yaxes(title_text=METRICS[metrics[0]][1])
    fig.update_annotations(font_size=13)

    fig.write_html(
        output_dir / "gap_by_setting.html",
        include_plotlyjs="cdn",
    )


def main():
    parser = argparse.ArgumentParser(
        description="Plot each structure's gap for every basis/method/RI-RS setting."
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
    parser.add_argument(
        "--no-individual",
        action="store_true",
        help="Skip per-structure PNG files.",
    )
    parser.add_argument("--no-html", action="store_true", help="Skip interactive HTML.")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    materials, values = read_values()

    for metric in args.metrics:
        make_combined(
            metric,
            materials,
            values,
            args.output_dir,
            args.dpi,
            args.title,
        )
        if not args.no_individual:
            make_individual(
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
