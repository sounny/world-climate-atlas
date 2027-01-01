#!/usr/bin/env python3
"""
build_website_data.py - Compile compact single-pass JSON bundle (data/atlas_data.json),
robots.txt, and sitemap.xml for the World Climate Atlas GitHub Pages website.

All numbers derive strictly from reports/{iso3}/stats.json (100% real data).
Zero em/en dashes.
"""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import palette_utils as pu  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parent
REPORTS_DIR = REPO_ROOT / "reports"
DATA_DIR = REPO_ROOT / "data"
SITE_URL = "https://sounny.github.io/world-climate-atlas/"


def _clean(s):
    if isinstance(s, str):
        return s.replace("\u2014", "-").replace("\u2013", "-")
    return s


def main():
    stat_files = sorted(REPORTS_DIR.glob("*/stats.json"))
    assert len(stat_files) > 0, "No reports/*/stats.json found"

    countries = []
    tier_counts = {}
    continent_counts = {}
    country_count = 0
    subnational_count = 0
    total_area_km2 = 0.0
    total_pixels = 0

    for sf in stat_files:
        st = json.loads(sf.read_text(encoding="utf-8"))
        iso3 = st["iso3"]
        slug = iso3.lower()
        unit_type = st.get("unit_type", "country")
        parent_iso3 = st.get("parent_iso3")
        ns = st["national_summary"]
        b1, b12, el = ns["bio1_c"], ns["bio12_mm"], ns["elev_m"]
        cls_sorted = sorted(st["classes"], key=lambda r: -r["pct"])
        dom = cls_sorted[0]
        empty = [int(r["code"]) for r in st["classes"] if r["pixels"] == 0]
        continent = st.get("continent") or "Unassigned"
        tier = st["data_tier"]

        if unit_type == "country":
            country_count += 1
            tier_counts[tier] = tier_counts.get(tier, 0) + 1
            continent_counts[continent] = continent_counts.get(continent, 0) + 1
            total_area_km2 += float(st["boundary"]["raster_inside_area_km2"])
            total_pixels += int(st["boundary"]["inside_pixels"])
        else:
            subnational_count += 1

        compact_classes = []
        for r in st["classes"]:
            compact_classes.append({
                "c": int(r["code"]),
                "l": _clean(r["label"]),
                "a": round(float(r["area_km2"]), 2),
                "p": round(float(r["pct"]), 2),
                "t": r["bio1_mean_c"],
                "r": r["bio12_mean_mm"],
                "e": r["elev_mean_m"],
            })

        countries.append({
            "iso": iso3,
            "s": slug,
            "ut": unit_type,
            "par": parent_iso3,
            "n": _clean(st["name"]),
            "ct": _clean(continent),
            "tr": tier,
            "ar": round(float(st["boundary"]["raster_inside_area_km2"]), 2),
            "cc": int(st["chelsa_unique_valid_cells"]),
            "t_min": round(float(b1["min"]), 2),
            "t_med": round(float(b1["median"]), 2),
            "t_avg": round(float(b1["mean"]), 2),
            "t_max": round(float(b1["max"]), 2),
            "t_rng": round(float(b1["max"] - b1["min"]), 2),
            "p_min": round(float(b12["min"]), 1),
            "p_med": round(float(b12["median"]), 1),
            "p_avg": round(float(b12["mean"]), 1),
            "p_max": round(float(b12["max"]), 1),
            "p_rng": round(float(b12["max"] - b12["min"]), 1),
            "e_min": round(float(el["min"]), 0),
            "e_med": round(float(el["median"]), 0),
            "e_max": round(float(el["max"]), 0),
            "t1": round(float(st["tertiles"]["bio1_c"]["t1"]), 2),
            "t2": round(float(st["tertiles"]["bio1_c"]["t2"]), 2),
            "p1": round(float(st["tertiles"]["bio12_mm"]["p1"]), 1),
            "p2": round(float(st["tertiles"]["bio12_mm"]["p2"]), 1),
            "lr": ns["empirical_lapse_rate_c_per_1000m"],
            "rt": ns["pearson_r_bio1_elev"],
            "rp": ns["pearson_r_bio12_elev"],
            "dom": int(dom["code"]),
            "dom_l": _clean(dom["label"]),
            "dom_p": round(float(dom["pct"]), 2),
            "emp": empty,
            "prj": _clean(st["projection"]["label"]),
            "bnd": _clean(st["boundary"]["source"]),
            "cls": compact_classes,
            "ex": [
                {
                    "k": _clean(x["kind"]),
                    "t": round(float(x["bio1_c"]), 2),
                    "p": round(float(x["bio12_mm"]), 1),
                    "e": round(float(x["elev_m"]), 0),
                    "la": round(float(x["lat"]), 3),
                    "lo": round(float(x["lon"]), 3),
                }
                for x in st.get("extrema", [])
            ],
            "ci": [
                {
                    "n": _clean(c["name"]),
                    "la": round(float(c["lat"]), 3),
                    "lo": round(float(c["lon"]), 3),
                    "t": round(float(c["bio1_c"]), 2),
                    "p": round(float(c["bio12_mm"]), 1),
                    "e": round(float(c["elev_m"]), 0),
                    "c": int(c["class_code"]),
                }
                for c in st.get("cities", [])
            ],
            "fb": st.get("coastal_fallback_km"),
        })

    countries.sort(key=lambda r: r["n"].lower())

    bundle = {
        "meta": {
            "title": "World Climate Atlas",
            "period": "1981-2010",
            "source": "CHELSA v2.1 (BIO1 & BIO12) and Copernicus DEM GLO-90",
            "author": "Moulay Anwar Sounny-Slitine, PhD",
            "website": "https://sounny.com",
            "repo": "https://github.com/sounny/world-climate-atlas",
            "count": country_count,
            "subnational_count": subnational_count,
            "tiers": tier_counts,
            "continents": continent_counts,
            "total_area_km2": round(total_area_km2, 0),
            "total_pixels": total_pixels,
            "generated": date.today().isoformat(),
            "palette": {str(k): v for k, v in pu.DEFAULT_PALETTE.items()},
            "class_labels": {
                "11": "Cool & Dry",
                "12": "Cool & Moderate",
                "13": "Cool & Wet",
                "21": "Moderate & Dry",
                "22": "Moderate & Moderate",
                "23": "Moderate & Wet",
                "31": "Hot & Dry",
                "32": "Hot & Moderate",
                "33": "Hot & Wet",
            },
        },
        "countries": countries,
    }

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_json = DATA_DIR / "atlas_data.json"
    out_json.write_text(json.dumps(bundle, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    print(f"[SAVE] {out_json} ({out_json.stat().st_size / 1e3:.1f} KB, {len(countries)} countries)")

    # robots.txt
    robots = f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n"
    (REPO_ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    # sitemap.xml
    today = date.today().isoformat()
    urls = [
        f"  <url><loc>{SITE_URL}</loc><lastmod>{today}</lastmod><priority>1.0</priority></url>",
        f"  <url><loc>{SITE_URL}#explore</loc><lastmod>{today}</lastmod><priority>0.9</priority></url>",
        f"  <url><loc>{SITE_URL}#compare</loc><lastmod>{today}</lastmod><priority>0.8</priority></url>",
        f"  <url><loc>{SITE_URL}#rankings</loc><lastmod>{today}</lastmod><priority>0.8</priority></url>",
        f"  <url><loc>{SITE_URL}#methodology</loc><lastmod>{today}</lastmod><priority>0.7</priority></url>",
    ]
    for c in countries:
        urls.append(f"  <url><loc>{SITE_URL}#{c['s']}</loc><lastmod>{today}</lastmod><priority>0.6</priority></url>")
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls)
        + "\n</urlset>\n"
    )
    (REPO_ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    print(f"[SAVE] robots.txt and sitemap.xml ({len(urls)} URLs)")


if __name__ == "__main__":
    main()
