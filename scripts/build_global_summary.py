#!/usr/bin/env python3
"""
build_global_summary.py - Aggregate all completed country stats.json files
into global tables, overview chart, GLOBAL_SUMMARY.md, and README.md.

Attribution: Moulay Anwar Sounny-Slitine, PhD | sounny.com | December 2026
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.gridspec import GridSpec
import numpy as np
from PIL import Image

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import palette_utils as pu  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parent
DATA_DIR = REPO_ROOT / "data"
REPORTS_DIR = REPO_ROOT / "reports"
OUT_FULL_DIR = REPO_ROOT / "outputs_full"

FONT_DIR = Path(r"C:\Windows\Fonts")
FP = {
    "serif_bold": FontProperties(fname=str(FONT_DIR / "georgiab.ttf")),
    "sans": FontProperties(fname=str(FONT_DIR / "segoeui.ttf")),
    "sans_semi": FontProperties(
        fname=str(FONT_DIR / ("seguisb.ttf" if (FONT_DIR / "seguisb.ttf").exists() else "segoeuib.ttf"))
    ),
    "sans_bold": FontProperties(fname=str(FONT_DIR / "segoeuib.ttf")),
}
PALETTE = pu.DEFAULT_PALETTE
PAPER = "#FFFFFF"
INK = "#1D2024"
MUTED = "#4B525A"
HAIRLINE = "#D0D4D8"


def _clean(s: str) -> str:
    return s.replace("\u2014", "-").replace("\u2013", "-")


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    stat_files = sorted(REPORTS_DIR.glob("*/stats.json"))
    print(f"[GLOBAL] Found {len(stat_files)} completed country stats.json files")
    if not stat_files:
        print("[GLOBAL] Nothing to aggregate yet.")
        return

    rows = []
    all_stats = []
    for sf in stat_files:
        st = json.loads(sf.read_text(encoding="utf-8"))
        if st.get("unit_type", "country") != "country":
            continue
        all_stats.append(st)
        ns = st["national_summary"]
        b1, b12, el = ns["bio1_c"], ns["bio12_mm"], ns["elev_m"]
        cls_sorted = sorted(st["classes"], key=lambda r: -r["pct"])
        dom = cls_sorted[0]
        empty = [str(r["code"]) for r in st["classes"] if r["pixels"] == 0]
        rows.append({
            "iso3": st["iso3"],
            "name": st["name"],
            "continent": st.get("continent") or "Unassigned",
            "data_tier": st["data_tier"],
            "area_km2": round(st["boundary"]["raster_inside_area_km2"], 2),
            "chelsa_cells": st["chelsa_unique_valid_cells"],
            "bio1_min_c": b1["min"],
            "bio1_median_c": b1["median"],
            "bio1_mean_c": b1["mean"],
            "bio1_max_c": b1["max"],
            "bio1_range_c": round(b1["max"] - b1["min"], 2),
            "bio12_min_mm": b12["min"],
            "bio12_median_mm": b12["median"],
            "bio12_mean_mm": b12["mean"],
            "bio12_max_mm": b12["max"],
            "bio12_range_mm": round(b12["max"] - b12["min"], 1),
            "elev_min_m": el["min"],
            "elev_max_m": el["max"],
            "lapse_rate_c_per_1000m": ns["empirical_lapse_rate_c_per_1000m"],
            "dominant_class": dom["code"],
            "dominant_label": dom["label"],
            "dominant_pct": dom["pct"],
            "empty_classes": ";".join(empty),
            "cities_count": len(st.get("cities", [])),
            "bio12_saturated_pixels": int(st.get("bio12_saturated_pixels") or 0),
            "raw_nan_b1": int(st.get("raw_nan_counts", {}).get("bio1", 0)),
            "raw_nan_b12": int(st.get("raw_nan_counts", {}).get("bio12", 0)),
        })

    rows.sort(key=lambda r: r["name"].lower())

    # Save master CSV
    csv_path = DATA_DIR / "global_countries_index.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"[SAVE] {csv_path} ({len(rows)} rows)")

    # Tier & continent breakdowns
    tiers = {}
    continents = {}
    empty_11 = [r["name"] for r in rows if "11" in r["empty_classes"].split(";") and r["data_tier"] == "full"]
    empty_33 = [r["name"] for r in rows if "33" in r["empty_classes"].split(";") and r["data_tier"] == "full"]
    for r in rows:
        tiers[r["data_tier"]] = tiers.get(r["data_tier"], 0) + 1
        c = r["continent"]
        continents[c] = continents.get(c, 0) + 1

    full_rows = [r for r in rows if r["data_tier"] == "full"]
    hottest = sorted(full_rows, key=lambda r: -r["bio1_mean_c"])[:10]
    coldest = sorted(full_rows, key=lambda r: r["bio1_mean_c"])[:10]
    wettest = sorted(full_rows, key=lambda r: -r["bio12_mean_mm"])[:10]
    driest = sorted(full_rows, key=lambda r: r["bio12_mean_mm"])[:10]
    widest_t = sorted(full_rows, key=lambda r: -r["bio1_range_c"])[:10]
    widest_p = sorted(full_rows, key=lambda r: -r["bio12_range_mm"])[:10]
    steepest_lr = sorted([r for r in full_rows if r["lapse_rate_c_per_1000m"] is not None], key=lambda r: r["lapse_rate_c_per_1000m"])[:10]

    # Global overview figure
    fig = plt.figure(figsize=(14.0, 8.6), dpi=250)
    fig.patch.set_facecolor(PAPER)
    fig.text(0.055, 0.932, f"World Climate Atlas - Global Overview ({len(rows)} Countries & Territories)", fontproperties=FP["serif_bold"], fontsize=19.0, color=INK)
    fig.text(0.055, 0.896, "CHELSA v2.1 (BIO1 & BIO12, 1981-2010) and Copernicus DEM GLO-90  |  Equal-area per-country analysis", fontproperties=FP["sans"], fontsize=9.5, color=MUTED)
    fig.add_artist(plt.Line2D([0.055, 0.955], [0.878, 0.878], color=HAIRLINE, lw=0.8))

    gs = GridSpec(2, 2, figure=fig, left=0.125, right=0.955, top=0.835, bottom=0.105, wspace=0.34, hspace=0.38)

    # Panel A: Global country mean BIO1 vs mean BIO12
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_facecolor("#FAFAFA")
    xs = [r["bio1_mean_c"] for r in rows]
    ys = [max(r["bio12_mean_mm"], 1.0) for r in rows]
    cs = [PALETTE[r["dominant_class"]] for r in rows]
    ax1.scatter(xs, ys, c=cs, s=36, alpha=0.88, edgecolors="#3E444C", lw=0.45, zorder=3)
    ax1.set_yscale("log")
    ax1.set_title("A.  Mean Temperature vs Precipitation by Country", loc="left", fontproperties=FP["serif_bold"], fontsize=10.8, color=INK, pad=8)
    ax1.set_xlabel("Country Mean BIO1 (°C)", fontproperties=FP["sans_semi"], fontsize=8.8, color=INK)
    ax1.set_ylabel("Country Mean BIO12 (mm/yr, log)", fontproperties=FP["sans_semi"], fontsize=8.8, color=INK)
    ax1.grid(True, color="#E4E7EA", lw=0.5, zorder=1)
    for sp in ("top", "right"):
        ax1.spines[sp].set_visible(False)

    # Compact 3x3 bivariate dominant-class legend inset inside Panel A (bottom-left clear corner)
    leg_ax = ax1.inset_axes([0.04, 0.08, 0.19, 0.30])
    leg_ax.set_xlim(0, 3)
    leg_ax.set_ylim(0, 3)
    leg_ax.set_aspect("equal")
    for yi in range(3):
        for xi in range(3):
            code = (xi + 1) * 10 + (yi + 1)
            hex_col = PALETTE[code]
            leg_ax.add_patch(plt.Rectangle((xi + 0.04, yi + 0.04), 0.92, 0.92, facecolor=hex_col, edgecolor="#3E444C", lw=0.35))
            leg_ax.text(xi + 0.5, yi + 0.5, str(code), ha="center", va="center", fontproperties=FP["sans_semi"], fontsize=5.2, color=pu.text_color_for(hex_col))
    leg_ax.set_xticks([])
    leg_ax.set_yticks([])
    leg_ax.set_xlabel("Temp ->", fontproperties=FP["sans"], fontsize=5.4, color=MUTED, labelpad=1.5)
    leg_ax.set_ylabel("Rain ->", fontproperties=FP["sans"], fontsize=5.4, color=MUTED, labelpad=1.5)
    leg_ax.set_title("Dom. class", fontproperties=FP["sans_semi"], fontsize=5.6, color=INK, pad=2.0)
    for sp in leg_ax.spines.values():
        sp.set_visible(False)

    # Panel B: Widest Temperature Range (top 10 full countries)
    ax2 = fig.add_subplot(gs[0, 1])
    w10 = widest_t[::-1]
    ax2.barh([r["name"][:22] for r in w10], [r["bio1_range_c"] for r in w10], color=PALETTE[31], height=0.68, zorder=3)
    for i, r in enumerate(w10):
        ax2.text(r["bio1_range_c"] + 0.6, i, f"{r['bio1_range_c']:.1f}°C", va="center", fontproperties=FP["sans_semi"], fontsize=7.6, color=INK)
    ax2.set_xlim(0, max(r["bio1_range_c"] for r in w10) * 1.24)
    ax2.set_title("B.  Largest Internal Temperature Range (BIO1)", loc="left", fontproperties=FP["serif_bold"], fontsize=10.8, color=INK, pad=8)
    ax2.set_xlabel("Internal BIO1 Range, Max - Min (°C)", fontproperties=FP["sans_semi"], fontsize=8.6, color=INK)
    ax2.grid(axis="x", color="#E4E7EA", lw=0.5, zorder=1)
    for sp in ("top", "right"):
        ax2.spines[sp].set_visible(False)

    # Panel C: Wettest Means (top 5)
    ax3 = fig.add_subplot(gs[1, 0])
    w5 = wettest[:5][::-1]
    ax3.barh([r["name"][:22] for r in w5], [r["bio12_mean_mm"] for r in w5], color=PALETTE[13], height=0.62, zorder=3)
    for i, r in enumerate(w5):
        ax3.text(r["bio12_mean_mm"] + 45, i, f"{r['bio12_mean_mm']:,.0f} mm/yr", va="center", fontproperties=FP["sans_semi"], fontsize=7.4, color=INK)
    ax3.set_xlim(0, max(r["bio12_mean_mm"] for r in w5) * 1.36)
    ax3.set_title("C.  Highest Mean Annual Precipitation (Top 5)", loc="left", fontproperties=FP["serif_bold"], fontsize=10.8, color=INK, pad=8)
    ax3.set_xlabel("Mean Annual Precipitation, BIO12 (mm/yr)", fontproperties=FP["sans_semi"], fontsize=8.6, color=INK)
    ax3.grid(axis="x", color="#E4E7EA", lw=0.5, zorder=1)
    for sp in ("top", "right"):
        ax3.spines[sp].set_visible(False)

    # Panel D: Driest Means (top 5)
    ax4 = fig.add_subplot(gs[1, 1])
    d5 = driest[:5][::-1]
    ax4.barh([r["name"][:22] for r in d5], [r["bio12_mean_mm"] for r in d5], color=PALETTE[21], height=0.62, zorder=3)
    for i, r in enumerate(d5):
        ax4.text(r["bio12_mean_mm"] + 1.5, i, f"{r['bio12_mean_mm']:.1f} mm/yr", va="center", fontproperties=FP["sans_semi"], fontsize=7.4, color=INK)
    ax4.set_xlim(0, max(r["bio12_mean_mm"] for r in d5) * 1.40)
    ax4.set_title("D.  Lowest Mean Annual Precipitation (Top 5)", loc="left", fontproperties=FP["serif_bold"], fontsize=10.8, color=INK, pad=8)
    ax4.set_xlabel("Mean Annual Precipitation, BIO12 (mm/yr)", fontproperties=FP["sans_semi"], fontsize=8.6, color=INK)
    ax4.grid(axis="x", color="#E4E7EA", lw=0.5, zorder=1)
    for sp in ("top", "right"):
        ax4.spines[sp].set_visible(False)

    fig.add_artist(plt.Line2D([0.055, 0.955], [0.048, 0.048], color=HAIRLINE, lw=0.75))
    fig.text(0.5, 0.026, "Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  January 2027  |  Sources: CHELSA v2.1, Copernicus DEM GLO-90, GADM 4.1", ha="center", va="center", fontproperties=FP["sans"], fontsize=7.6, color=MUTED)

    OUT_FULL_DIR.mkdir(parents=True, exist_ok=True)
    ov_png = OUT_FULL_DIR / "global_overview_charts.png"
    ov_jpg = DATA_DIR / "global_overview_charts.jpg"
    fig.savefig(ov_png, dpi=250, facecolor=PAPER)
    plt.close(fig)
    with Image.open(ov_png) as im:
        rgb = im.convert("RGB")
        if rgb.width > 1600:
            rgb = rgb.resize((1600, int(round(rgb.height * 1600 / rgb.width))), Image.Resampling.LANCZOS)
        rgb.save(ov_jpg, "JPEG", quality=88, optimize=True)
    print(f"[SAVE] {ov_jpg}")

    summary_json = {
        "total_units": len(rows),
        "tiers": tiers,
        "continents": continents,
        "full_countries_with_empty_11_cool_dry": len(empty_11),
        "full_countries_with_empty_33_hot_wet": len(empty_33),
        "hottest_top10": [{"iso3": r["iso3"], "name": r["name"], "bio1_mean_c": r["bio1_mean_c"]} for r in hottest],
        "coldest_top10": [{"iso3": r["iso3"], "name": r["name"], "bio1_mean_c": r["bio1_mean_c"]} for r in coldest],
        "wettest_top10": [{"iso3": r["iso3"], "name": r["name"], "bio12_mean_mm": r["bio12_mean_mm"]} for r in wettest],
        "driest_top10": [{"iso3": r["iso3"], "name": r["name"], "bio12_mean_mm": r["bio12_mean_mm"]} for r in driest],
        "widest_temp_range_top10": [{"iso3": r["iso3"], "name": r["name"], "bio1_range_c": r["bio1_range_c"]} for r in widest_t],
        "widest_precip_range_top10": [{"iso3": r["iso3"], "name": r["name"], "bio12_range_mm": r["bio12_range_mm"]} for r in widest_p],
        "steepest_lapse_rate_top10": [{"iso3": r["iso3"], "name": r["name"], "lapse_rate_c_per_1000m": r["lapse_rate_c_per_1000m"]} for r in steepest_lr],
    }
    (DATA_DIR / "global_summary_stats.json").write_text(_clean(json.dumps(summary_json, indent=2)), encoding="utf-8")

    # Write GLOBAL_SUMMARY.md
    gs_lines = [
        "# World Climate Atlas - Global Summary (1981-2010)",
        "",
        f"**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  ",
        f"**Coverage:** `{len(rows)}` land countries and territories (`full`: `{tiers.get('full', 0)}`, `small`: `{tiers.get('small', 0)}`, `microstate`: `{tiers.get('microstate', 0)}`)  ",
        f"**Data:** CHELSA v2.1 (`BIO1` and `BIO12`, `1981-2010`), Copernicus DEM GLO-90, GADM 4.1 (`MAR+ESH` unified for Morocco; `XCA` Caspian Sea excluded)",
        "",
        "![Global Overview Charts](data/global_overview_charts.jpg)",
        "",
        "## Matrix Sparsity Among Full-Resolution Countries",
        "",
        f"- Countries with **`0.00%` Cool & Dry (`11`)**: `{len(empty_11)}` of `{len(full_rows)}` full units.",
        f"- Countries with **`0.00%` Hot & Wet (`33`)**: `{len(empty_33)}` of `{len(full_rows)}` full units.",
        "",
        "## Global Rankings (Full-Resolution Countries, `>= 100` CHELSA Cells)",
        "",
        "### Largest Internal Temperature Range (`BIO1` max - min)",
        "| Rank | Country | Range (°C) | Mean (°C) |",
        "| ---: | :--- | ---: | ---: |",
    ]
    for i, r in enumerate(widest_t, 1):
        gs_lines.append(f"| {i} | [{r['name']}](reports/{r['iso3'].lower()}/REPORT.md) | {r['bio1_range_c']:.1f} | {r['bio1_mean_c']:.1f} |")

    gs_lines += [
        "",
        "### Highest Mean Annual Precipitation (`BIO12`)",
        "| Rank | Country | Mean (mm/yr) | Max (mm/yr) |",
        "| ---: | :--- | ---: | ---: |",
    ]
    for i, r in enumerate(wettest, 1):
        gs_lines.append(f"| {i} | [{r['name']}](reports/{r['iso3'].lower()}/REPORT.md) | {r['bio12_mean_mm']:,.0f} | {r['bio12_max_mm']:,.0f} |")

    gs_lines += [
        "",
        "### Lowest Mean Annual Precipitation (`BIO12`)",
        "| Rank | Country | Mean (mm/yr) | Min (mm/yr) |",
        "| ---: | :--- | ---: | ---: |",
    ]
    for i, r in enumerate(driest, 1):
        gs_lines.append(f"| {i} | [{r['name']}](reports/{r['iso3'].lower()}/REPORT.md) | {r['bio12_mean_mm']:.1f} | {r['bio12_min_mm']:.1f} |")

    sat_rows = sorted(
        [r for r in rows if r["bio12_saturated_pixels"] > 0 or (r["raw_nan_b1"] == 0 and r["raw_nan_b12"] > 0)],
        key=lambda r: (-r["bio12_max_mm"], -r["bio12_saturated_pixels"]),
    )
    gs_lines += [
        "",
        "### Temperature-Elevation Slope (Latitude-Confounded for Large/Polar Units)",
        "",
        "> **Methodological caveat:** Unadjusted regression of 200 m elevation-bin medians against elevation conflates latitudinal cooling with adiabatic lapse rate for wide-latitude and polar units. Values steeper than the dry adiabatic lapse rate (`-9.8 °C / 1,000 m`), such as Australia (`-10.59 °C/km`) and Antarctica (`-9.95 °C/km`), reflect latitude confounding rather than pure atmospheric lapse rate.",
        "",
        "| Rank | Country | Slope (°C / 1,000 m) | Max Elev. (m) |",
        "| ---: | :--- | ---: | ---: |",
    ]
    for i, r in enumerate(steepest_lr, 1):
        gs_lines.append(f"| {i} | [{r['name']}](reports/{r['iso3'].lower()}/REPORT.md) | {r['lapse_rate_c_per_1000m']:.2f} | {r['elev_max_m']:,.0f} |")

    gs_lines += [
        "",
        "## CHELSA v2.1 BIO12 uint16 Saturation Disclosure (`6,553.5 mm/yr` Ceiling)",
        "",
        "CHELSA v2.1 distributes `BIO12` as `uint16` with scale `0.1` and nodata sentinel `65535` (`6,553.5 mm/yr`). Where valid `BIO1` pixels coincide with `BIO12 == 65535`, hyper-wet cells exceed or hit the `uint16` ceiling and are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in those units represent lower bounds.",
        "",
        f"Affected country/territory units detected (`{len(sat_rows)}`): "
        + ", ".join(
            f"{r['name']} ({r['bio12_max_mm']:,.1f} mm/yr, {r['bio12_saturated_pixels']:,} native capped cells)" if r['bio12_saturated_pixels'] > 0
            else f"{r['name']} ({r['bio12_max_mm']:,.1f} mm/yr, {r['raw_nan_b12']:,} rasterized fill px)"
            for r in sat_rows[:18]
        )
        + ("." if len(sat_rows) <= 18 else f", and {len(sat_rows) - 18} additional units (see individual reports)."),
    ]

    (REPO_ROOT / "GLOBAL_SUMMARY.md").write_text(_clean("\n".join(gs_lines) + "\n"), encoding="utf-8")

    # Write README.md with complete linked 252-country directory + US Regions & States section
    sub_rows = []
    for sf in stat_files:
        st = json.loads(sf.read_text(encoding="utf-8"))
        if st.get("unit_type") == "subnational":
            ns = st["national_summary"]
            cls_sorted = sorted(st["classes"], key=lambda r: -r["pct"])
            dom = cls_sorted[0]
            sub_rows.append({
                "iso3": st["iso3"],
                "name": st["name"],
                "area_km2": round(st["boundary"]["raster_inside_area_km2"], 2),
                "bio1_mean_c": ns["bio1_c"]["mean"],
                "bio12_mean_mm": ns["bio12_mm"]["mean"],
                "dominant_class": dom["code"],
                "dominant_label": dom["label"],
            })
    sub_rows.sort(key=lambda r: r["name"].lower())

    rd_lines = [
        "# World Climate Atlas (CHELSA v2.1, 1981-2010)",
        "",
        "**Live Interactive Atlas:** https://sounny.github.io/world-climate-atlas/",
        "",
        f"Global thermo-pluviometric bivariate 3D relief atlas covering **{len(rows)} countries and territories** (plus **{len(sub_rows)} standalone US regional and state plates**), built in Python by **Moulay Anwar Sounny-Slitine, PhD** (`sounny.com`).",
        "",
        "Each country includes:",
        "- `4:5` social poster (`map_4x5.png` locally, web preview committed in `outputs_web/{iso3}/map_4x5.jpg`)",
        "- `A4` print poster PNG and vector-text PDF (`outputs_full/{iso3}/map_a4.pdf`, local Drive archive)",
        "- 3-panel climate-topography summary chart (`summary_chart.jpg` committed in `outputs_web/{iso3}/`)",
        "- Structured report (`reports/{iso3}/REPORT.md`), full metrics (`stats.json`), and 9-class table (`classes.csv`)",
        "",
        "See [GLOBAL_SUMMARY.md](GLOBAL_SUMMARY.md) for global rankings and [DECISIONS.md](DECISIONS.md) for boundary, palette, projection, and storage decisions.",
        "",
        "## Complete Country & Territory Index",
        "",
        "| ISO3 | Country / Territory | Continent | Tier | Area (km²) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Dominant Class | Report |",
        "| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | :--- |",
    ]
    for r in rows:
        area_s = f"{r['area_km2']:,.0f}" if r["area_km2"] >= 10 else f"{r['area_km2']:.2f}"
        rd_lines.append(
            f"| `{r['iso3']}` | {r['name']} | {r['continent']} | `{r['data_tier']}` | {area_s} | {r['bio1_mean_c']:.1f} | {r['bio12_mean_mm']:,.0f} | {r['dominant_class']} ({r['dominant_label']}) | [Report](reports/{r['iso3'].lower()}/REPORT.md) |"
        )
    if sub_rows:
        rd_lines += [
            "",
            f"## US Regions & Featured States ({len(sub_rows)})",
            "",
            "| Code | Region / State | Area (km²) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Dominant Class | Report |",
            "| :--- | :--- | ---: | ---: | ---: | :--- | :--- |",
        ]
        for sr in sub_rows:
            rd_lines.append(
                f"| `{sr['iso3']}` | {sr['name']} | {sr['area_km2']:,.0f} | {sr['bio1_mean_c']:.1f} | {sr['bio12_mean_mm']:,.0f} | {sr['dominant_class']} ({sr['dominant_label']}) | [Report](reports/{sr['iso3'].lower()}/REPORT.md) |"
            )
    (REPO_ROOT / "README.md").write_text(_clean("\n".join(rd_lines) + "\n"), encoding="utf-8")
    print("[DONE] Wrote GLOBAL_SUMMARY.md, README.md, global_countries_index.csv, global_summary_stats.json")


if __name__ == "__main__":
    main()
