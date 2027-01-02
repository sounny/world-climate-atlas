#!/usr/bin/env python3
"""
build_us_suite.py - Rebuild national USA map with proper cartographic insets
(Contiguous US + Alaska inset + Hawaii inset) and generate 9 standalone US
regional and state plates:
  US-CONUS (Lower 48), US-AK (Alaska), US-HI (Hawaii),
  US-FL (Florida), US-CA (California), US-TX (Texas),
  US-WI (Wisconsin), US-MN (Minnesota), US-NY (New York).

Reuses palette_utils.py and build_country.py rendering/analytics helpers.
All data are 100% real empirical datasets (CHELSA v2.1, Copernicus DEM GLO-90,
GADM 4.1 ADM1, Natural Earth 10m). Zero em/en dashes.
"""

from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
from pyproj import Transformer
import rasterio
from rasterio.crs import CRS as RioCRS
from rasterio.enums import Resampling
from rasterio.features import geometry_mask
from rasterio.transform import from_origin
from rasterio.warp import reproject
from scipy.ndimage import distance_transform_edt
from shapely.geometry import Point, box, mapping, shape
from shapely.ops import transform as shp_transform
from shapely.ops import unary_union

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import build_country as bc  # noqa: E402
import palette_utils as pu  # noqa: E402

USA_1_GEOJSON = bc.BOUNDARIES_DIR / "gadm41_USA_1.json"
USA_STATES_OUT = bc.LC_ROOT / "outputs" / "usa_states"
USA_FULL_CACHE = bc.LC_ROOT / "outputs" / "usa" / "display_cache.npz"
GREAT_LAKES_GEOJSON = bc.DATA_DIR / "great_lakes_ne10m.geojson"

CONUS_PROJ = "+proj=aea +lat_1=29.5 +lat_2=45.5 +lat_0=37.5 +lon_0=-96 +datum=WGS84 +units=m +no_defs"

# Tight display crop for the 8 main Hawaiian Islands (stats still use full GADM polygon)
HI_MAIN_BBOX_4326 = (-160.55, 18.75, -154.65, 22.35)

TARGET_STATES = [
    ("US-AK", "ak", "Alaska"),
    ("US-HI", "hi", "Hawaii"),
    ("US-FL", "fl", "Florida"),
    ("US-CA", "ca", "California"),
    ("US-TX", "tx", "Texas"),
    ("US-WI", "wi", "Wisconsin"),
    ("US-MN", "mn", "Minnesota"),
    ("US-NY", "ny", "New York"),
]


def weighted_percentiles(values: np.ndarray, weights: np.ndarray, qs: list[float]) -> list[float]:
    order = np.argsort(values)
    v = values[order]
    w = weights[order]
    cw = np.cumsum(w)
    total = cw[-1]
    out = []
    for q in qs:
        target = (q / 100.0) * total
        idx = int(np.searchsorted(cw, target, side="left"))
        idx = min(max(idx, 0), len(v) - 1)
        out.append(float(v[idx]))
    return out


def weighted_summary(values: np.ndarray, weights: np.ndarray) -> dict:
    qs = [0, 5, 25, 100.0 / 3.0, 50, 200.0 / 3.0, 75, 95, 100]
    p = weighted_percentiles(values, weights, qs)
    wsum = float(weights.sum())
    mean = float(np.sum(values * weights) / max(wsum, 1e-12))
    var = float(np.sum(weights * (values - mean) ** 2) / max(wsum, 1e-12))
    return {
        "min": round(p[0], 3),
        "p05": round(p[1], 3),
        "p25": round(p[2], 3),
        "t1": round(p[3], 3),
        "median": round(p[4], 3),
        "mean": round(mean, 3),
        "t2": round(p[5], 3),
        "p75": round(p[6], 3),
        "p95": round(p[7], 3),
        "max": round(p[8], 3),
        "std": round(math.sqrt(max(var, 0.0)), 3),
    }


def load_usa1_geometries():
    gl_union = None
    if GREAT_LAKES_GEOJSON.exists():
        gl_data = json.loads(GREAT_LAKES_GEOJSON.read_text(encoding="utf-8"))
        gl_union = unary_union([shape(f["geometry"]).buffer(0) for f in gl_data["features"]])
        print(f"[LAKES] Loaded Great Lakes mask ({len(gl_data['features'])} lakes) from {GREAT_LAKES_GEOJSON.name}", flush=True)

    gl_states = {"US-WI", "US-MN", "US-NY", "US-MI", "US-OH", "US-PA", "US-IL", "US-IN"}
    data = json.loads(USA_1_GEOJSON.read_text(encoding="utf-8"))
    by_iso = {}
    conus_parts = []
    for feat in data["features"]:
        props = feat.get("properties") or {}
        iso1 = str(props.get("ISO_1") or "").upper()
        name1 = str(props.get("NAME_1") or "")
        geom = bc.drop_degenerate_parts(shape(feat["geometry"])).buffer(0)
        if gl_union is not None and iso1 in gl_states:
            geom = bc.drop_degenerate_parts(geom.difference(gl_union)).buffer(0)
        by_iso[iso1] = (name1, geom)
        if iso1 not in ("US-AK", "US-HI"):
            conus_parts.append(geom)
    conus_geom = bc.drop_degenerate_parts(unary_union(conus_parts))
    return by_iso, conus_geom, gl_union


def build_conus_dem_grid(conus_geom_4326):
    """Build a crisp 2600-wide CONUS Albers DEM grid by compositing usa + 48 state caches."""
    tr_fwd = Transformer.from_crs("EPSG:4326", CONUS_PROJ, always_xy=True)
    geom_proj = shp_transform(lambda xs, ys: tr_fwd.transform(xs, ys), conus_geom_4326.segmentize(0.15))
    minx, miny, maxx, maxy = geom_proj.bounds
    pad_x = 0.025 * (maxx - minx)
    pad_y = 0.035 * (maxy - miny)
    minx -= pad_x
    maxx += pad_x
    miny -= pad_y
    maxy += pad_y

    nx = 2600
    ny = int(round(nx * (maxy - miny) / (maxx - minx)))
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny
    dst_transform = from_origin(minx, maxy, dx, dy)
    dst_crs = RioCRS.from_proj4(CONUS_PROJ)
    extent = (minx, maxx, miny, maxy)

    dem_conus = np.full((ny, nx), np.nan, dtype=np.float32)

    # Seed from full USA DEM cache (single fast read; avoids downloading 600 MB of 48 state caches from Drive)
    with np.load(USA_FULL_CACHE) as z:
        src_dem = z["dem"].astype(np.float32)
        se = [float(x) for x in z["extent"]]
        scrs = RioCRS.from_proj4(str(z["crs"][0]))
        stf = from_origin(se[0], se[3], (se[1] - se[0]) / src_dem.shape[1], (se[3] - se[2]) / src_dem.shape[0])
        reproject(
            source=src_dem,
            destination=dem_conus,
            src_transform=stf,
            src_crs=scrs,
            src_nodata=np.nan,
            dst_transform=dst_transform,
            dst_crs=dst_crs,
            dst_nodata=np.nan,
            resampling=Resampling.bilinear,
        )

    print(f"[CONUS] Built {nx}x{ny} Albers DEM grid from usa/display_cache.npz (pixel={dx/1000:.2f} km)", flush=True)
    return dem_conus, extent, CONUS_PROJ


def prepare_region_data(code: str, name: str, g_4326, dem_raw: np.ndarray, extent: tuple[float, float, float, float], proj4: str, wide_or_polar: bool = False):
    """Build masked DEM + CHELSA BIO1 & BIO12 arrays for a single US region/state."""
    ny, nx = dem_raw.shape
    minx, maxx, miny, maxy = extent
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny
    pixel_km2 = (dx * dy) / 1e6
    transform = from_origin(minx, maxy, dx, dy)
    dst_crs = RioCRS.from_proj4(proj4)

    p_params = bc.parse_proj_params(proj4)
    lon0 = float(p_params.get("lon_0", 0.0))

    tr_fwd = Transformer.from_crs("EPSG:4326", proj4, always_xy=True)
    tr_inv = Transformer.from_crs(proj4, "EPSG:4326", always_xy=True)

    g_unwrapped = bc.unwrap_longitudes(g_4326, lon0) if wide_or_polar else g_4326
    geom_proj_raw = shp_transform(
        lambda xs, ys: tr_fwd.transform(xs, ys),
        g_unwrapped.segmentize(0.4 if wide_or_polar else 0.08),
    )
    geom_proj, heal_dist = bc.heal_draw_geometry(geom_proj_raw, dx)

    inside = geometry_mask([mapping(geom_proj)], out_shape=(ny, nx), transform=transform, invert=True)
    inside_count = int(inside.sum())
    assert inside_count > 0, f"{code}: empty raster mask"

    # Extract CHELSA v2.1 BIO1 & BIO12
    bio1_arr, _ = bc.read_chelsa_to_grid(bc.BIO1_GLOBAL, 0.1, -273.15, g_4326.bounds, (ny, nx), transform, dst_crs, wide_or_polar)
    bio12_arr, _ = bc.read_chelsa_to_grid(bc.BIO12_GLOBAL, 0.1, 0.0, g_4326.bounds, (ny, nx), transform, dst_crs, wide_or_polar)
    valid_b1_cells, total_b1_cells = bc.count_unique_chelsa_cells(bc.BIO1_GLOBAL, g_4326, wide_or_polar)
    bio12_sat_cells = bc.count_bio12_saturated_cells(bc.BIO1_GLOBAL, bc.BIO12_GLOBAL, g_4326, wide_or_polar)

    raw_nan_b1 = int((inside & ~np.isfinite(bio1_arr)).sum())
    raw_nan_b12 = int((inside & ~np.isfinite(bio12_arr)).sum())
    raw_nan_dem = int((inside & ~np.isfinite(dem_raw)).sum())

    for arr, nan_cnt in ((bio1_arr, raw_nan_b1), (bio12_arr, raw_nan_b12)):
        if nan_cnt > 0:
            valid_m = inside & np.isfinite(arr)
            _, indices = distance_transform_edt(~valid_m, return_indices=True)
            fill_m = inside & ~np.isfinite(arr)
            arr[fill_m] = arr[tuple(ix[fill_m] for ix in indices)]

    dem_filled = dem_raw.copy()
    if raw_nan_dem > 0:
        valid_d = inside & np.isfinite(dem_filled)
        if valid_d.any():
            _, indices = distance_transform_edt(~valid_d, return_indices=True)
            fill_d = inside & ~np.isfinite(dem_filled)
            dem_filled[fill_d] = dem_filled[tuple(ix[fill_d] for ix in indices)]
        else:
            dem_filled[inside] = 0.0
    dem_unclipped = dem_filled.copy()
    dem_unclipped[~np.isfinite(dem_unclipped)] = 0.0

    return {
        "code": code,
        "name": name,
        "g_4326": g_4326,
        "geom_proj": geom_proj,
        "proj4": proj4,
        "extent": extent,
        "ny": ny,
        "nx": nx,
        "dx": dx,
        "dy": dy,
        "pixel_km2": pixel_km2,
        "transform": transform,
        "tr_fwd": tr_fwd,
        "tr_inv": tr_inv,
        "inside": inside,
        "inside_count": inside_count,
        "bio1": bio1_arr,
        "bio12": bio12_arr,
        "dem": dem_filled,
        "dem_unclipped": dem_unclipped,
        "valid_b1_cells": valid_b1_cells,
        "total_b1_cells": total_b1_cells,
        "bio12_sat_cells": bio12_sat_cells,
        "raw_nan_b1": raw_nan_b1,
        "raw_nan_b12": raw_nan_b12,
        "raw_nan_dem": raw_nan_dem,
        "heal_dist": heal_dist,
    }


def classify_grid(reg: dict, t1: float, t2: float, p1: float, p2: float) -> np.ndarray:
    ny, nx = reg["ny"], reg["nx"]
    inside = reg["inside"]
    b1, b12 = reg["bio1"], reg["bio12"]

    tx = np.ones((ny, nx), dtype=np.uint8)
    tx[b1 >= t1] = 2
    tx[b1 >= t2] = 3
    py = np.ones((ny, nx), dtype=np.uint8)
    py[b12 >= p1] = 2
    py[b12 >= p2] = 3

    out = np.zeros((ny, nx), dtype=np.uint8)
    out[inside] = (tx[inside] * 10 + py[inside]).astype(np.uint8)
    return out


def compute_display_bbox_proj(geom_proj, bbox_4326: tuple[float, float, float, float], tr_fwd) -> tuple[float, float, float, float]:
    w, s, e, n = bbox_4326
    bb_p = shp_transform(lambda xs, ys: tr_fwd.transform(xs, ys), box(w, s, e, n).segmentize(0.2))
    minx, miny, maxx, maxy = bb_p.bounds
    return (minx, maxx, miny, maxy)


def sample_cities_for_regions(regions: list[dict], max_cities: int = 12) -> list[dict]:
    cand = []
    for pl in bc._CACHE["places"]:
        lon_p, lat_p = pl["lon"], pl["lat"]
        pt = Point(lon_p, lat_p)
        for reg in regions:
            gminx, gminy, gmaxx, gmaxy = reg["g_4326"].bounds
            if not (gminx <= lon_p <= gmaxx and gminy <= lat_p <= gmaxy):
                continue
            if not reg["g_4326"].contains(pt):
                continue
            px, py = reg["tr_fwd"].transform(lon_p, lat_p)
            minx, maxx, miny, maxy = reg["extent"]
            col = int(round((px - minx) / reg["dx"] - 0.5))
            row = int(round((maxy - py) / reg["dy"] - 0.5))
            if not (0 <= row < reg["ny"] and 0 <= col < reg["nx"] and reg["inside"][row, col]):
                continue
            code = int(reg["bivar"][row, col])
            cand.append({
                "name": pl["name"],
                "lat": round(lat_p, 4),
                "lon": round(lon_p, 4),
                "pop": pl["pop"],
                "is_capital": pl["is_capital"],
                "bio1_c": round(float(reg["bio1"][row, col]), 2),
                "bio12_mm": round(float(reg["bio12"][row, col]), 1),
                "elev_m": round(float(reg["dem"][row, col]), 1),
                "class_code": code,
                "class_label": bc.CLASS_LABELS[code],
            })
            break
    return bc._dedupe_cities(cand, max_cities=max_cities)


def save_subnational_plate(reg: dict, display_extent_override=None, is_hawaii_crop: bool = False):
    code = reg["code"]
    slug = code.lower()
    name = reg["name"]
    inside = reg["inside"]
    b1_in = reg["bio1"][inside].astype(np.float64)
    b12_in = reg["bio12"][inside].astype(np.float64)
    dem_in = reg["dem"][inside].astype(np.float64)

    t1, t2 = np.percentile(b1_in, [100.0 / 3.0, 200.0 / 3.0])
    p1, p2 = np.percentile(b12_in, [100.0 / 3.0, 200.0 / 3.0])
    bivar = classify_grid(reg, float(t1), float(t2), float(p1), float(p2))
    reg["bivar"] = bivar

    total_area_km2 = float(reg["inside_count"] * reg["pixel_km2"])
    class_rows = []
    for ccode in (11, 21, 31, 12, 22, 32, 13, 23, 33):
        sel = bivar == ccode
        n_px = int(sel.sum())
        area_km2 = float(n_px * reg["pixel_km2"])
        pct = 100.0 * area_km2 / max(total_area_km2, 1e-9)
        if n_px > 0:
            bs1, bs12, ds = reg["bio1"][sel], reg["bio12"][sel], reg["dem"][sel]
            class_rows.append({
                "code": ccode,
                "label": bc.CLASS_LABELS[ccode],
                "temp_tertile": ccode // 10,
                "precip_tertile": ccode % 10,
                "pixels": n_px,
                "area_km2": round(area_km2, 2),
                "pct": round(pct, 2),
                "bio1_mean_c": round(float(bs1.mean()), 2),
                "bio1_min_c": round(float(bs1.min()), 2),
                "bio1_max_c": round(float(bs1.max()), 2),
                "bio12_mean_mm": round(float(bs12.mean()), 1),
                "bio12_min_mm": round(float(bs12.min()), 1),
                "bio12_max_mm": round(float(bs12.max()), 1),
                "elev_mean_m": round(float(ds.mean()), 1),
                "elev_max_m": round(float(ds.max()), 1),
            })
        else:
            class_rows.append({
                "code": ccode,
                "label": bc.CLASS_LABELS[ccode],
                "temp_tertile": ccode // 10,
                "precip_tertile": ccode % 10,
                "pixels": 0,
                "area_km2": 0.0,
                "pct": 0.0,
                "bio1_mean_c": None,
                "bio1_min_c": None,
                "bio1_max_c": None,
                "bio12_mean_mm": None,
                "bio12_min_mm": None,
                "bio12_max_mm": None,
                "elev_mean_m": None,
                "elev_max_m": None,
            })

    # 200 m elevation bins
    elev_bins = []
    e_lo = max(-200, int(math.floor(float(dem_in.min()) / 200.0) * 200))
    e_hi = int(math.ceil(float(dem_in.max()) / 200.0) * 200) + 200
    if e_hi - e_lo <= 12000:
        for lo in range(e_lo, e_hi, 200):
            sel = inside & (reg["dem"] >= lo) & (reg["dem"] < lo + 200)
            if int(sel.sum()) >= 30:
                elev_bins.append({
                    "mid_m": float(lo + 100),
                    "count": int(sel.sum()),
                    "bio1_med": round(float(np.median(reg["bio1"][sel])), 3),
                    "bio1_p25": round(float(np.percentile(reg["bio1"][sel], 25)), 3),
                    "bio1_p75": round(float(np.percentile(reg["bio1"][sel], 75)), 3),
                    "bio12_med": round(float(np.median(reg["bio12"][sel])), 2),
                    "bio12_p25": round(float(np.percentile(reg["bio12"][sel], 25)), 2),
                    "bio12_p75": round(float(np.percentile(reg["bio12"][sel], 75)), 2),
                })

    lapse_rate = None
    if len(elev_bins) >= 3:
        lx = np.array([b["mid_m"] for b in elev_bins], dtype=np.float64)
        ly = np.array([b["bio1_med"] for b in elev_bins], dtype=np.float64)
        if lx.max() - lx.min() >= 400.0:
            slope, _ = np.polyfit(lx, ly, 1)
            lapse_rate = round(float(slope * 1000.0), 2)

    def safe_corr(a, b):
        if a.std() < 1e-6 or b.std() < 1e-6:
            return None
        return round(float(np.corrcoef(a, b)[0, 1]), 3)

    rr_in, cc_in = np.where(inside)
    minx, maxx, miny, maxy = reg["extent"]
    extrema = []
    for kind, arr, use_max in (
        ("Hottest pixel", b1_in, True),
        ("Coldest pixel", b1_in, False),
        ("Wettest pixel", b12_in, True),
        ("Driest pixel", b12_in, False),
        ("Highest pixel", dem_in, True),
        ("Lowest pixel", dem_in, False),
    ):
        k = int(np.argmax(arr) if use_max else np.argmin(arr))
        r_k, c_k = int(rr_in[k]), int(cc_in[k])
        ex_x = minx + (c_k + 0.5) * reg["dx"]
        ex_y = maxy - (r_k + 0.5) * reg["dy"]
        ex_lon, ex_lat = reg["tr_inv"].transform(ex_x, ex_y)
        extrema.append({
            "kind": kind,
            "lat": round(float(ex_lat), 4),
            "lon": round(float(ex_lon), 4),
            "bio1_c": round(float(b1_in[k]), 2),
            "bio12_mm": round(float(b12_in[k]), 1),
            "elev_m": round(float(dem_in[k]), 1),
        })

    cities = sample_cities_for_regions([reg], max_cities=12)
    bnd_src = "GADM 4.1 ADM1 (Contiguous US, 48 states + DC)" if code == "US-CONUS" else "GADM 4.1 ADM1 (US State)"

    stats = {
        "iso3": code,
        "unit_type": "subnational",
        "parent_iso3": "USA",
        "name": name,
        "continent": "US Regions & States",
        "author": "Moulay Anwar Sounny-Slitine, PhD",
        "website": "sounny.com",
        "date": "January 2027",
        "data_tier": "full",
        "chelsa_unique_valid_cells": reg["valid_b1_cells"],
        "chelsa_unique_total_cells": reg["total_b1_cells"],
        "bio12_saturated_pixels": reg["bio12_sat_cells"],
        "coastal_fallback_km": None,
        "projection": {
            "label": bc.human_proj_label(reg["proj4"]),
            "proj4": reg["proj4"],
            "grid_shape": [reg["ny"], reg["nx"]],
            "pixel_dx_m": round(reg["dx"], 2),
            "pixel_dy_m": round(reg["dy"], 2),
            "pixel_km2": round(reg["pixel_km2"], 6),
        },
        "boundary": {
            "source": bnd_src,
            "heal_distance_m": round(reg["heal_dist"], 2),
            "raster_inside_area_km2": round(total_area_km2, 4),
            "inside_pixels": reg["inside_count"],
        },
        "raw_nan_counts": {
            "bio1": reg["raw_nan_b1"],
            "bio12": reg["raw_nan_b12"],
            "dem": reg["raw_nan_dem"],
        },
        "tertiles": {
            "bio1_c": {"t1": round(float(t1), 3), "t2": round(float(t2), 3)},
            "bio12_mm": {"p1": round(float(p1), 2), "p2": round(float(p2), 2)},
        },
        "national_summary": {
            "bio1_c": bc.summarize_array(b1_in),
            "bio12_mm": bc.summarize_array(b12_in),
            "elev_m": bc.summarize_array(dem_in),
            "empirical_lapse_rate_c_per_1000m": lapse_rate,
            "pearson_r_bio1_elev": safe_corr(dem_in, b1_in),
            "pearson_r_bio12_elev": safe_corr(dem_in, b12_in),
            "pearson_r_bio1_bio12": safe_corr(b1_in, b12_in),
        },
        "classes": class_rows,
        "elevation_bins_200m": elev_bins,
        "extrema": extrema,
        "cities": cities,
    }

    rep_dir = bc.REPORTS_DIR / slug
    full_dir = bc.OUT_FULL_DIR / slug
    web_dir = bc.OUT_WEB_DIR / slug
    rep_dir.mkdir(parents=True, exist_ok=True)
    full_dir.mkdir(parents=True, exist_ok=True)
    web_dir.mkdir(parents=True, exist_ok=True)

    rgba, shadow_rgba = bc.build_shaded_rgba(bivar, reg["dem_unclipped"], inside, reg["extent"], is_micro=False)

    # For Hawaii, slice rendered raster & geometry cleanly to the 8 main islands for crisp visual framing
    if is_hawaii_crop and display_extent_override is not None:
        dminx, dmaxx, dminy, dmaxy = display_extent_override
        c0 = max(0, int(math.floor((dminx - minx) / reg["dx"])))
        c1 = min(reg["nx"], int(math.ceil((dmaxx - minx) / reg["dx"])))
        r0 = max(0, int(math.floor((maxy - dmaxy) / reg["dy"])))
        r1 = min(reg["ny"], int(math.ceil((maxy - dminy) / reg["dy"])))
        disp_extent = (
            minx + c0 * reg["dx"],
            minx + c1 * reg["dx"],
            maxy - r1 * reg["dy"],
            maxy - r0 * reg["dy"],
        )
        disp_rgba = rgba[r0:r1, c0:c1]
        disp_shadow = shadow_rgba[r0:r1, c0:c1]
        disp_geom_proj = reg["geom_proj"].intersection(box(*disp_extent))
        disp_g4326 = reg["g_4326"].intersection(box(*HI_MAIN_BBOX_4326))
    elif display_extent_override is not None:
        dminx, dmaxx, dminy, dmaxy = display_extent_override
        c0 = max(0, int(math.floor((dminx - minx) / reg["dx"])))
        c1 = min(reg["nx"], int(math.ceil((dmaxx - minx) / reg["dx"])))
        r0 = max(0, int(math.floor((maxy - dmaxy) / reg["dy"])))
        r1 = min(reg["ny"], int(math.ceil((maxy - dminy) / reg["dy"])))
        disp_extent = (
            minx + c0 * reg["dx"],
            minx + c1 * reg["dx"],
            maxy - r1 * reg["dy"],
            maxy - r0 * reg["dy"],
        )
        disp_rgba = rgba[r0:r1, c0:c1]
        disp_shadow = shadow_rgba[r0:r1, c0:c1]
        disp_geom_proj = reg["geom_proj"].intersection(box(*disp_extent))
        disp_g4326 = reg["g_4326"]
    else:
        disp_extent = reg["extent"]
        disp_rgba = rgba
        disp_shadow = shadow_rgba
        disp_geom_proj = reg["geom_proj"]
        disp_g4326 = reg["g_4326"]

    bc.render_poster("4x5", name, code, disp_rgba, disp_shadow, disp_extent, disp_geom_proj, disp_g4326, stats, full_dir / "map_4x5.png")
    bc.render_poster("a4", name, code, disp_rgba, disp_shadow, disp_extent, disp_geom_proj, disp_g4326, stats, full_dir / "map_a4.png", full_dir / "map_a4.pdf")
    bc.render_summary_chart(name, reg["bio1"], reg["bio12"], inside, bivar, stats, full_dir / "summary_chart.png")

    bc.save_web_jpg(full_dir / "map_4x5.png", web_dir / "map_4x5.jpg", max_width=1000, quality=85)
    bc.save_web_jpg(full_dir / "summary_chart.png", web_dir / "summary_chart.jpg", max_width=1200, quality=85)

    (rep_dir / "stats.json").write_text(bc._clean_text(json.dumps(stats, indent=2)), encoding="utf-8")
    with (rep_dir / "classes.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(class_rows[0].keys()))
        w.writeheader()
        w.writerows(class_rows)
    bc.write_country_report(code, name, stats, rep_dir / "REPORT.md")
    print(f"[DONE] {code} ({name}): area={total_area_km2:,.0f} km2 | T={b1_in.min():.1f}..{b1_in.max():.1f} C | P={b12_in.min():.1f}..{b12_in.max():.0f} mm | cities={len(cities)}")
    return stats


def render_usa_inset_poster(
    edition: str,
    conus: dict,
    ak: dict,
    hi: dict,
    rgba_c, sh_c,
    rgba_ak, sh_ak,
    rgba_hi, sh_hi,
    hi_disp_extent,
    hi_disp_geom,
    usa_geom_4326,
    stats: dict,
    out_png: Path,
    out_pdf: Path | None = None,
):
    if edition == "4x5":
        page_w, page_h = 8.0, 10.0
        margin_in = 0.45
        eyebrow_y, title_y, sub_y, rule_y = 9.48, 8.85, 8.60, 8.38
        title_fs = 30.0
        # Main CONUS frame (large & prominent)
        conus_zone = (0.45, 4.72, 7.10, 3.50)
        # Inset strip directly below CONUS
        ak_box = (0.45, 3.06, 2.55, 1.50)
        hi_box = (3.16, 3.06, 1.72, 1.50)
        main_scale_x, main_scale_y = 5.36, 3.74
        # Bottom strip: Robinson locator + 3x3 bivariate legend
        loc_rect = [0.055, 0.105, 0.285, 0.118]
        leg_rect = [0.605, 0.095, 0.340, 0.218]
        foot_rule_y = 0.84
        foot_y = (0.64, 0.44, 0.26)
        foot_fs = (7.4, 6.5, 6.2)
    else:
        page_w, page_h = 8.268, 11.694
        margin_in = 0.48
        eyebrow_y, title_y, sub_y, rule_y = 11.08, 10.38, 10.10, 9.85
        title_fs = 33.0
        conus_zone = (0.48, 5.56, 7.31, 4.02)
        ak_box = (0.48, 3.66, 2.66, 1.70)
        hi_box = (3.32, 3.66, 1.80, 1.70)
        main_scale_x, main_scale_y = 5.58, 4.46
        loc_rect = [0.058, 0.100, 0.295, 0.115]
        leg_rect = [0.595, 0.092, 0.348, 0.216]
        foot_rule_y = 0.92
        foot_y = (0.70, 0.49, 0.29)
        foot_fs = (7.8, 6.9, 6.5)

    fig = plt.figure(figsize=(page_w, page_h), dpi=300)
    fig.patch.set_facecolor(bc.PAPER)

    pg = fig.add_axes([0, 0, 1, 1], zorder=1)
    pg.set_xlim(0, page_w)
    pg.set_ylim(0, page_h)
    pg.axis("off")

    pg.text(margin_in, eyebrow_y, "THERMO-PLUVIOMETRIC CHARACTERIZATION (BIO1 & BIO12)", fontproperties=bc.FP["sans_semi"], fontsize=8.8, color=bc.MUTED)
    pg.text(margin_in - 0.02, title_y, "UNITED STATES", fontproperties=bc.FP["serif_bold"], fontsize=title_fs, color=bc.INK)
    pg.text(margin_in, sub_y, "1981-2010 Climatology  |  Contiguous US with Alaska & Hawaii Insets", fontproperties=bc.FP["serif_italic"], fontsize=10.1, color=bc.MUTED, va="top")
    pg.plot([margin_in, page_w - margin_in], [rule_y, rule_y], color=bc.HAIRLINE, lw=0.75)

    def _draw_panel(zone, rgba, shadow, extent, geom_proj, lw=0.40, pad_frac=0.03):
        zx, zy, zw, zh = zone
        minx, maxx, miny, maxy = extent
        px = pad_frac * (maxx - minx)
        py = pad_frac * (maxy - miny)
        pminx, pmaxx = minx - px, maxx + px
        pminy, pmaxy = miny - py, maxy + py
        asp = (pmaxx - pminx) / max(pmaxy - pminy, 1e-9)
        if zw / zh > asp:
            mh, mw = zh, zh * asp
        else:
            mw, mh = zw, zw / asp
        mx = zx + (zw - mw) / 2.0
        my = zy + (zh - mh) / 2.0
        ax = fig.add_axes([mx / page_w, my / page_h, mw / page_w, mh / page_h], zorder=2)
        ax.set_facecolor("none")
        ax.imshow(shadow, extent=extent, origin="upper", interpolation="bilinear", zorder=1)
        ax.imshow(rgba, extent=extent, origin="upper", interpolation="bilinear", zorder=2)
        for g in bc.polygon_parts(geom_proj):
            xs, ys = g.exterior.xy
            ax.plot(xs, ys, color="#3A3D42", lw=lw, alpha=0.55, zorder=3)
        ax.set_xlim(pminx, pmaxx)
        ax.set_ylim(pminy, pmaxy)
        ax.set_aspect("equal")
        ax.axis("off")
        return mw / max(pmaxx - pminx, 1e-9), (pmaxx - pminx)

    # 1. Main CONUS panel
    conus_in_per_m, conus_span_m = _draw_panel(conus_zone, rgba_c, sh_c, conus["extent"], conus["geom_proj"], lw=0.38, pad_frac=0.015)

    # 2. Alaska inset box
    ax_x, ax_y, ax_w, ax_h = ak_box
    pg.add_patch(Rectangle((ax_x, ax_y), ax_w, ax_h, facecolor="#FAF9F7", edgecolor=bc.HAIRLINE, lw=0.75, zorder=1))
    pg.text(ax_x + 0.10, ax_y + ax_h - 0.11, "ALASKA", fontproperties=bc.FP["sans_bold"], fontsize=7.0, color=bc.INK, va="top", zorder=4)
    ak_inner = (ax_x + 0.08, ax_y + 0.24, ax_w - 0.16, ax_h - 0.42)
    ak_in_per_m, _ = _draw_panel(ak_inner, rgba_ak, sh_ak, ak["extent"], ak["geom_proj"], lw=0.28, pad_frac=0.02)
    # Compact Alaska scale bar (1,000 km)
    ak_bar_w = min(1.05, 1_000_000.0 * ak_in_per_m)
    ak_km = 1000 if 1_000_000.0 * ak_in_per_m <= 1.05 else 500
    ak_bar_w = (ak_km * 1000.0) * ak_in_per_m
    sb_x, sb_y = ax_x + 0.12, ax_y + 0.09
    pg.add_patch(Rectangle((sb_x, sb_y), ak_bar_w / 2, 0.038, facecolor=bc.INK, edgecolor=bc.INK, lw=0.45, zorder=5))
    pg.add_patch(Rectangle((sb_x + ak_bar_w / 2, sb_y), ak_bar_w / 2, 0.038, facecolor=bc.PAPER, edgecolor=bc.INK, lw=0.45, zorder=5))
    pg.text(sb_x, sb_y + 0.056, "0", ha="center", va="bottom", fontproperties=bc.FP["sans"], fontsize=5.6, color=bc.MUTED)
    pg.text(sb_x + ak_bar_w, sb_y + 0.056, f"{ak_km:,} km", ha="center", va="bottom", fontproperties=bc.FP["sans"], fontsize=5.6, color=bc.MUTED)

    # 3. Hawaii inset box (tightly framed on 8 main Hawaiian Islands)
    hx, hy, hw, hh = hi_box
    pg.add_patch(Rectangle((hx, hy), hw, hh, facecolor="#FAF9F7", edgecolor=bc.HAIRLINE, lw=0.75, zorder=1))
    pg.text(hx + 0.10, hy + hh - 0.11, "HAWAII", fontproperties=bc.FP["sans_bold"], fontsize=7.0, color=bc.INK, va="top", zorder=4)
    hi_inner = (hx + 0.08, hy + 0.24, hw - 0.16, hh - 0.42)
    hi_minx, hi_maxx, hi_miny, hi_maxy = hi_disp_extent
    c0 = max(0, int(math.floor((hi_minx - hi["extent"][0]) / hi["dx"])))
    c1 = min(hi["nx"], int(math.ceil((hi_maxx - hi["extent"][0]) / hi["dx"])))
    r0 = max(0, int(math.floor((hi["extent"][3] - hi_maxy) / hi["dy"])))
    r1 = min(hi["ny"], int(math.ceil((hi["extent"][3] - hi_miny) / hi["dy"])))
    hi_crop_ext = (
        hi["extent"][0] + c0 * hi["dx"],
        hi["extent"][0] + c1 * hi["dx"],
        hi["extent"][3] - r1 * hi["dy"],
        hi["extent"][3] - r0 * hi["dy"],
    )
    hi_in_per_m, _ = _draw_panel(hi_inner, rgba_hi[r0:r1, c0:c1], sh_hi[r0:r1, c0:c1], hi_crop_ext, hi_disp_geom, lw=0.32, pad_frac=0.04)
    hi_km = 200
    hi_bar_w = (hi_km * 1000.0) * hi_in_per_m
    hsb_x, hsb_y = hx + 0.12, hy + 0.09
    pg.add_patch(Rectangle((hsb_x, hsb_y), hi_bar_w / 2, 0.038, facecolor=bc.INK, edgecolor=bc.INK, lw=0.45, zorder=5))
    pg.add_patch(Rectangle((hsb_x + hi_bar_w / 2, hsb_y), hi_bar_w / 2, 0.038, facecolor=bc.PAPER, edgecolor=bc.INK, lw=0.45, zorder=5))
    pg.text(hsb_x, hsb_y + 0.056, "0", ha="center", va="bottom", fontproperties=bc.FP["sans"], fontsize=5.6, color=bc.MUTED)
    pg.text(hsb_x + hi_bar_w, hsb_y + 0.056, f"{hi_km} km", ha="center", va="bottom", fontproperties=bc.FP["sans"], fontsize=5.6, color=bc.MUTED)

    # 4. Main Contiguous US scale bar (right of Hawaii inset)
    bc.draw_scale_bar(pg, main_scale_x, main_scale_y, conus_in_per_m, conus_span_m)
    pg.text(main_scale_x, main_scale_y - 0.14, "Contiguous US scale (inset scales differ)", ha="left", va="top", fontproperties=bc.FP["sans"], fontsize=5.9, color=bc.FAINT)

    # 5. Bottom Robinson locator + shared national 3x3 bivariate legend
    bc.draw_robinson_locator(fig, loc_rect, usa_geom_4326)
    b1 = stats["national_summary"]["bio1_c"]
    b12 = stats["national_summary"]["bio12_mm"]
    t_vals = [b1["min"], stats["tertiles"]["bio1_c"]["t1"], stats["tertiles"]["bio1_c"]["t2"], b1["max"]]
    p_vals = [b12["min"], stats["tertiles"]["bio12_mm"]["p1"], stats["tertiles"]["bio12_mm"]["p2"], b12["max"]]
    bc.draw_bivariate_legend(fig, leg_rect, t_vals, p_vals, "National equal-area tertiles (33.3% / 66.7%)")

    # 6. Footer
    pg.plot([margin_in, page_w - margin_in], [foot_rule_y, foot_rule_y], color=bc.HAIRLINE, lw=0.75)
    pg.text(page_w / 2.0, foot_y[0], "Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  January 2027", ha="center", va="center", fontproperties=bc.FP["sans_semi"], fontsize=foot_fs[0], color=bc.INK)
    pg.text(page_w / 2.0, foot_y[1], "Climate: CHELSA v2.1 (BIO1 & BIO12, 1981-2010), Karger et al. (2017, 2021)  |  Relief: Copernicus DEM GLO-90 (ESA & Airbus)", ha="center", va="center", fontproperties=bc.FP["sans"], fontsize=foot_fs[1], color=bc.MUTED)
    pg.text(page_w / 2.0, foot_y[2], "Projection: Albers Equal-Area Conic (CONUS, Alaska & Hawaii insets)  |  Boundaries: GADM 4.1 ADM0/ADM1", ha="center", va="center", fontproperties=bc.FP["sans"], fontsize=foot_fs[2], color=bc.FAINT)

    fig.savefig(out_png, dpi=300, facecolor=bc.PAPER)
    if out_pdf is not None:
        fig.savefig(out_pdf, facecolor=bc.PAPER)
    plt.close(fig)


def rebuild_national_usa(conus: dict, ak: dict, hi: dict, usa_geom_4326):
    # Pool pixels from CONUS, Alaska, and Hawaii with exact equal-area weights (pixel_km2)
    b1_all = np.concatenate([
        conus["bio1"][conus["inside"]].astype(np.float64),
        ak["bio1"][ak["inside"]].astype(np.float64),
        hi["bio1"][hi["inside"]].astype(np.float64),
    ])
    b12_all = np.concatenate([
        conus["bio12"][conus["inside"]].astype(np.float64),
        ak["bio12"][ak["inside"]].astype(np.float64),
        hi["bio12"][hi["inside"]].astype(np.float64),
    ])
    dem_all = np.concatenate([
        conus["dem"][conus["inside"]].astype(np.float64),
        ak["dem"][ak["inside"]].astype(np.float64),
        hi["dem"][hi["inside"]].astype(np.float64),
    ])
    w_all = np.concatenate([
        np.full(conus["inside_count"], conus["pixel_km2"], dtype=np.float64),
        np.full(ak["inside_count"], ak["pixel_km2"], dtype=np.float64),
        np.full(hi["inside_count"], hi["pixel_km2"], dtype=np.float64),
    ])

    t1, t2 = weighted_percentiles(b1_all, w_all, [100.0 / 3.0, 200.0 / 3.0])
    p1, p2 = weighted_percentiles(b12_all, w_all, [100.0 / 3.0, 200.0 / 3.0])

    # Classify each panel with shared national tertiles
    for reg in (conus, ak, hi):
        reg["bivar_nat"] = classify_grid(reg, t1, t2, p1, p2)

    total_area_km2 = float(w_all.sum())
    total_pixels = int(conus["inside_count"] + ak["inside_count"] + hi["inside_count"])

    class_rows = []
    for ccode in (11, 21, 31, 12, 22, 32, 13, 23, 33):
        area_km2 = 0.0
        n_px = 0
        s_t, s_p, s_e = [], [], []
        s_w = []
        for reg in (conus, ak, hi):
            sel = reg["bivar_nat"] == ccode
            k = int(sel.sum())
            if k > 0:
                n_px += k
                area_km2 += k * reg["pixel_km2"]
                s_t.append(reg["bio1"][sel].astype(np.float64))
                s_p.append(reg["bio12"][sel].astype(np.float64))
                s_e.append(reg["dem"][sel].astype(np.float64))
                s_w.append(np.full(k, reg["pixel_km2"], dtype=np.float64))
        pct = 100.0 * area_km2 / max(total_area_km2, 1e-9)
        if n_px > 0:
            vt, vp, ve, vw = np.concatenate(s_t), np.concatenate(s_p), np.concatenate(s_e), np.concatenate(s_w)
            ws = float(vw.sum())
            class_rows.append({
                "code": ccode,
                "label": bc.CLASS_LABELS[ccode],
                "temp_tertile": ccode // 10,
                "precip_tertile": ccode % 10,
                "pixels": n_px,
                "area_km2": round(area_km2, 2),
                "pct": round(pct, 2),
                "bio1_mean_c": round(float(np.sum(vt * vw) / ws), 2),
                "bio1_min_c": round(float(vt.min()), 2),
                "bio1_max_c": round(float(vt.max()), 2),
                "bio12_mean_mm": round(float(np.sum(vp * vw) / ws), 1),
                "bio12_min_mm": round(float(vp.min()), 1),
                "bio12_max_mm": round(float(vp.max()), 1),
                "elev_mean_m": round(float(np.sum(ve * vw) / ws), 1),
                "elev_max_m": round(float(ve.max()), 1),
            })

    # 200 m elevation bins across all 3 panels
    elev_bins = []
    e_lo = max(-200, int(math.floor(float(dem_all.min()) / 200.0) * 200))
    e_hi = int(math.ceil(float(dem_all.max()) / 200.0) * 200) + 200
    for lo in range(e_lo, e_hi, 200):
        sel = (dem_all >= lo) & (dem_all < lo + 200)
        if int(sel.sum()) >= 30:
            bv = b1_all[sel]
            pv = b12_all[sel]
            elev_bins.append({
                "mid_m": float(lo + 100),
                "count": int(sel.sum()),
                "bio1_med": round(float(np.median(bv)), 3),
                "bio1_p25": round(float(np.percentile(bv, 25)), 3),
                "bio1_p75": round(float(np.percentile(bv, 75)), 3),
                "bio12_med": round(float(np.median(pv)), 2),
                "bio12_p25": round(float(np.percentile(pv, 25)), 2),
                "bio12_p75": round(float(np.percentile(pv, 75)), 2),
            })

    lapse_rate = None
    if len(elev_bins) >= 3:
        lx = np.array([b["mid_m"] for b in elev_bins], dtype=np.float64)
        ly = np.array([b["bio1_med"] for b in elev_bins], dtype=np.float64)
        slope, _ = np.polyfit(lx, ly, 1)
        lapse_rate = round(float(slope * 1000.0), 2)

    # Exact national extrema across CONUS, Alaska, and Hawaii
    extrema = []
    for kind, key, use_max in (
        ("Hottest pixel", "bio1", True),
        ("Coldest pixel", "bio1", False),
        ("Wettest pixel", "bio12", True),
        ("Driest pixel", "bio12", False),
        ("Highest pixel", "dem", True),
        ("Lowest pixel", "dem", False),
    ):
        best = None
        for reg in (conus, ak, hi):
            rr_in, cc_in = np.where(reg["inside"])
            arr = reg[key][reg["inside"]]
            k = int(np.argmax(arr) if use_max else np.argmin(arr))
            val = float(arr[k])
            if best is None or (use_max and val > best[0]) or (not use_max and val < best[0]):
                r_k, c_k = int(rr_in[k]), int(cc_in[k])
                ex_x = reg["extent"][0] + (c_k + 0.5) * reg["dx"]
                ex_y = reg["extent"][3] - (r_k + 0.5) * reg["dy"]
                ex_lon, ex_lat = reg["tr_inv"].transform(ex_x, ex_y)
                best = (val, {
                    "kind": kind,
                    "lat": round(float(ex_lat), 4),
                    "lon": round(float(ex_lon), 4),
                    "bio1_c": round(float(reg["bio1"][r_k, c_k]), 2),
                    "bio12_mm": round(float(reg["bio12"][r_k, c_k]), 1),
                    "elev_m": round(float(reg["dem"][r_k, c_k]), 1),
                })
        extrema.append(best[1])

    # Temporarily point bivar to bivar_nat for city lookup
    for reg in (conus, ak, hi):
        reg["_orig_bivar"] = reg.get("bivar")
        reg["bivar"] = reg["bivar_nat"]
    cities = sample_cities_for_regions([conus, ak, hi], max_cities=12)
    for reg in (conus, ak, hi):
        if reg["_orig_bivar"] is not None:
            reg["bivar"] = reg["_orig_bivar"]

    stats = {
        "iso3": "USA",
        "unit_type": "country",
        "name": "United States",
        "continent": "North America",
        "author": "Moulay Anwar Sounny-Slitine, PhD",
        "website": "sounny.com",
        "date": "January 2027",
        "data_tier": "full",
        "chelsa_unique_valid_cells": int(conus["valid_b1_cells"] + ak["valid_b1_cells"] + hi["valid_b1_cells"]),
        "chelsa_unique_total_cells": int(conus["total_b1_cells"] + ak["total_b1_cells"] + hi["total_b1_cells"]),
        "bio12_saturated_pixels": int(conus["bio12_sat_cells"] + ak["bio12_sat_cells"] + hi["bio12_sat_cells"]),
        "coastal_fallback_km": None,
        "projection": {
            "label": "Albers Equal-Area Conic (CONUS, Alaska & Hawaii insets)",
            "proj4": CONUS_PROJ,
            "grid_shape": [conus["ny"], conus["nx"]],
            "pixel_dx_m": round(conus["dx"], 2),
            "pixel_dy_m": round(conus["dy"], 2),
            "pixel_km2": round(conus["pixel_km2"], 6),
        },
        "boundary": {
            "source": "GADM 4.1 ADM0/ADM1 (CONUS + Alaska + Hawaii insets)",
            "heal_distance_m": round(conus["heal_dist"], 2),
            "raster_inside_area_km2": round(total_area_km2, 4),
            "inside_pixels": total_pixels,
        },
        "raw_nan_counts": {
            "bio1": conus["raw_nan_b1"] + ak["raw_nan_b1"] + hi["raw_nan_b1"],
            "bio12": conus["raw_nan_b12"] + ak["raw_nan_b12"] + hi["raw_nan_b12"],
            "dem": conus["raw_nan_dem"] + ak["raw_nan_dem"] + hi["raw_nan_dem"],
        },
        "tertiles": {
            "bio1_c": {"t1": round(t1, 3), "t2": round(t2, 3)},
            "bio12_mm": {"p1": round(p1, 2), "p2": round(p2, 2)},
        },
        "national_summary": {
            "bio1_c": weighted_summary(b1_all, w_all),
            "bio12_mm": weighted_summary(b12_all, w_all),
            "elev_m": weighted_summary(dem_all, w_all),
            "empirical_lapse_rate_c_per_1000m": lapse_rate,
            "pearson_r_bio1_elev": round(float(np.corrcoef(dem_all, b1_all)[0, 1]), 3),
            "pearson_r_bio12_elev": round(float(np.corrcoef(dem_all, b12_all)[0, 1]), 3),
            "pearson_r_bio1_bio12": round(float(np.corrcoef(b1_all, b12_all)[0, 1]), 3),
        },
        "classes": class_rows,
        "elevation_bins_200m": elev_bins,
        "extrema": extrema,
        "cities": cities,
    }

    rgba_c, sh_c = bc.build_shaded_rgba(conus["bivar_nat"], conus["dem_unclipped"], conus["inside"], conus["extent"])
    rgba_ak, sh_ak = bc.build_shaded_rgba(ak["bivar_nat"], ak["dem_unclipped"], ak["inside"], ak["extent"])
    rgba_hi, sh_hi = bc.build_shaded_rgba(hi["bivar_nat"], hi["dem_unclipped"], hi["inside"], hi["extent"])

    hi_disp_ext = compute_display_bbox_proj(hi["geom_proj"], HI_MAIN_BBOX_4326, hi["tr_fwd"])
    hi_disp_geom = hi["geom_proj"].intersection(box(*hi_disp_ext))

    rep_dir = bc.REPORTS_DIR / "usa"
    full_dir = bc.OUT_FULL_DIR / "usa"
    web_dir = bc.OUT_WEB_DIR / "usa"
    rep_dir.mkdir(parents=True, exist_ok=True)
    full_dir.mkdir(parents=True, exist_ok=True)
    web_dir.mkdir(parents=True, exist_ok=True)

    render_usa_inset_poster("4x5", conus, ak, hi, rgba_c, sh_c, rgba_ak, sh_ak, rgba_hi, sh_hi, hi_disp_ext, hi_disp_geom, usa_geom_4326, stats, full_dir / "map_4x5.png")
    render_usa_inset_poster("a4", conus, ak, hi, rgba_c, sh_c, rgba_ak, sh_ak, rgba_hi, sh_hi, hi_disp_ext, hi_disp_geom, usa_geom_4326, stats, full_dir / "map_a4.png", full_dir / "map_a4.pdf")

    # Area-weighted summary chart Panel A sampling so Hawaii is NOT oversampled 20x vs CONUS/AK
    rng = np.random.default_rng(42)
    n_sample = min(45000, len(b1_all))
    probs = w_all / w_all.sum()
    s_idx = rng.choice(len(b1_all), size=n_sample, replace=False, p=probs)
    bivar_pool = np.concatenate([conus["bivar_nat"][conus["inside"]], ak["bivar_nat"][ak["inside"]], hi["bivar_nat"][hi["inside"]]])
    flat_inside = np.ones((1, n_sample), dtype=bool)
    bc.render_summary_chart("United States", b1_all[s_idx][None, :], b12_all[s_idx][None, :], flat_inside, bivar_pool[s_idx][None, :], stats, full_dir / "summary_chart.png")

    bc.save_web_jpg(full_dir / "map_4x5.png", web_dir / "map_4x5.jpg", max_width=1000, quality=85)
    bc.save_web_jpg(full_dir / "summary_chart.png", web_dir / "summary_chart.jpg", max_width=1200, quality=85)

    (rep_dir / "stats.json").write_text(bc._clean_text(json.dumps(stats, indent=2)), encoding="utf-8")
    with (rep_dir / "classes.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(class_rows[0].keys()))
        w.writeheader()
        w.writerows(class_rows)
    bc.write_country_report("USA", "United States", stats, rep_dir / "REPORT.md")
    print(f"[DONE] USA (Full Inset Composition): area={total_area_km2:,.0f} km2 | T={stats['national_summary']['bio1_c']['min']:.1f}..{stats['national_summary']['bio1_c']['max']:.1f} C | P={stats['national_summary']['bio12_mm']['min']:.1f}..{stats['national_summary']['bio12_mm']['max']:.0f} mm")


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix-hawaii", action="store_true", help="Only re-render US-HI and USA inset composition")
    args = ap.parse_args()

    bc.load_meta_caches()
    by_iso, conus_geom, gl_union = load_usa1_geometries()
    usa_geom_4326, _ = bc.load_geojson_geom(bc.BOUNDARIES_DIR / "gadm41_USA_0.json")
    if gl_union is not None:
        usa_geom_4326 = bc.drop_degenerate_parts(usa_geom_4326.buffer(0).difference(gl_union))

    # 1. Build CONUS (Lower 48)
    dem_conus, ext_conus, proj_conus = build_conus_dem_grid(conus_geom)
    conus_reg = prepare_region_data("US-CONUS", "United States (Lower 48)", conus_geom, dem_conus, ext_conus, proj_conus, wide_or_polar=False)
    if not args.fix_hawaii:
        save_subnational_plate(conus_reg)

    # 2. Build requested US states
    state_regs = {}
    for code, abbr, label in TARGET_STATES:
        if args.fix_hawaii and code not in ("US-AK", "US-HI"):
            continue
        _, g_state = by_iso[code]
        cache_path = USA_STATES_OUT / abbr / "display_cache.npz"
        with np.load(cache_path) as z:
            dem_raw = z["dem"].astype(np.float32)
            extent = tuple(float(x) for x in z["extent"])
            proj4 = str(z["crs"][0])
        is_ak = code == "US-AK"
        is_hi = code == "US-HI"
        reg = prepare_region_data(code, label, g_state, dem_raw, extent, proj4, wide_or_polar=is_ak)
        if not (args.fix_hawaii and code == "US-AK"):
            disp_override = compute_display_bbox_proj(reg["geom_proj"], HI_MAIN_BBOX_4326, reg["tr_fwd"]) if is_hi else None
            save_subnational_plate(reg, display_extent_override=disp_override, is_hawaii_crop=is_hi)
        state_regs[code] = reg

    # 3. Rebuild National USA with proper CONUS + Alaska + Hawaii inset composition
    rebuild_national_usa(conus_reg, state_regs["US-AK"], state_regs["US-HI"], usa_geom_4326)
    print("[ALL DONE] Built USA inset composition + 9 standalone US regional/state plates.")


if __name__ == "__main__":
    main()
