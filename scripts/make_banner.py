"""Generate the dark crimson/charcoal pipeline banner for the hontie GitHub profile."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

GROUND = "#0d0b0c"
PANEL = "#151113"
BORDER = "#2e2427"
INK = "#efe6e4"
MUTED = "#8a7f7d"
CRIMSON = "#e63946"
CRIMSON_DEEP = "#891826"
SILVER = "#b8b3b1"
GRID = "#1d1719"

STAGES = [
    ("01", "rollstitch", "CME Globex DST\ncausal roll stitch", "v1.0.0"),
    ("02", "tradesigns", "tick & quote rules\norder-flow signs", "v1.2.0"),
    ("03", "clockbars", "volume / dollar\nimbalance & runs", "v1.2.0"),
    ("04", "auditbacktest", "10-check leakage\nDSR, PBO & decay", "v1.0.0"),
    ("05", "prop-mc", "two-stage MC\nEOD DD & sizing", "v1.0.0"),
]


def main() -> None:
    out = Path(__file__).resolve().parents[1] / "assets" / "stack.png"
    out.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(13.6, 3.3), dpi=220)
    fig.patch.set_facecolor(GROUND)
    ax.set_facecolor(GROUND)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 26)
    ax.axis("off")

    # Subtle technical background grid
    for x in range(2, 100, 4):
        ax.plot([x, x], [0.8, 25.2], color=GRID, linewidth=0.5, zorder=0)
    for y in range(2, 26, 4):
        ax.plot([0.8, 99.2], [y, y], color=GRID, linewidth=0.5, zorder=0)

    # Top-left header & crimson accent bar
    ax.plot([2.2, 2.2], [20.4, 23.6], color=CRIMSON, linewidth=3.2, solid_capstyle="butt")
    ax.text(
        3.6,
        22.5,
        "hontie  /  algo r&d",
        color=INK,
        fontsize=15.5,
        fontweight="bold",
        family="monospace",
        va="center",
    )
    ax.text(
        3.6,
        20.5,
        "open-source futures microstructure, bar sampling, backtest auditing, and prop-risk tools",
        color=MUTED,
        fontsize=8.6,
        family="monospace",
        va="center",
    )

    # Top-right compact stack spec
    ax.text(
        97.8,
        22.5,
        "POLARS  ·  NUMPY  ·  PYTHON 3.11+  ·  MIT",
        color=SILVER,
        fontsize=7.8,
        family="monospace",
        ha="right",
        va="center",
    )
    ax.text(
        97.8,
        20.5,
        "strict mypy  ·  100% test coverage  ·  zero lookahead",
        color=CRIMSON,
        fontsize=7.8,
        family="monospace",
        ha="right",
        va="center",
    )

    # Horizontal divider
    ax.plot([2.2, 97.8], [18.4, 18.4], color=BORDER, linewidth=0.9, zorder=1)

    # Five pipeline cards
    n = len(STAGES)
    margin_x = 2.2
    gap = 2.3
    card_w = (100.0 - 2 * margin_x - (n - 1) * gap) / n
    card_y = 3.2
    card_h = 13.0

    for idx, (num, name, desc, ver) in enumerate(STAGES):
        x0 = margin_x + idx * (card_w + gap)
        xc = x0 + card_w / 2.0

        # Card body
        box = FancyBboxPatch(
            (x0, card_y),
            card_w,
            card_h,
            boxstyle="round,pad=0.25,rounding_size=0.6",
            facecolor=PANEL,
            edgecolor=CRIMSON_DEEP if idx in (0, 3) else BORDER,
            linewidth=1.15,
            zorder=2,
        )
        ax.add_patch(box)

        # Top crimson tick bar inside card
        ax.plot(
            [x0 + 0.9, x0 + 4.4],
            [card_y + card_h - 0.15, card_y + card_h - 0.15],
            color=CRIMSON,
            linewidth=2.2,
            solid_capstyle="butt",
            zorder=3,
        )

        # Stage index & version
        ax.text(
            x0 + 1.0,
            card_y + card_h - 2.1,
            num,
            color=CRIMSON,
            fontsize=8.2,
            fontweight="bold",
            family="monospace",
            va="center",
            zorder=4,
        )
        ax.text(
            x0 + card_w - 1.0,
            card_y + card_h - 2.1,
            ver,
            color=MUTED,
            fontsize=7.5,
            family="monospace",
            ha="right",
            va="center",
            zorder=4,
        )

        # Package name
        ax.text(
            xc,
            card_y + 7.7,
            name,
            color=INK,
            fontsize=11.0,
            fontweight="bold",
            family="monospace",
            ha="center",
            va="center",
            zorder=4,
        )

        # Subtle inner rule
        ax.plot(
            [x0 + 1.2, x0 + card_w - 1.2],
            [card_y + 5.7, card_y + 5.7],
            color=BORDER,
            linewidth=0.7,
            zorder=3,
        )

        # Description
        ax.text(
            xc,
            card_y + 2.9,
            desc,
            color=SILVER,
            fontsize=7.6,
            family="monospace",
            ha="center",
            va="center",
            linespacing=1.45,
            zorder=4,
        )

        # Connector arrow to next stage
        if idx < n - 1:
            ax_start = x0 + card_w + 0.35
            ax_end = x0 + card_w + gap - 0.35
            ym = card_y + card_h / 2.0
            ax.annotate(
                "",
                xy=(ax_end, ym),
                xytext=(ax_start, ym),
                arrowprops={
                    "arrowstyle": "-|>,head_length=0.45,head_width=0.25",
                    "color": CRIMSON,
                    "lw": 1.35,
                },
                zorder=5,
            )

    # Bottom caption line
    ax.text(
        2.2,
        1.25,
        "raw futures feed  ->  continuous bars  ->  signed flow  ->  info bars  ->  leakage/PBO gate  ->  prop sizing",
        color=MUTED,
        fontsize=7.4,
        family="monospace",
        va="center",
    )
    ax.text(
        97.8,
        1.25,
        "pip install rollstitch tradesigns clockbars auditbacktest prop-mc",
        color=SILVER,
        fontsize=7.4,
        family="monospace",
        ha="right",
        va="center",
    )

    plt.subplots_adjust(left=0.0, right=1.0, top=1.0, bottom=0.0)
    fig.savefig(out, dpi=220, facecolor=GROUND, edgecolor="none")
    plt.close(fig)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
