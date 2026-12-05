#!/usr/bin/env python3
"""
Generate the stack map for the profile README.

The point of this diagram is not decoration: it is to show that the four public
repositories are not four unrelated demos but two working functions that share
one output — a defensible document.

    1. DETECT   compliance-sentinel  ->  forensics-lab
    2. DOCUMENT mica-whitepaper-framework

Regenerate with:

    python3 scripts/make_stack_map.py

Output: assets/stack-map.svg

Why SVG and not PNG: GitHub renders SVG inline in Markdown, the text stays
selectable and searchable, and the file re-colours itself in dark mode because
every colour is set explicitly on the element rather than inherited.
"""
import os
import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

# Palette — matches the figure colours used in the other repositories.
BLUE = "#1f6feb"
GREEN = "#2f9e44"
AMBER = "#b7791f"
GREY = "#6e7781"
DARK = "#1f2328"
LIGHT = "#f6f8fa"
BORDER = "#d0d7de"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "svg.fonttype": "none",   # keeps text selectable in the SVG
})


def box(ax, x, y, w, h, face, edge, lw=1.6, radius=0.28):
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={radius}",
        linewidth=lw, facecolor=face, edgecolor=edge, zorder=2))


def arrow(ax, x0, y0, x1, y1, color, lw=2.0, style="-|>", rad=0.0):
    ax.add_patch(FancyArrowPatch(
        (x0, y0), (x1, y1), arrowstyle=style, mutation_scale=16,
        linewidth=lw, color=color, zorder=3,
        connectionstyle=f"arc3,rad={rad}"))


def build():
    fig, ax = plt.subplots(figsize=(13.6, 8.4))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")
    ax.set_xlim(0, 13.6)
    ax.set_ylim(0, 8.4)
    ax.axis("off")

    # ---------------- Header ----------------
    ax.text(6.8, 8.10, "One output, two functions, four repositories",
            color=DARK, fontsize=19, fontweight="bold", ha="center", va="center")
    ax.text(6.8, 7.70,
            "Every obligation ends in a document. Every alert ends in the same place.",
            color=GREY, fontsize=11, ha="center", va="center", style="italic")

    # ================================================================
    # FUNCTION 1 — DETECT (top band)
    # ================================================================
    ax.add_patch(FancyBboxPatch((0.30, 4.55), 12.95, 2.85,
                                boxstyle="round,pad=0.0,rounding_size=0.22",
                                facecolor="#f0f6ff", edgecolor=BLUE,
                                linewidth=1.0, linestyle=(0, (5, 3)), zorder=1))
    ax.text(0.72, 7.12, "DETECT", color=BLUE, fontsize=11.5, fontweight="bold",
            ha="left", va="center")
    ax.text(1.86, 7.12, "— find the obligation, then investigate the exposure",
            color=GREY, fontsize=9.6, ha="left", va="center", style="italic")

    # repo 1: compliance-sentinel
    box(ax, 0.72, 5.05, 5.35, 1.68, "white", BLUE)
    ax.text(1.02, 6.44, "compliance-sentinel", color=BLUE, fontsize=12.5,
            fontweight="bold", ha="left", va="center")
    ax.text(1.02, 6.12, "Regulatory horizon scanning", color=DARK, fontsize=9.4,
            ha="left", va="center")
    for i, line in enumerate([
        "Scout → Analyst → Risk Scorer → HITL",
        "Citation-backed, schema-constrained output",
        "No model ever files or changes policy",
    ]):
        ax.text(1.02, 5.72 - i * 0.24, "· " + line, color=GREY, fontsize=8.4,
                ha="left", va="center")

    # repo 2: forensics-lab
    box(ax, 7.28, 5.05, 5.35, 1.68, "white", BLUE)
    ax.text(7.58, 6.44, "crypto-aml-forensics-lab", color=BLUE, fontsize=12.5,
            fontweight="bold", ha="left", va="center")
    ax.text(7.58, 6.12, "On-chain KYT & RBA case work", color=DARK, fontsize=9.4,
            ha="left", va="center")
    for i, line in enumerate([
        "Trigger → OSINT → typology → risk score",
        "Direct vs indirect exposure, hop decay",
        "Observed evidence separated from modelled hops",
    ]):
        ax.text(7.58, 5.72 - i * 0.24, "· " + line, color=GREY, fontsize=8.4,
                ha="left", va="center")

    # arrow between the two detect repos
    arrow(ax, 6.12, 5.89, 7.23, 5.89, BLUE)
    ax.text(6.67, 6.06, "alert", color=BLUE, fontsize=8.4, ha="center",
            va="bottom", style="italic")

    # ================================================================
    # Junction — the shared output
    # ================================================================
    arrow(ax, 6.80, 5.00, 6.80, 4.28, GREY, lw=2.2)
    ax.text(6.95, 4.62, "evidence", color=GREY, fontsize=8.6, ha="left",
            va="center", style="italic")

    # ================================================================
    # FUNCTION 2 — DOCUMENT (bottom band)
    # ================================================================
    ax.add_patch(FancyBboxPatch((0.30, 1.45), 12.95, 2.72,
                                boxstyle="round,pad=0.0,rounding_size=0.22",
                                facecolor="#f1fbf4", edgecolor=GREEN,
                                linewidth=1.0, linestyle=(0, (5, 3)), zorder=1))
    ax.text(0.72, 3.88, "DOCUMENT", color=GREEN, fontsize=11.5,
            fontweight="bold", ha="left", va="center")
    ax.text(2.34, 3.88, "— turn the requirement into something a supervisor will accept",
            color=GREY, fontsize=9.6, ha="left", va="center", style="italic")

    # repo 3: mica-whitepaper-framework
    box(ax, 0.72, 1.95, 12.20, 1.63, "white", GREEN)
    ax.text(1.02, 3.32, "mica-whitepaper-framework", color=GREEN, fontsize=12.5,
            fontweight="bold", ha="left", va="center")
    ax.text(1.02, 3.02, "Reg. (EU) 2023/1114 · Title II", color=DARK, fontsize=9.4,
            ha="left", va="center")

    # three columns of artefacts
    cols = [
        ("Requirements", ["Annex I (Parts A–J)", "Title III / IV divergence"]),
        ("Evidence", ["Redlining matrix, 5 channels", "Generated 300-dpi figure"]),
        ("Control", ["Pre-publication gate", "Audit log & sign-off"]),
    ]
    for i, (title, items) in enumerate(cols):
        cx = 1.02 + i * 4.05
        ax.text(cx, 2.64, title.upper(), color=GREEN, fontsize=7.8,
                fontweight="bold", ha="left", va="center", alpha=0.85)
        for j, it in enumerate(items):
            ax.text(cx, 2.34 - j * 0.24, "· " + it, color=GREY, fontsize=8.4,
                    ha="left", va="center")

    # ================================================================
    # The line that ties it together
    # ================================================================
    ax.add_patch(FancyBboxPatch((0.30, 0.62), 12.95, 0.62,
                                boxstyle="round,pad=0.0,rounding_size=0.14",
                                facecolor=DARK, edgecolor="none", zorder=2))
    ax.text(6.78, 0.93,
            "Working in the gap: compliance knows what is required,  "
            "engineering knows how to prove it —  I build the layer where the two meet.",
            color="white", fontsize=10.4, fontweight="bold",
            ha="center", va="center", zorder=3)

    ax.text(6.8, 0.30,
            "Public repositories · methodology and case work only · no client data, "
            "no production credentials",
            color=GREY, fontsize=8.2, ha="center", va="center", style="italic")

    out = os.path.join(OUT, "stack-map.svg")
    fig.savefig(out, format="svg", facecolor="white", bbox_inches="tight",
                pad_inches=0.22)
    # PNG twin for visual review, written outside the repo
    fig.savefig("/tmp/_stack-map-review.png", dpi=110,
                facecolor="white", bbox_inches="tight", pad_inches=0.22)
    plt.close(fig)
    print(f"written: {out}")
    print(f"size:    {os.path.getsize(out)/1024:.1f} KB")


if __name__ == "__main__":
    build()
