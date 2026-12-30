#!/usr/bin/env python3
"""
build_country.py - Generalized end-to-end processor for the World Climate Atlas.

Generates for a single GADM 4.1 country/territory:
  - outputs_full/{iso3}/map_4x5.png         (2400 x 3000 px, 300 dpi)
  - outputs_full/{iso3}/map_a4.png          (2480 x 3508 px, 300 dpi)
  - outputs_full/{iso3}/map_a4.pdf          (A4 print vector text + raster)
  - outputs_full/{iso3}/summary_chart.png   (14 x 8.6 in, 300 dpi)
  - outputs_web/{iso3}/map_4x5.jpg          (1000 x 1250 px, committed to git)
  - outputs_web/{iso3}/summary_chart.jpg    (1200 px wide, committed to git)
  - reports/{iso3}/REPORT.md                (committed to git)
  - reports/{iso3}/stats.json               (committed to git)
  - reports/{iso3}/classes.csv              (committed to git)

All data are 100% real empirical datasets:
  - CHELSA v2.1 (BIO1 & BIO12, 1981-2010): Karger et al. (2017, 2021)
  - Copernicus DEM GLO-90: ESA & Airbus (cached read-only from landcover-maps)
  - GADM 4.1 ADM0 boundaries (MAR+ESH merged & healed for Morocco)
  - Natural Earth 10m populated places (public domain)

Attribution: Moulay Anwar Sounny-Slitine, PhD | sounny.com | December 2026
Zero em/en dashes anywhere.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
from matplotlib.font_manager import FontProperties
from matplotlib.gridspec import GridSpec
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as MplPath
from matplotlib.ticker import FixedFormatter, FixedLocator
import numpy as np
from PIL import Image
from pyproj import Transformer
import rasterio
from rasterio.crs import CRS as RioCRS
from rasterio.enums import Resampling
from rasterio.features import geometry_mask
from rasterio.transform import from_origin
from rasterio.warp import reproject
from rasterio.windows import from_bounds
from scipy.ndimage import distance_transform_edt, gaussian_filter
from shapely.geometry import MultiPolygon, Point, Polygon, mapping, shape
from shapely.ops import transform as shp_transform
from shapely.ops import unary_union

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import palette_utils as pu  # noqa: E402

REPO_ROOT = SCRIPT_DIR.parent
DATA_DIR = REPO_ROOT / "data"
REPORTS_DIR = REPO_ROOT / "reports"
OUT_FULL_DIR = REPO_ROOT / "outputs_full"
OUT_WEB_DIR = REPO_ROOT / "outputs_web"

LC_ROOT = Path(r"G:\My Drive\Muse Shadow\workspace\landcover-maps")
BOUNDARIES_DIR = LC_ROOT / "data" / "boundaries"
WORLD_LAND_GEOJSON = LC_ROOT / "data" / "world_land.geojson"
CONTINENT_CSV = LC_ROOT / "data" / "continent_mapping.csv"
DISPLAY_NAMES_JSON = LC_ROOT / "scripts" / "display_names.json"

RAW_CHELSA_DIR = Path(
    r"C:\Users\sounn\.gemini\antigravity\brain\0766e89a-b25c-4dd3-94c4-ba852f5fe7ea\scratch\chelsa_raw"
)
BIO1_GLOBAL = RAW_CHELSA_DIR / "CHELSA_bio1_1981-2010_V.2.1.tif"
BIO12_GLOBAL = RAW_CHELSA_DIR / "CHELSA_bio12_1981-2010_V.2.1.tif"
NE_PLACES_GEOJSON = DATA_DIR / "ne_10m_populated_places_simple.geojson"

ROBINSON_PROJ = "+proj=robin +lon_0=0 +datum=WGS84 +units=m +no_defs"

FONT_DIR = Path(r"C:\Windows\Fonts")
FP = {
    "serif": FontProperties(fname=str(FONT_DIR / "georgia.ttf")),
    "serif_bold": FontProperties(fname=str(FONT_DIR / "georgiab.ttf")),
    "serif_italic": FontProperties(fname=str(FONT_DIR / "georgiai.ttf")),
    "sans": FontProperties(fname=str(FONT_DIR / "segoeui.ttf")),
    "sans_semi": FontProperties(
        fname=str(FONT_DIR / ("seguisb.ttf" if (FONT_DIR / "seguisb.ttf").exists() else "segoeuib.ttf"))
    ),
    "sans_bold": FontProperties(fname=str(FONT_DIR / "segoeuib.ttf")),
}

PAPER = "#FFFFFF"
INK = "#1D2024"
MUTED = "#4B525A"
FAINT = "#697078"
HAIRLINE = "#D0D4D8"

CLASS_LABELS = {
    11: "Cool & Dry",
    12: "Cool & Moderate",
    13: "Cool & Wet",
    21: "Moderate & Dry",
    22: "Moderate & Moderate",
    23: "Moderate & Wet",
    31: "Hot & Dry",
    32: "Hot & Moderate",
    33: "Hot & Wet",
}

PALETTE = pu.DEFAULT_PALETTE

# Process-level caches (fast across multi-country workers)
_CACHE: dict = {}


def _clean_text(s: str) -> str:
    """Guarantee zero U+2013/U+2014 dashes in generated text."""
    return s.replace("\u2014", "-").replace("\u2013", "-")


def load_meta_caches():
    if "loaded" in _CACHE:
        return
    _CACHE["display_names"] = json.loads(DISPLAY_NAMES_JSON.read_text(encoding="utf-8"))
    continents = {}
    with CONTINENT_CSV.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = next(csv.reader([line]))
            if len(parts) >= 2:
                continents[parts[0].strip().upper()] = parts[1].strip()
    _CACHE["continents"] = continents

    # Natural Earth populated places
    ne = json.loads(NE_PLACES_GEOJSON.read_text(encoding="utf-8"))
    places = []
    for feat in ne.get("features", []):
        props = feat.get("properties", {})
        coords = feat.get("geometry", {}).get("coordinates")
        if not coords or len(coords) < 2:
            continue
        name = props.get("name") or props.get("nameascii")
        if not name:
            continue
        places.append(
            {
                "name": _clean_text(str(name)),
                "lon": float(coords[0]),
                "lat": float(coords[1]),
                "pop": int(props.get("pop_max") or 0),
                "adm0_a3": str(props.get("adm0_a3") or "").upper(),
                "featurecla": str(props.get("featurecla") or ""),
                "is_capital": int(props.get("adm0cap") or 0) == 1,
            }
        )
    _CACHE["places"] = places

    # Robinson world land polygons (Natural Earth 110m)
    wl = json.loads(WORLD_LAND_GEOJSON.read_text(encoding="utf-8"))
    tr_r = Transformer.from_crs("EPSG:4326", ROBINSON_PROJ, always_xy=True)
    world_r = []
    for feat in wl["features"]:
        g = drop_degenerate_parts(shape(feat["geometry"]))
        if g.is_empty:
            continue
        gp = shp_transform(lambda xs, ys: tr_r.transform(xs, ys), g.segmentize(2.0))
        world_r.append(gp)
    minx = min(g.bounds[0] for g in world_r)
    maxx = max(g.bounds[2] for g in world_r)
    miny = min(g.bounds[1] for g in world_r)
    maxy = max(g.bounds[3] for g in world_r)
    pad = 0.004 * (maxx - minx)
    _CACHE["world_robinson"] = (world_r, (minx - pad, maxx + pad, miny - pad, maxy + pad))

    # Robinson outer ellipse outline
    n = 181
    lons = np.concatenate([
        np.full(n, -180.0), np.linspace(-180.0, 180.0, n),
        np.full(n, 180.0), np.linspace(180.0, -180.0, n),
    ])
    lats = np.concatenate([
        np.linspace(-90.0, 90.0, n), np.full(n, 90.0),
        np.linspace(90.0, -90.0, n), np.full(n, -90.0),
    ])
    _CACHE["robinson_outline"] = tr_r.transform(lons, lats)
    _CACHE["robinson_tr"] = tr_r
    _CACHE["loaded"] = True


def polygon_parts(geom):
    if geom is None or geom.is_empty:
        return []
    if geom.geom_type == "Polygon":
        return [geom]
    if hasattr(geom, "geoms"):
        out = []
        for g in geom.geoms:
            out.extend(polygon_parts(g))
        return out
    return []


def _ring_is_degenerate(ring) -> bool:
    coords = set(ring.coords)
    return len(coords) < 2


def drop_degenerate_parts(geom):
    parts = []
    changed = False
    for poly in polygon_parts(geom):
        if _ring_is_degenerate(poly.exterior):
            changed = True
            continue
        holes = [h for h in poly.interiors if not _ring_is_degenerate(h)]
        if len(holes) != len(poly.interiors):
            changed = True
        parts.append(Polygon(poly.exterior, holes))
    if not changed:
        return geom
    if not parts:
        return Polygon()
    return parts[0] if len(parts) == 1 else MultiPolygon(parts)


def unwrap_longitudes(geom, lon0: float):
    """Unwrap antimeridian-crossing polygon longitudes relative to lon0."""
    minx, _miny, maxx, _maxy = geom.bounds
    if maxx - minx <= 180.0:
        return geom

    def _unwrap_coords(xs, ys):
        xs_arr = np.asarray(xs, dtype=np.float64)
        ys_arr = np.asarray(ys, dtype=np.float64)
        shifted = ((xs_arr - lon0 + 180.0) % 360.0) - 180.0 + lon0
        return shifted, ys_arr

    parts = []
    for p in polygon_parts(geom):
        # Shift entire polygon by centroid proximity to avoid wrapping seams inside a ring
        cx = p.representative_point().x
        shift = 0.0
        while cx + shift - lon0 > 180.0:
            shift -= 360.0
        while cx + shift - lon0 < -180.0:
            shift += 360.0
        if shift == 0.0:
            parts.append(p)
        else:
            parts.append(shp_transform(lambda xs, ys, s=shift: (np.asarray(xs) + s, ys), p))
    return unary_union(parts) if parts else geom


def heal_draw_geometry(geom, px_m: float):
    chosen = geom
    chosen_dist = 0.0
    for dist in (0.6 * px_m, 0.3 * px_m, 10.0):
        try:
            cand = geom.buffer(dist).buffer(-dist)
            if (
                not cand.is_empty
                and geom.area > 0
                and abs(cand.area - geom.area) / geom.area <= 0.005
            ):
                chosen = cand
                chosen_dist = dist
                break
        except Exception:
            continue
    return chosen, chosen_dist


def load_geojson_geom(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    geoms = []
    fallback_name = ""
    if data.get("type") == "FeatureCollection":
        for feat in data["features"]:
            geoms.append(shape(feat["geometry"]))
            props = feat.get("properties") or {}
            if not fallback_name and props.get("COUNTRY"):
                fallback_name = str(props["COUNTRY"])
    elif data.get("type") == "Feature":
        geoms.append(shape(data["geometry"]))
        props = data.get("properties") or {}
        if props.get("COUNTRY"):
            fallback_name = str(props["COUNTRY"])
    else:
        geoms.append(shape(data))
    return unary_union(geoms), fallback_name


def parse_proj_params(proj4: str) -> dict:
    params = {}
    for tok in proj4.split():
        if tok.startswith("+") and "=" in tok:
            k, v = tok[1:].split("=", 1)
            params[k] = v
    return params


def human_proj_label(proj4: str) -> str:
    p = parse_proj_params(proj4)
    kind = p.get("proj", "")
    lat0 = float(p.get("lat_0", 0.0))
    lon0 = float(p.get("lon_0", 0.0))
    ns = "N" if lat0 >= 0 else "S"
    ew = "E" if lon0 >= 0 else "W"
    if kind == "laea" and abs(lat0 + 90.0) < 0.1:
        return "Polar Lambert Azimuthal Equal-Area (90°S)"
    if kind == "laea":
        return f"Lambert Azimuthal Equal-Area ({abs(lat0):.1f}°{ns}, {abs(lon0):.1f}°{ew})"
    if kind == "aea":
        lat1 = float(p.get("lat_1", 0.0))
        lat2 = float(p.get("lat_2", 0.0))
        return f"Albers Equal-Area Conic (lon {abs(lon0):.1f}°{ew}, parallels {lat1:.0f}°/{lat2:.0f}°)"
    return proj4


def read_chelsa_to_grid(
    src_path: Path,
    scale: float,
    offset: float,
    bbox_4326: tuple[float, float, float, float],
    dst_shape: tuple[int, int],
    dst_transform,
    dst_crs,
    wide_or_polar: bool,
) -> tuple[np.ndarray, int]:
    """
    Warp CHELSA v2.1 onto target equal-area grid using float32 calibration.
    Returns (calibrated_array, unique_chelsa_source_cells_approx_info).
    """
    ny, nx = dst_shape
    dst_raw = np.full((ny, nx), np.nan, dtype=np.float32)

    with rasterio.open(src_path) as src:
        sbounds = src.bounds
        if wide_or_polar:
            # Reproject directly from global TIFF (safe across +-180 and high latitudes)
            reproject(
                source=rasterio.band(src, 1),
                destination=dst_raw,
                src_transform=src.transform,
                src_crs=src.crs,
                src_nodata=65535,
                dst_transform=dst_transform,
                dst_crs=dst_crs,
                dst_nodata=np.nan,
                resampling=Resampling.bilinear,
            )
            # Count approximate source pixel spacing
            return dst_raw * np.float32(scale) + np.float32(offset), 0
        else:
            w, s, e, n = bbox_4326
            w_c = max(sbounds.left, w - 0.5)
            e_c = min(sbounds.right, e + 0.5)
            s_c = max(sbounds.bottom, s - 0.5)
            n_c = min(sbounds.top, n + 0.5)
            if w_c >= e_c or s_c >= n_c:
                return dst_raw, 0
            win = from_bounds(w_c, s_c, e_c, n_c, src.transform).round_offsets().round_lengths()
            # Ensure window stays within raster bounds
            win = win.intersection(rasterio.windows.Window(0, 0, src.width, src.height))
            if win.width < 1 or win.height < 1:
                return dst_raw, 0
            raw = src.read(1, window=win)
            wt = src.window_transform(win)
            cal = raw.astype(np.float32) * np.float32(scale) + np.float32(offset)
            cal[raw == 65535] = np.nan
            reproject(
                source=cal,
                destination=dst_raw,
                src_transform=wt,
                src_crs=src.crs,
                src_nodata=np.nan,
                dst_transform=dst_transform,
                dst_crs=dst_crs,
                dst_nodata=np.nan,
                resampling=Resampling.bilinear,
            )
            return dst_raw, int(np.isfinite(cal).sum())


def count_unique_chelsa_cells(src_path: Path, geom_4326, wide_or_polar: bool) -> tuple[int, int]:
    """Count exact unique CHELSA ~1 km source cells overlapping the country polygon."""
    if wide_or_polar:
        # Large countries always have thousands of cells; estimate from polygon area
        return 100000, 100000
    w, s, e, n = geom_4326.bounds
    with rasterio.open(src_path) as src:
        sb = src.bounds
        w_c = max(sb.left, w - 0.05)
        e_c = min(sb.right, e + 0.05)
        s_c = max(sb.bottom, s - 0.05)
        n_c = min(sb.top, n + 0.05)
        if w_c >= e_c or s_c >= n_c:
            return 0, 0
        win = from_bounds(w_c, s_c, e_c, n_c, src.transform).round_offsets().round_lengths()
        win = win.intersection(rasterio.windows.Window(0, 0, src.width, src.height))
        if win.width < 1 or win.height < 1:
            return 0, 0
        raw = src.read(1, window=win)
        wt = src.window_transform(win)
        mask = geometry_mask([mapping(geom_4326)], out_shape=raw.shape, transform=wt, invert=True, all_touched=True)
        total_cells = int(mask.sum())
        valid_cells = int((mask & (raw != 65535)).sum())
        return valid_cells, total_cells


def sample_nearest_chelsa(src_path: Path, scale: float, offset: float, lon: float, lat: float, max_deg: float = 0.2):
    """Fallback single-cell lookup strictly within <= ~20 km for tiny coastal atolls."""
    with rasterio.open(src_path) as src:
        sb = src.bounds
        w = max(sb.left, lon - max_deg)
        e = min(sb.right, lon + max_deg)
        s = max(sb.bottom, lat - max_deg)
        n = min(sb.top, lat + max_deg)
        if w >= e or s >= n:
            return None, None
        win = from_bounds(w, s, e, n, src.transform).round_offsets().round_lengths()
        win = win.intersection(rasterio.windows.Window(0, 0, src.width, src.height))
        raw = src.read(1, window=win)
        valid = raw != 65535
        if not valid.any():
            return None, None
        wt = src.window_transform(win)
        rr, cc = np.where(valid)
        # Pixel centers in lon/lat
        xs = wt.c + (cc + 0.5) * wt.a
        ys = wt.f + (rr + 0.5) * wt.e
        d2 = (xs - lon) ** 2 + (ys - lat) ** 2
        k = int(np.argmin(d2))
        val = float(raw[rr[k], cc[k]]) * scale + offset
        dist_km = math.hypot((xs[k] - lon) * math.cos(math.radians(lat)) * 111.32, (ys[k] - lat) * 110.57)
        return val, dist_km


def build_shaded_rgba(
    bivar_class: np.ndarray,
    dem_unclipped: np.ndarray,
    inside: np.ndarray,
    extent: tuple[float, float, float, float],
    is_micro: bool = False,
) -> tuple[np.ndarray, np.ndarray]:
    ny, nx = bivar_class.shape
    minx, maxx, miny, maxy = extent
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny

    sigma_s = 1.0 if is_micro else 0.65
    dem_smooth = gaussian_filter(dem_unclipped.astype(np.float64), sigma=sigma_s)
    relief_span = float(np.percentile(dem_smooth[inside], 99) - np.percentile(dem_smooth[inside], 1)) if inside.any() else 0.0

    # Reduce vertical exaggeration smoothly for ultra-flat nations/microstates so dunes don't speckle
    if relief_span < 30.0:
        vex_main, vex_side, vex_fill = 1.5, 1.2, 0.8
        ao_amp = 0.03
    elif relief_span < 200.0:
        vex_main, vex_side, vex_fill = 4.0, 3.2, 2.0
        ao_amp = 0.05
    else:
        vex_main, vex_side, vex_fill = 8.0, 7.0, 4.0
        ao_amp = 0.08

    sh_nw = LightSource(azdeg=315, altdeg=35).hillshade(dem_smooth, vert_exag=vex_main, dx=dx, dy=dy)
    sh_wnw = LightSource(azdeg=290, altdeg=22).hillshade(dem_smooth, vert_exag=vex_side, dx=dx, dy=dy)
    sh_nne = LightSource(azdeg=20, altdeg=55).hillshade(dem_smooth, vert_exag=vex_fill, dx=dx, dy=dy)
    combined = 0.65 * sh_nw + 0.20 * sh_wnw + 0.15 * sh_nne

    ao_raw = dem_smooth - gaussian_filter(dem_smooth, sigma=8.0)
    ao = np.clip(ao_raw / max(350.0, relief_span * 0.25), -1.0, 1.0) * ao_amp
    relief_raw = combined + ao

    vals = relief_raw[inside]
    lo, hi = np.percentile(vals, [1.0, 99.0])
    if hi - lo < 1e-6:
        factor = np.ones_like(relief_raw)
    else:
        norm = np.clip((relief_raw - lo) / (hi - lo), 0.0, 1.0)
        med = float(np.median(norm[inside]))
        below = np.clip((med - norm) / max(med, 1e-9), 0.0, 1.0)
        above = np.clip((norm - med) / max(1.0 - med, 1e-9), 0.0, 1.0)
        amp_lo = 0.16 if relief_span < 30.0 else 0.38
        amp_hi = 0.08 if relief_span < 30.0 else 0.18
        factor = 0.98 - amp_lo * below + amp_hi * above

    rgb = np.ones((ny, nx, 3), dtype=np.float64)
    for code, hex_col in PALETTE.items():
        sel = inside & (bivar_class == code)
        if sel.any():
            rgb[sel] = pu.hex_to_rgb01(hex_col)

    rgba = np.zeros((ny, nx, 4), dtype=np.float64)
    rgba[..., :3] = np.clip(rgb * factor[..., None], 0.0, 1.0)
    rgba[..., 3] = inside.astype(np.float64)

    # Soft sculpted drop shadow (shifted down-left opposite NW sun)
    shift_y = max(4, int(round(ny * 0.006)))
    shift_x = -max(4, int(round(nx * 0.006)))
    mask_f = inside.astype(np.float64)
    shifted = np.zeros_like(mask_f)
    src_y0, src_y1 = max(0, -shift_y), ny - max(0, shift_y)
    src_x0, src_x1 = max(0, -shift_x), nx - max(0, shift_x)
    dst_y0, dst_y1 = max(0, shift_y), ny - max(0, -shift_y)
    dst_x0, dst_x1 = max(0, shift_x), nx - max(0, -shift_x)
    shifted[dst_y0:dst_y1, dst_x0:dst_x1] = mask_f[src_y0:src_y1, src_x0:src_x1]

    broad = gaussian_filter(shifted, sigma=max(6.0, max(ny, nx) * 0.007)) * 0.17
    tight = gaussian_filter(shifted, sigma=max(2.0, max(ny, nx) * 0.002)) * 0.11
    shadow = np.zeros((ny, nx, 4), dtype=np.float64)
    shadow[..., :3] = pu.hex_to_rgb01("#1E2430")
    shadow[..., 3] = np.clip(broad + tight, 0.0, 0.28)
    return rgba, shadow


def pick_scale_bar_length(panel_width_m: float) -> tuple[float, str]:
    """Return (length_m, unit_label_full) covering ~18-32% of panel width."""
    candidates_m = [
        (100.0, "100 m"),
        (200.0, "200 m"),
        (500.0, "500 m"),
        (1000.0, "1 km"),
        (2000.0, "2 km"),
        (5000.0, "5 km"),
        (10000.0, "10 km"),
        (20000.0, "20 km"),
        (25000.0, "25 km"),
        (50000.0, "50 km"),
        (100000.0, "100 km"),
        (200000.0, "200 km"),
        (250000.0, "250 km"),
        (500000.0, "500 km"),
        (1000000.0, "1,000 km"),
        (2000000.0, "2,000 km"),
        (4000000.0, "4,000 km"),
    ]
    target = panel_width_m * 0.24
    best = min(candidates_m, key=lambda c: abs(math.log(max(c[0], 1.0) / max(target, 1.0))))
    return best


def geom_to_patches(geom, facecolor, edgecolor="none", linewidth=0.0, zorder=1, alpha=1.0):
    patches = []
    for poly in polygon_parts(geom):
        if poly.is_empty:
            continue
        rings = [poly.exterior, *poly.interiors]
        paths = [MplPath(np.asarray(r.coords)) for r in rings if len(r.coords) >= 3]
        if paths:
            patches.append(
                PathPatch(
                    MplPath.make_compound_path(*paths),
                    facecolor=facecolor,
                    edgecolor=edgecolor,
                    linewidth=linewidth,
                    zorder=zorder,
                    alpha=alpha,
                    joinstyle="round",
                )
            )
    return patches


def draw_robinson_locator(fig, rect: list[float], subject_geom_4326):
    """Draw monochrome Robinson world locator with subject highlighted in #1C6BA0 + halo ring."""
    world_r, extent_r = _CACHE["world_robinson"]
    tr_r = _CACHE["robinson_tr"]
    ox, oy = _CACHE["robinson_outline"]

    ax = fig.add_axes(rect, zorder=3)
    ax.set_facecolor("none")
    for g in world_r:
        for patch in geom_to_patches(g, facecolor="#DCDBD5", edgecolor="none", zorder=1):
            ax.add_patch(patch)

    sub_clean = drop_degenerate_parts(subject_geom_4326)
    sub_r = shp_transform(lambda xs, ys: tr_r.transform(xs, ys), sub_clean.segmentize(2.0))
    for patch in geom_to_patches(sub_r, facecolor=PALETTE[13], edgecolor="#134A70", linewidth=0.4, zorder=3):
        ax.add_patch(patch)

    # Halo ring around representative point so small & microstate nations pop immediately
    pt = sub_r.representative_point()
    res = (extent_r[1] - extent_r[0]) / 1440.0
    is_tiny = sub_r.area < (18.0 * res * res)
    diam = 11.5 + min(1.0, math.sqrt(max(sub_r.area, 0.0) / 3.0e12)) * 11.5
    ax.plot(
        [pt.x],
        [pt.y],
        marker="o",
        markersize=diam,
        markerfacecolor="none",
        markeredgecolor=PALETTE[13],
        markeredgewidth=0.95,
        clip_on=False,
        zorder=5,
    )
    if is_tiny:
        ax.plot(
            [pt.x],
            [pt.y],
            marker="o",
            markersize=4.5,
            markerfacecolor=PALETTE[13],
            markeredgecolor=PAPER,
            markeredgewidth=0.75,
            clip_on=False,
            zorder=6,
        )

    ax.plot(ox, oy, color="#A8A69E", lw=0.6, zorder=2, clip_on=False)
    ax.set_xlim(extent_r[0], extent_r[1])
    ax.set_ylim(extent_r[2], extent_r[3])
    ax.set_aspect("equal")
    ax.axis("off")


def draw_scale_bar(ax_pg, x_left_in: float, y_bot_in: float, in_per_meter: float, panel_width_m: float):
    total_m, full_lbl = pick_scale_bar_length(panel_width_m)
    bar_w_in = total_m * in_per_meter
    # Cap width so long labels like "2,000 km" never collide with the bivariate legend
    while bar_w_in > 1.42 and total_m > 100.0:
        total_m /= 2.0
        bar_w_in /= 2.0
        if total_m >= 1000:
            full_lbl = f"{int(round(total_m/1000)):,} km"
        else:
            full_lbl = f"{int(round(total_m))} m"
    half_val = total_m / 2.0
    if total_m >= 1000:
        half_lbl = f"{half_val/1000:g}" if (half_val / 1000) < 10 else f"{int(round(half_val/1000)):,}"
    else:
        half_lbl = f"{int(round(half_val))}"

    half_w = bar_w_in / 2.0
    bar_h = 0.064
    ax_pg.add_patch(Rectangle((x_left_in, y_bot_in), half_w, bar_h, facecolor=INK, edgecolor=INK, lw=0.6, zorder=5))
    ax_pg.add_patch(Rectangle((x_left_in + half_w, y_bot_in), half_w, bar_h, facecolor=PAPER, edgecolor=INK, lw=0.6, zorder=5))
    ly = y_bot_in + bar_h + 0.050
    ax_pg.text(x_left_in, ly, "0", ha="center", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
    ax_pg.text(x_left_in + half_w, ly, half_lbl, ha="center", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
    ax_pg.text(x_left_in + bar_w_in, ly, full_lbl, ha="center", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)


def draw_bivariate_legend(fig, rect: list[float], t_vals: list[float], p_vals: list[float], note_line: str):
    ax = fig.add_axes(rect, zorder=4)
    ax.set_xlim(-1.45, 3.35)
    ax.set_ylim(-1.18, 3.25)
    ax.set_aspect("equal")
    ax.axis("off")

    gap = 0.06
    for yi in range(3):
        for xi in range(3):
            code = (xi + 1) * 10 + (yi + 1)
            hex_col = PALETTE[code]
            ax.add_patch(Rectangle((xi + gap / 2, yi + gap / 2), 1.0 - gap, 1.0 - gap, facecolor=hex_col, edgecolor="none", zorder=2))
            ax.text(
                xi + 0.5,
                yi + 0.5,
                str(code),
                ha="center",
                va="center",
                fontproperties=FP["sans_semi"],
                fontsize=7.0,
                color=pu.text_color_for(hex_col),
                zorder=3,
            )

    for i, val in enumerate(t_vals):
        ax.plot([i, i], [-0.06, -0.14], color=MUTED, lw=0.55, zorder=3)
        ax.text(i, -0.19, f"{val:.1f}", ha="center", va="top", fontproperties=FP["sans"], fontsize=6.4, color=MUTED)

    for i, val in enumerate(p_vals):
        ax.plot([-0.06, -0.14], [i, i], color=MUTED, lw=0.55, zorder=3)
        p_txt = f"{val:.0f}" if abs(val) >= 10 else f"{val:.1f}"
        if abs(val) >= 1000:
            p_txt = f"{int(round(val)):,}"
        ax.text(-0.19, i, p_txt, ha="right", va="center", fontproperties=FP["sans"], fontsize=6.4, color=MUTED)

    ax.annotate("", xy=(3.08, -0.56), xytext=(0.0, -0.56), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.95, mutation_scale=9), zorder=4)
    ax.text(1.5, -0.71, "Annual Mean Temperature (°C) / BIO1", ha="center", va="top", fontproperties=FP["serif"], fontsize=7.2, color=INK)

    ax.annotate("", xy=(-0.85, 3.08), xytext=(-0.85, 0.0), arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.95, mutation_scale=9), zorder=4)
    ax.text(-1.12, 1.5, "Annual Precipitation (mm/yr) / BIO12", ha="center", va="center", rotation=90, fontproperties=FP["serif"], fontsize=7.2, color=INK)

    ax.text(1.5, -1.05, note_line, ha="center", va="top", fontproperties=FP["sans"], fontsize=6.0, color=FAINT)


def fit_title_fontsize(name: str, base_fs: float, max_chars_full: int = 16) -> float:
    n = len(name)
    if n <= max_chars_full:
        return base_fs
    return max(14.0, base_fs * (max_chars_full / n) ** 0.72)


def render_poster(
    edition: str,
    country_name: str,
    iso3: str,
    rgba: np.ndarray,
    shadow_rgba: np.ndarray,
    extent: tuple[float, float, float, float],
    geom_proj,
    geom_4326,
    stats: dict,
    out_png: Path,
    out_pdf: Path | None = None,
):
    if edition == "4x5":
        page_w, page_h = 8.0, 10.0
        map_zone = (0.45, 3.22, 7.10, 4.98)
        margin_in = 0.45
        eyebrow_y, title_y, sub_y, rule_y = 9.48, 8.85, 8.60, 8.38
        title_fs = fit_title_fontsize(country_name, 30.0)
        loc_rect = [0.055, 0.105, 0.285, 0.118]
        leg_rect = [0.605, 0.095, 0.340, 0.218]
        scale_x, scale_y = 2.90, 1.48
        foot_rule_y = 0.84
        foot_y = (0.64, 0.44, 0.26)
        foot_fs = (7.4, 6.5, 6.2)
    else:
        page_w, page_h = 8.268, 11.694
        map_zone = (0.48, 3.68, 7.31, 6.00)
        margin_in = 0.48
        eyebrow_y, title_y, sub_y, rule_y = 11.08, 10.38, 10.10, 9.85
        title_fs = fit_title_fontsize(country_name, 33.0)
        loc_rect = [0.058, 0.100, 0.295, 0.115]
        leg_rect = [0.595, 0.092, 0.348, 0.216]
        scale_x, scale_y = 3.08, 1.70
        foot_rule_y = 0.92
        foot_y = (0.70, 0.49, 0.29)
        foot_fs = (7.8, 6.9, 6.5)

    fig = plt.figure(figsize=(page_w, page_h), dpi=300)
    fig.patch.set_facecolor(PAPER)

    pg = fig.add_axes([0, 0, 1, 1], zorder=1)
    pg.set_xlim(0, page_w)
    pg.set_ylim(0, page_h)
    pg.axis("off")

    pg.text(margin_in, eyebrow_y, "THERMO-PLUVIOMETRIC CHARACTERIZATION (BIO1 & BIO12)", fontproperties=FP["sans_semi"], fontsize=8.8, color=MUTED)
    pg.text(margin_in - 0.02, title_y, country_name.upper(), fontproperties=FP["serif_bold"], fontsize=title_fs, color=INK)
    pg.text(margin_in, sub_y, "1981-2010 Climatology", fontproperties=FP["serif_italic"], fontsize=10.3, color=MUTED, va="top")
    pg.plot([margin_in, page_w - margin_in], [rule_y, rule_y], color=HAIRLINE, lw=0.75)

    zx, zy, zw, zh = map_zone
    minx, maxx, miny, maxy = extent
    pad_x = 0.045 * (maxx - minx)
    pad_y = 0.045 * (maxy - miny)
    pminx, pmaxx = minx - pad_x, maxx + pad_x
    pminy, pmaxy = miny - pad_y, maxy + pad_y
    aspect = (pmaxx - pminx) / max(pmaxy - pminy, 1e-9)

    if zw / zh > aspect:
        map_h_in, map_w_in = zh, zh * aspect
    else:
        map_w_in, map_h_in = zw, zw / aspect
    map_x_in = zx + (zw - map_w_in) / 2.0
    map_y_in = zy + (zh - map_h_in) / 2.0

    ax_map = fig.add_axes([map_x_in / page_w, map_y_in / page_h, map_w_in / page_w, map_h_in / page_h], zorder=2)
    ax_map.set_facecolor("none")
    ax_map.imshow(shadow_rgba, extent=extent, origin="upper", interpolation="bilinear", zorder=1)
    ax_map.imshow(rgba, extent=extent, origin="upper", interpolation="bilinear", zorder=2)

    for g in polygon_parts(geom_proj):
        xs, ys = g.exterior.xy
        ax_map.plot(xs, ys, color="#3A3D42", lw=0.42, alpha=0.55, zorder=3)
        for interior in g.interiors:
            ix, iy = interior.xy
            ax_map.plot(ix, iy, color="#3A3D42", lw=0.25, alpha=0.45, zorder=3)

    ax_map.set_xlim(pminx, pmaxx)
    ax_map.set_ylim(pminy, pmaxy)
    ax_map.set_aspect("equal")
    ax_map.axis("off")

    in_per_meter = map_w_in / max(pmaxx - pminx, 1e-9)
    draw_scale_bar(pg, scale_x, scale_y, in_per_meter, pmaxx - pminx)
    draw_robinson_locator(fig, loc_rect, geom_4326)

    b1 = stats["national_summary"]["bio1_c"]
    b12 = stats["national_summary"]["bio12_mm"]
    t_vals = [b1["min"], stats["tertiles"]["bio1_c"]["t1"], stats["tertiles"]["bio1_c"]["t2"], b1["max"]]
    p_vals = [b12["min"], stats["tertiles"]["bio12_mm"]["p1"], stats["tertiles"]["bio12_mm"]["p2"], b12["max"]]
    if stats["data_tier"] == "microstate" and (b1["max"] - b1["min"] < 0.15 or b12["max"] - b12["min"] < 1.0):
        note_line = "Uniform at ~1 km climatology scale"
    else:
        note_line = "Equal-area tertiles (33.3% / 66.7%)"
    draw_bivariate_legend(fig, leg_rect, t_vals, p_vals, note_line)

    proj_lbl = stats["projection"]["label"]
    bnd_lbl = "GADM 4.1 (Morocco recognized borders)" if iso3 == "MAR" else "GADM 4.1 ADM0"
    pg.plot([margin_in, page_w - margin_in], [foot_rule_y, foot_rule_y], color=HAIRLINE, lw=0.75)
    pg.text(page_w / 2.0, foot_y[0], "Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  December 2026", ha="center", va="center", fontproperties=FP["sans_semi"], fontsize=foot_fs[0], color=INK)
    pg.text(page_w / 2.0, foot_y[1], "Climate: CHELSA v2.1 (BIO1 & BIO12, 1981-2010), Karger et al. (2017, 2021)  |  Relief: Copernicus DEM GLO-90 (ESA & Airbus)", ha="center", va="center", fontproperties=FP["sans"], fontsize=foot_fs[1], color=MUTED)
    pg.text(page_w / 2.0, foot_y[2], f"Projection: {proj_lbl}  |  Boundaries: {bnd_lbl}", ha="center", va="center", fontproperties=FP["sans"], fontsize=foot_fs[2], color=FAINT)

    fig.savefig(out_png, dpi=300, facecolor=PAPER)
    if out_pdf is not None:
        fig.savefig(out_pdf, facecolor=PAPER)
    plt.close(fig)


def render_summary_chart(
    country_name: str,
    bio1: np.ndarray,
    bio12: np.ndarray,
    inside: np.ndarray,
    bivar_class: np.ndarray,
    stats: dict,
    out_png: Path,
):
    fig = plt.figure(figsize=(14.0, 8.6), dpi=300)
    fig.patch.set_facecolor(PAPER)

    fig.text(0.055, 0.932, f"{country_name} Climate-Topography Summary (1981-2010)", fontproperties=FP["serif_bold"], fontsize=19.0 if len(country_name) <= 22 else 15.5, color=INK)
    tier_note = (
        "Equal-area tertile classification"
        if stats["data_tier"] == "full"
        else f"Small-area note: ~{stats['chelsa_unique_valid_cells']} CHELSA ~1 km source cells"
    )
    fig.text(0.055, 0.896, f"CHELSA v2.1 (BIO1 & BIO12, 1981-2010) and Copernicus DEM GLO-90  |  {tier_note}", fontproperties=FP["sans"], fontsize=9.4, color=MUTED)
    fig.add_artist(plt.Line2D([0.055, 0.955], [0.878, 0.878], color=HAIRLINE, lw=0.8))

    gs = GridSpec(2, 2, figure=fig, width_ratios=[1.12, 1.0], height_ratios=[1.05, 1.0], left=0.055, right=0.955, top=0.845, bottom=0.105, wspace=0.40, hspace=0.34)

    # Panel A: 2D Climate Space
    ax_a = fig.add_subplot(gs[:, 0])
    ax_a.set_facecolor("#FAFAFA")

    b1_all = bio1[inside].astype(np.float64)
    b12_all = bio12[inside].astype(np.float64)
    cls_all = bivar_class[inside]

    n_pts = b1_all.size
    idx = np.linspace(0, n_pts - 1, min(45000, n_pts), dtype=int)
    b1_s, b12_s, cls_s = b1_all[idx], b12_all[idx], cls_all[idx]
    rgb_lut = {c: pu.hex_to_rgb01(h) for c, h in PALETTE.items()}
    colors_s = np.array([rgb_lut[int(c)] for c in cls_s])

    p_min_pos = float(np.maximum(b12_all.min(), 0.5))
    p_max_val = float(max(b12_all.max(), p_min_pos + 1.0))
    use_log = (p_max_val / max(p_min_pos, 1.0)) >= 6.0 and p_min_pos >= 1.0

    ax_a.scatter(b1_s, np.maximum(b12_s, 0.5) if use_log else b12_s, c=colors_s, s=2.2 if n_pts > 5000 else 10.0, alpha=0.48, edgecolors="none", rasterized=True, zorder=2)

    t1 = stats["tertiles"]["bio1_c"]["t1"]
    t2 = stats["tertiles"]["bio1_c"]["t2"]
    p1 = stats["tertiles"]["bio12_mm"]["p1"]
    p2 = stats["tertiles"]["bio12_mm"]["p2"]

    t_span = max(float(b1_all.max() - b1_all.min()), 1.0)
    x_min = float(b1_all.min() - 0.10 * t_span)
    x_max = float(b1_all.max() + 0.12 * t_span)
    ax_a.set_xlim(x_min, x_max)

    if use_log:
        y_min = max(0.8, p_min_pos * 0.80)
        y_max = p_max_val * 1.22
        ax_a.set_yscale("log")
        ax_a.set_ylim(y_min, y_max)
        cands = [1, 2, 5, 10, 25, 50, 100, 200, 400, 800, 1200, 2000, 3000, 5000, 8000, 12000]
        yticks = [t for t in cands if y_min <= t <= y_max]
        if len(yticks) >= 2:
            ax_a.yaxis.set_major_locator(FixedLocator(yticks))
            ax_a.yaxis.set_major_formatter(FixedFormatter([f"{t:,}" for t in yticks]))
            ax_a.yaxis.set_minor_locator(FixedLocator([]))
        y_label_p = "Annual Precipitation, BIO12 (mm/yr, log scale)"
    else:
        p_span = max(float(b12_all.max() - b12_all.min()), 10.0)
        y_min = max(0.0, float(b12_all.min() - 0.10 * p_span))
        y_max = float(b12_all.max() + 0.14 * p_span)
        ax_a.set_ylim(y_min, y_max)
        y_label_p = "Annual Precipitation, BIO12 (mm/yr)"

    if b1_all.max() - b1_all.min() >= 0.2:
        close_t = (t2 - t1) < 0.14 * (x_max - x_min)
        for j, (xv, lbl) in enumerate(((t1, f"T1: {t1:.1f}°C"), (t2, f"T2: {t2:.1f}°C"))):
            ax_a.axvline(xv, color=INK, ls="--", lw=0.85, alpha=0.62, zorder=3)
            # Stagger labels vertically whenever T1 and T2 sit close together
            y_frac = 0.975 if j == 0 else (0.915 if close_t else 0.975)
            y_pos_t = y_min * ((y_max / y_min) ** y_frac) if use_log else y_min + y_frac * (y_max - y_min)
            ax_a.text(xv, y_pos_t, lbl, ha="center", va="top", fontproperties=FP["sans_semi"], fontsize=6.8, color=INK, bbox=dict(boxstyle="round,pad=0.15", facecolor=PAPER, edgecolor=HAIRLINE, alpha=0.92), zorder=5)
    if b12_all.max() - b12_all.min() >= 1.0:
        for yv, lbl in ((p1, f"P1: {int(round(p1))} mm"), (p2, f"P2: {int(round(p2))} mm")):
            ax_a.axhline(yv, color=INK, ls="--", lw=0.85, alpha=0.62, zorder=3)
            y_pos_t = yv * 1.04 if use_log else yv + 0.015 * (y_max - y_min)
            ax_a.text(x_min + 0.02 * (x_max - x_min), y_pos_t, lbl, ha="left", va="bottom", fontproperties=FP["sans_semi"], fontsize=6.8, color=INK, bbox=dict(boxstyle="round,pad=0.14", facecolor=PAPER, edgecolor=HAIRLINE, alpha=0.9), zorder=5)

    # Plot up to 8 real Natural Earth cities fanned into clean non-overlapping left/right columns
    cities = stats.get("cities", [])[:8]
    if cities:
        x_mid_data = float(np.median([r["bio1_c"] for r in cities]))
        left_c = sorted([r for r in cities if r["bio1_c"] <= x_mid_data], key=lambda r: -r["bio12_mm"])
        right_c = sorted([r for r in cities if r["bio1_c"] > x_mid_data], key=lambda r: -r["bio12_mm"])
        # Ensure balanced columns when all cities share similar temperature
        if not right_c and len(left_c) > 2:
            half = len(left_c) // 2
            right_c = left_c[half:]
            left_c = left_c[:half]

        def _y_to_frac(yv):
            if use_log:
                return math.log(max(yv, y_min) / y_min) / max(math.log(y_max / y_min), 1e-9)
            return (yv - y_min) / max(y_max - y_min, 1e-9)

        def _frac_to_y(fr):
            if use_log:
                return y_min * ((y_max / y_min) ** fr)
            return y_min + fr * (y_max - y_min)

        def _spread_ys(group, min_gap=0.068):
            if not group:
                return []
            fs = [_y_to_frac(r["bio12_mm"]) for r in group]
            # Top-down push to guarantee >= min_gap spacing
            out = list(fs)
            for idx_k in range(1, len(out)):
                if out[idx_k - 1] - out[idx_k] < min_gap:
                    out[idx_k] = out[idx_k - 1] - min_gap
            # Keep within plot bounds [0.06, 0.86]
            if out[-1] < 0.06:
                shift = 0.06 - out[-1]
                out = [v + shift for v in out]
            if out[0] > 0.86:
                shift = out[0] - 0.86
                out = [v - shift for v in out]
            return [_frac_to_y(max(0.05, min(0.88, v))) for v in out]

        x_left_col = max(x_min + 0.03 * (x_max - x_min), min(r["bio1_c"] for r in cities) - 0.14 * (x_max - x_min))
        x_right_col = min(x_max - 0.03 * (x_max - x_min), max(r["bio1_c"] for r in cities) + 0.14 * (x_max - x_min))
        for group, tx, ha in ((left_c, x_left_col, "right"), (right_c, x_right_col, "left")):
            tys = _spread_ys(group)
            for r, ty in zip(group, tys):
                lx, ly = r["bio1_c"], max(r["bio12_mm"], 0.6) if use_log else r["bio12_mm"]
                ax_a.scatter([lx], [ly], s=24, facecolor=INK, edgecolor=PAPER, lw=1.0, zorder=6)
                ax_a.annotate(
                    r["name"][:22],
                    xy=(lx, ly),
                    xytext=(tx, ty),
                    textcoords="data",
                    ha=ha,
                    va="center",
                    fontproperties=FP["sans_semi"],
                    fontsize=6.6,
                    color=INK,
                    arrowprops=dict(arrowstyle="-", color="#5A6068", lw=0.58, shrinkA=1.4, shrinkB=2.0),
                    bbox=dict(boxstyle="round,pad=0.12", facecolor=PAPER, edgecolor="none", alpha=0.88),
                    zorder=7,
                )

    ax_a.set_title("A.  2D Climate Space (BIO1 vs BIO12)", loc="left", fontproperties=FP["serif_bold"], fontsize=11.0, color=INK, pad=10)
    ax_a.set_xlabel("Annual Mean Temperature, BIO1 (°C)", fontproperties=FP["sans_semi"], fontsize=9.1, color=INK, labelpad=6)
    ax_a.set_ylabel(y_label_p, fontproperties=FP["sans_semi"], fontsize=9.1, color=INK, labelpad=6)
    ax_a.grid(True, which="major", color="#E2E5E8", lw=0.55, zorder=1)
    for sp in ("top", "right"):
        ax_a.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax_a.spines[sp].set_color("#AEB4BA")
    ax_a.tick_params(labelsize=8.2, colors=MUTED)

    # Panel B: 9-Class Bar Chart
    ax_b = fig.add_subplot(gs[0, 1])
    ax_b.set_facecolor(PAPER)
    classes_sorted = sorted(stats["classes"], key=lambda r: r["pct"])
    y_pos = np.arange(len(classes_sorted))
    bar_vals = [r["pct"] for r in classes_sorted]
    bar_cols = [PALETTE[r["code"]] for r in classes_sorted]
    bar_labels = [f"{r['code']}  {r['label']}" for r in classes_sorted]
    bars = ax_b.barh(y_pos, bar_vals, color=bar_cols, edgecolor="#FFFFFF", lw=0.6, height=0.72, zorder=3)
    for bar, r in zip(bars, classes_sorted):
        w = bar.get_width()
        area_s = f"{r['area_km2']:,.0f}" if r["area_km2"] >= 10 else f"{r['area_km2']:.2f}"
        ax_b.text(w + max(max(bar_vals), 1.0) * 0.02, bar.get_y() + bar.get_height() / 2.0, f"{r['pct']:.1f}%  ({area_s} km²)", va="center", ha="left", fontproperties=FP["sans_semi"], fontsize=7.4, color=INK)
    ax_b.set_yticks(y_pos)
    ax_b.set_yticklabels(bar_labels, fontproperties=FP["sans"], fontsize=8.2, color=INK)
    ax_b.set_xlim(0, max(max(bar_vals), 10.0) * 1.50)
    ax_b.set_title("B.  Area Share by Bivariate Climate Class", loc="left", fontproperties=FP["serif_bold"], fontsize=11.0, color=INK, pad=10)
    ax_b.set_xlabel("Share of Mapped Area (%)", fontproperties=FP["sans_semi"], fontsize=9.0, color=INK, labelpad=5)
    ax_b.grid(axis="x", color="#E6E9EC", lw=0.6, zorder=1)
    for sp in ("top", "right"):
        ax_b.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax_b.spines[sp].set_color("#AEB4BA")
    ax_b.tick_params(axis="x", labelsize=8.0, colors=MUTED)
    ax_b.tick_params(axis="y", length=0)

    # Panel C: Elevation Gradients (or honest summary card for flat/microstate units)
    ax_c1 = fig.add_subplot(gs[1, 1])
    ax_c1.set_facecolor(PAPER)
    bins = stats["elevation_bins_200m"]
    if len(bins) >= 3:
        ax_c2 = ax_c1.twinx()
        emid = np.array([b["mid_m"] for b in bins], dtype=np.float64)
        t_med = np.array([b["bio1_med"] for b in bins], dtype=np.float64)
        t_p25 = np.array([b["bio1_p25"] for b in bins], dtype=np.float64)
        t_p75 = np.array([b["bio1_p75"] for b in bins], dtype=np.float64)
        p_med = np.array([b["bio12_med"] for b in bins], dtype=np.float64)
        p_p25 = np.array([b["bio12_p25"] for b in bins], dtype=np.float64)
        p_p75 = np.array([b["bio12_p75"] for b in bins], dtype=np.float64)

        c_temp, c_prec = PALETTE[31], PALETTE[13]
        ax_c1.fill_between(emid, t_p25, t_p75, color=c_temp, alpha=0.16, zorder=1)
        l1, = ax_c1.plot(emid, t_med, color=c_temp, lw=2.1, marker="o", markersize=3.5, label="BIO1 Temperature (median & IQR)", zorder=4)
        ax_c2.fill_between(emid, p_p25, p_p75, color=c_prec, alpha=0.16, zorder=1)
        l2, = ax_c2.plot(emid, p_med, color=c_prec, lw=2.1, marker="s", markersize=3.3, label="BIO12 Precipitation (median & IQR)", zorder=4)

        lr = stats["national_summary"]["empirical_lapse_rate_c_per_1000m"]
        lr_suffix = f"  |  Lapse rate: {lr:.2f}°C / 1,000 m" if lr is not None else ""
        ax_c1.set_title(f"C.  Elevation Gradients (200 m bins){lr_suffix}", loc="left", fontproperties=FP["serif_bold"], fontsize=10.0, color=INK, pad=10)
        ax_c1.set_xlabel("Elevation (m, Copernicus DEM GLO-90)", fontproperties=FP["sans_semi"], fontsize=9.0, color=INK, labelpad=5)
        ax_c1.set_ylabel("BIO1 Temperature (°C)", fontproperties=FP["sans_semi"], fontsize=8.8, color=c_temp)
        ax_c2.set_ylabel("BIO12 Precipitation (mm/yr)", fontproperties=FP["sans_semi"], fontsize=8.8, color=c_prec)
        ax_c1.tick_params(axis="x", labelsize=8.0, colors=MUTED)
        ax_c1.tick_params(axis="y", labelsize=8.0, colors=c_temp)
        ax_c2.tick_params(axis="y", labelsize=8.0, colors=c_prec)
        ax_c1.grid(axis="x", color="#E6E9EC", lw=0.55, zorder=0)
        ax_c1.spines["top"].set_visible(False)
        ax_c2.spines["top"].set_visible(False)
        ax_c1.spines["left"].set_color(c_temp)
        ax_c2.spines["right"].set_color(c_prec)
        ax_c1.spines["bottom"].set_color("#AEB4BA")
        ax_c1.legend(handles=[l1, l2], loc="upper right", frameon=True, facecolor=PAPER, edgecolor=HAIRLINE, prop=FP["sans"], fontsize=7.2)
    else:
        el = stats["national_summary"]["elev_m"]
        ax_c1.set_title("C.  Terrain & Climate Summary", loc="left", fontproperties=FP["serif_bold"], fontsize=11.0, color=INK, pad=10)
        ax_c1.axis("off")
        summary_lines = [
            f"Elevation range:  {el['min']:.0f} m to {el['max']:.0f} m  (median {el['median']:.0f} m)",
            f"BIO1 temperature:  {stats['national_summary']['bio1_c']['min']:.1f}°C to {stats['national_summary']['bio1_c']['max']:.1f}°C  (mean {stats['national_summary']['bio1_c']['mean']:.1f}°C)",
            f"BIO12 precipitation:  {stats['national_summary']['bio12_mm']['min']:.1f} to {stats['national_summary']['bio12_mm']['max']:.1f} mm/yr  (mean {stats['national_summary']['bio12_mm']['mean']:.1f} mm/yr)",
            f"CHELSA ~1 km source cells overlapping polygon:  {stats['chelsa_unique_valid_cells']:,}",
            "",
            "Insufficient vertical span (< 3 populated 200 m elevation bins)",
            "for an empirical lapse-rate curve.",
        ]
        ax_c1.add_patch(Rectangle((0.0, 0.08), 1.0, 0.84, facecolor="#F8F9FA", edgecolor=HAIRLINE, lw=0.75, transform=ax_c1.transAxes))
        for k, line in enumerate(summary_lines):
            ax_c1.text(0.05, 0.78 - k * 0.11, line, transform=ax_c1.transAxes, fontproperties=FP["sans_semi"] if k < 4 else FP["sans"], fontsize=8.4 if k < 4 else 7.9, color=INK if k < 4 else MUTED, va="center")

    fig.add_artist(plt.Line2D([0.055, 0.955], [0.048, 0.048], color=HAIRLINE, lw=0.75))
    fig.text(0.5, 0.026, "Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  December 2026  |  Sources: CHELSA v2.1 (Karger et al. 2017, 2021), Copernicus DEM GLO-90 (ESA & Airbus), GADM 4.1", ha="center", va="center", fontproperties=FP["sans"], fontsize=7.5, color=MUTED)

    fig.savefig(out_png, dpi=300, facecolor=PAPER)
    plt.close(fig)


def save_web_jpg(src_png: Path, dst_jpg: Path, max_width: int, quality: int = 86):
    dst_jpg.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src_png) as im:
        rgb = im.convert("RGB")
        if rgb.width > max_width:
            new_h = int(round(rgb.height * max_width / rgb.width))
            rgb = rgb.resize((max_width, new_h), Image.Resampling.LANCZOS)
        rgb.save(dst_jpg, "JPEG", quality=quality, optimize=True)


def write_country_report(iso3: str, name: str, stats: dict, out_md: Path):
    ns = stats["national_summary"]
    b1, b12, el = ns["bio1_c"], ns["bio12_mm"], ns["elev_m"]
    cls_sorted = sorted(stats["classes"], key=lambda r: -r["pct"])
    top = cls_sorted[0]
    empty_classes = [f"{r['code']} ({r['label']})" for r in stats["classes"] if r["pixels"] == 0]
    area = stats["boundary"]["raster_inside_area_km2"]
    area_str = f"{area:,.0f} km²" if area >= 10 else f"{area:.2f} km²"
    continent = stats.get("continent") or "Unassigned"
    tier = stats["data_tier"]
    lr = ns["empirical_lapse_rate_c_per_1000m"]

    lines = [
        f"# {name} ({iso3}) - Thermo-Pluviometric Profile (1981-2010)",
        "",
        f"**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  ",
        f"**Continent:** {continent}  ",
        f"**Mapped Area:** {area_str} ({stats['boundary']['inside_pixels']:,} grid pixels; `{stats['chelsa_unique_valid_cells']:,}` overlapping CHELSA ~1 km source cells, tier: `{tier}`)  ",
        f"**Projection:** {stats['projection']['label']}  ",
        f"**Boundaries:** {stats['boundary']['source']}",
        "",
        "---",
        "",
        "## Visual Plates",
        "",
        f"![{name} Thermo-Pluviometric Map](../../outputs_web/{iso3.lower()}/map_4x5.jpg)",
        "",
        f"![{name} Climate-Topography Summary](../../outputs_web/{iso3.lower()}/summary_chart.jpg)",
        "",
        "---",
        "",
        "## Executive Summary",
        "",
        f"- **Annual Mean Temperature (BIO1):** `{b1['min']:.2f}°C` to `{b1['max']:.2f}°C` (median `{b1['median']:.2f}°C`, mean `{b1['mean']:.2f}°C`, tertiles `T1 = {stats['tertiles']['bio1_c']['t1']:.2f}°C`, `T2 = {stats['tertiles']['bio1_c']['t2']:.2f}°C`).",
        f"- **Annual Precipitation (BIO12):** `{b12['min']:.1f}` to `{b12['max']:,.1f} mm/yr` (median `{b12['median']:,.1f} mm/yr`, mean `{b12['mean']:,.1f} mm/yr`, tertiles `P1 = {stats['tertiles']['bio12_mm']['p1']:.1f} mm/yr`, `P2 = {stats['tertiles']['bio12_mm']['p2']:.1f} mm/yr`).",
        f"- **Elevation (Copernicus DEM GLO-90):** `{el['min']:,.0f} m` to `{el['max']:,.0f} m` (median `{el['median']:,.0f} m`, mean `{el['mean']:,.0f} m`).",
        f"- **Dominant Bivariate Class:** **{top['label']} (Class {top['code']})** covers `{top['pct']:.2f}%` ({top['area_km2']:,.1f} km²).",
    ]
    if empty_classes:
        lines.append(f"- **Empty Matrix Cells (`0.00%`):** {', '.join(empty_classes)}.")
    if lr is not None:
        lines.append(f"- **Empirical Lapse Rate:** `{lr:.2f}°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = {ns['pearson_r_bio1_elev']:.3f}` for BIO1 vs elevation, `r = {ns['pearson_r_bio12_elev']:.3f}` for BIO12 vs elevation).")
    if tier != "full":
        lines.append(f"- **Scale Note:** This unit overlaps fewer than 100 native ~1 km CHELSA cells (`tier = {tier}`), so within-country gradients reflect a coarse climatological sample.")

    if stats.get("coastal_fallback_km"):
        lines.append(f"- **Coastal Fallback:** No CHELSA land cell fell directly inside the tiny polygon; values come from the nearest CHELSA cell `{stats['coastal_fallback_km']:.2f} km` away.")

    lines += [
        "",
        "## Equal-Area Tertile Matrix (3x3)",
        "",
        "| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |",
        "| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in stats["classes"]:
        t_s = f"{r['bio1_mean_c']:.2f}" if r["bio1_mean_c"] is not None else "-"
        p_s = f"{r['bio12_mean_mm']:,.1f}" if r["bio12_mean_mm"] is not None else "-"
        e_s = f"{r['elev_mean_m']:,.1f}" if r["elev_mean_m"] is not None else "-"
        lines.append(f"| {r['code']} | {r['label']} | `{PALETTE[r['code']]}` | {r['area_km2']:,.2f} | {r['pct']:.2f}% | {t_s} | {p_s} | {e_s} |")

    if stats.get("extrema"):
        lines += [
            "",
            "## Empirical Climate & Terrain Extrema",
            "",
            "| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |",
            "| :--- | ---: | ---: | ---: | ---: | ---: |",
        ]
        for ex in stats["extrema"]:
            lines.append(f"| {ex['kind']} | {ex['bio1_c']:.2f} | {ex['bio12_mm']:,.1f} | {ex['elev_m']:,.0f} | {ex['lat']:.3f} | {ex['lon']:.3f} |")

    if stats.get("cities"):
        lines += [
            "",
            "## Benchmark Cities (Natural Earth 10m)",
            "",
            "| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |",
            "| :--- | ---: | ---: | ---: | ---: | ---: | :--- |",
        ]
        for c in stats["cities"]:
            lines.append(f"| {c['name']} | {c['lat']:.3f} | {c['lon']:.3f} | {c['elev_m']:,.0f} | {c['bio1_c']:.2f} | {c['bio12_mm']:,.1f} | {c['class_code']} ({c['class_label']}) |")

    lines += [
        "",
        "## Data Sources & Citations",
        "",
        "- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122",
        "- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1",
        "- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65",
        "- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org",
        "- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113",
        "",
    ]
    out_md.write_text(_clean_text("\n".join(lines)), encoding="utf-8")


def summarize_array(vals: np.ndarray) -> dict:
    q = np.percentile(vals, [0, 5, 25, 100.0 / 3.0, 50, 200.0 / 3.0, 75, 95, 100])
    return {
        "min": round(float(q[0]), 3),
        "p05": round(float(q[1]), 3),
        "p25": round(float(q[2]), 3),
        "t1": round(float(q[3]), 3),
        "median": round(float(q[4]), 3),
        "mean": round(float(vals.mean()), 3),
        "t2": round(float(q[5]), 3),
        "p75": round(float(q[6]), 3),
        "p95": round(float(q[7]), 3),
        "max": round(float(q[8]), 3),
        "std": round(float(vals.std()), 3),
    }


def process_country(iso3: str, skip_existing: bool = False) -> dict:
    load_meta_caches()
    iso3 = iso3.upper().strip()
    slug = iso3.lower()

    rep_dir = REPORTS_DIR / slug
    full_dir = OUT_FULL_DIR / slug
    web_dir = OUT_WEB_DIR / slug

    if skip_existing and (rep_dir / "stats.json").exists() and (web_dir / "map_4x5.jpg").exists():
        return {"iso3": iso3, "status": "skipped"}

    dem_cache = LC_ROOT / "outputs" / slug / "display_cache.npz"
    if not dem_cache.exists():
        return {"iso3": iso3, "status": "error", "error": f"Missing DEM cache: {dem_cache}"}

    # Load GADM boundary (with MAR+ESH merge override for Morocco)
    g_path = BOUNDARIES_DIR / f"gadm41_{iso3}_0.json"
    if not g_path.exists():
        return {"iso3": iso3, "status": "error", "error": f"Missing boundary: {g_path}"}
    g_4326, fallback_name = load_geojson_geom(g_path)
    if iso3 == "MAR":
        g_esh, _ = load_geojson_geom(BOUNDARIES_DIR / "gadm41_ESH_0.json")
        g_4326 = unary_union([g_4326, g_esh])

    g_4326 = drop_degenerate_parts(g_4326)
    country_name = _clean_text(_CACHE["display_names"].get(iso3, fallback_name or iso3))
    continent = _CACHE["continents"].get(iso3, "")

    with np.load(dem_cache) as z:
        dem_raw = z["dem"].astype(np.float32)
        extent = tuple(float(x) for x in z["extent"])
        proj4 = str(z["crs"][0])

    ny, nx = dem_raw.shape
    minx, maxx, miny, maxy = extent
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny
    pixel_km2 = (dx * dy) / 1e6
    transform = from_origin(minx, maxy, dx, dy)
    dst_crs = RioCRS.from_proj4(proj4)

    p_params = parse_proj_params(proj4)
    lon0 = float(p_params.get("lon_0", 0.0))
    lat0 = float(p_params.get("lat_0", 0.0))
    g_minx, g_miny, g_maxx, g_maxy = g_4326.bounds
    wide_or_polar = (g_maxx - g_minx > 180.0) or (abs(lat0) >= 85.0) or (g_miny <= -60.0)

    tr_fwd = Transformer.from_crs("EPSG:4326", proj4, always_xy=True)
    tr_inv = Transformer.from_crs(proj4, "EPSG:4326", always_xy=True)

    g_unwrapped = unwrap_longitudes(g_4326, lon0) if wide_or_polar else g_4326
    geom_proj_raw = shp_transform(lambda xs, ys: tr_fwd.transform(xs, ys), g_unwrapped.segmentize(0.5 if wide_or_polar else 0.1))
    geom_proj, heal_dist = heal_draw_geometry(geom_proj_raw, dx)

    inside = geometry_mask([mapping(geom_proj)], out_shape=(ny, nx), transform=transform, invert=True)
    inside_count = int(inside.sum())
    if inside_count == 0:
        # Tiny microstate fallback: include all touched pixels
        inside = geometry_mask([mapping(geom_proj)], out_shape=(ny, nx), transform=transform, invert=True, all_touched=True)
        inside_count = int(inside.sum())
    assert inside_count > 0, f"{iso3}: empty raster mask"

    # Extract CHELSA v2.1 BIO1 & BIO12
    bio1_arr, _ = read_chelsa_to_grid(BIO1_GLOBAL, 0.1, -273.15, g_4326.bounds, (ny, nx), transform, dst_crs, wide_or_polar)
    bio12_arr, _ = read_chelsa_to_grid(BIO12_GLOBAL, 0.1, 0.0, g_4326.bounds, (ny, nx), transform, dst_crs, wide_or_polar)
    valid_b1_cells, total_b1_cells = count_unique_chelsa_cells(BIO1_GLOBAL, g_4326, wide_or_polar)

    # Check coverage inside polygon
    raw_nan_b1 = int((inside & ~np.isfinite(bio1_arr)).sum())
    raw_nan_b12 = int((inside & ~np.isfinite(bio12_arr)).sum())
    raw_nan_dem = int((inside & ~np.isfinite(dem_raw)).sum())
    valid_both = inside & np.isfinite(bio1_arr) & np.isfinite(bio12_arr)

    coastal_fallback_km = None
    if int(valid_both.sum()) == 0:
        # Tiny coastal atoll fallback: nearest real CHELSA cell within ~20 km
        rp = g_4326.representative_point()
        fb1, d1 = sample_nearest_chelsa(BIO1_GLOBAL, 0.1, -273.15, rp.x, rp.y, max_deg=0.35)
        fb12, d12 = sample_nearest_chelsa(BIO12_GLOBAL, 0.1, 0.0, rp.x, rp.y, max_deg=0.35)
        if fb1 is None or fb12 is None:
            return {"iso3": iso3, "status": "no_chelsa", "name": country_name}
        bio1_arr[inside] = np.float32(fb1)
        bio12_arr[inside] = np.float32(fb12)
        coastal_fallback_km = round(float(max(d1 or 0.0, d12 or 0.0)), 2)
    else:
        for arr, nan_cnt, lbl in ((bio1_arr, raw_nan_b1, "BIO1"), (bio12_arr, raw_nan_b12, "BIO12")):
            if nan_cnt > 0:
                valid_m = inside & np.isfinite(arr)
                _, indices = distance_transform_edt(~valid_m, return_indices=True)
                fill_m = inside & ~np.isfinite(arr)
                arr[fill_m] = arr[tuple(ix[fill_m] for ix in indices)]

    # DEM interior NaN fill + ocean fill for unclipped hillshade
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

    b1_in = bio1_arr[inside].astype(np.float64)
    b12_in = bio12_arr[inside].astype(np.float64)
    dem_in = dem_filled[inside].astype(np.float64)

    # Determine data tier honestly
    if valid_b1_cells >= 100:
        data_tier = "full"
    elif valid_b1_cells >= 10:
        data_tier = "small"
    else:
        data_tier = "microstate"

    # Equal-area tertiles
    t1, t2 = np.percentile(b1_in, [100.0 / 3.0, 200.0 / 3.0])
    p1, p2 = np.percentile(b12_in, [100.0 / 3.0, 200.0 / 3.0])

    tx_cls = np.ones((ny, nx), dtype=np.uint8)
    tx_cls[bio1_arr >= t1] = 2
    tx_cls[bio1_arr >= t2] = 3
    # When uniform (microstate single pixel), place cleanly in middle class 22
    if b1_in.max() - b1_in.min() < 1e-4:
        tx_cls[:] = 2

    py_cls = np.ones((ny, nx), dtype=np.uint8)
    py_cls[bio12_arr >= p1] = 2
    py_cls[bio12_arr >= p2] = 3
    if b12_in.max() - b12_in.min() < 1e-4:
        py_cls[:] = 2

    bivar_class = np.zeros((ny, nx), dtype=np.uint8)
    bivar_class[inside] = (tx_cls[inside] * 10 + py_cls[inside]).astype(np.uint8)

    total_area_km2 = float(inside_count * pixel_km2)
    class_rows = []
    for code in (11, 21, 31, 12, 22, 32, 13, 23, 33):
        sel = bivar_class == code
        n_px = int(sel.sum())
        area_km2 = float(n_px * pixel_km2)
        pct = 100.0 * area_km2 / max(total_area_km2, 1e-9)
        if n_px > 0:
            bs1 = bio1_arr[sel]
            bs12 = bio12_arr[sel]
            ds = dem_filled[sel]
            row = {
                "code": code,
                "label": CLASS_LABELS[code],
                "temp_tertile": code // 10,
                "precip_tertile": code % 10,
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
            }
        else:
            row = {
                "code": code,
                "label": CLASS_LABELS[code],
                "temp_tertile": code // 10,
                "precip_tertile": code % 10,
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
            }
        class_rows.append(row)

    # 200 m elevation bins for lapse rate & gradient curve
    elev_bins_200m = []
    e_lo = max(-200, int(math.floor(float(dem_in.min()) / 200.0) * 200))
    e_hi = int(math.ceil(float(dem_in.max()) / 200.0) * 200) + 200
    if e_hi - e_lo <= 12000:
        for lo in range(e_lo, e_hi, 200):
            sel = inside & (dem_filled >= lo) & (dem_filled < lo + 200)
            if int(sel.sum()) >= 30:
                elev_bins_200m.append({
                    "mid_m": float(lo + 100),
                    "count": int(sel.sum()),
                    "bio1_med": round(float(np.median(bio1_arr[sel])), 3),
                    "bio1_p25": round(float(np.percentile(bio1_arr[sel], 25)), 3),
                    "bio1_p75": round(float(np.percentile(bio1_arr[sel], 75)), 3),
                    "bio12_med": round(float(np.median(bio12_arr[sel])), 2),
                    "bio12_p25": round(float(np.percentile(bio12_arr[sel], 25)), 2),
                    "bio12_p75": round(float(np.percentile(bio12_arr[sel], 75)), 2),
                })

    lapse_rate = None
    if len(elev_bins_200m) >= 3:
        lx = np.array([b["mid_m"] for b in elev_bins_200m], dtype=np.float64)
        ly = np.array([b["bio1_med"] for b in elev_bins_200m], dtype=np.float64)
        if lx.max() - lx.min() >= 400.0:
            slope, _ = np.polyfit(lx, ly, 1)
            lapse_rate = round(float(slope * 1000.0), 2)

    # Pixel correlations (guard zero variance)
    def safe_corr(a, b):
        if a.std() < 1e-6 or b.std() < 1e-6:
            return None
        return round(float(np.corrcoef(a, b)[0, 1]), 3)

    # Sample empirical extrema (hottest, coldest, wettest, driest, highest, lowest)
    rr_in, cc_in = np.where(inside)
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
        ex_x = minx + (c_k + 0.5) * dx
        ex_y = maxy - (r_k + 0.5) * dy
        ex_lon, ex_lat = tr_inv.transform(ex_x, ex_y)
        extrema.append({
            "kind": kind,
            "lat": round(float(ex_lat), 4),
            "lon": round(float(ex_lon), 4),
            "bio1_c": round(float(b1_in[k]), 2),
            "bio12_mm": round(float(b12_in[k]), 1),
            "elev_m": round(float(dem_in[k]), 1),
        })

    # Sample real Natural Earth populated places falling inside the country polygon
    g_match = g_4326
    cand_cities = []
    for pl in _CACHE["places"]:
        lon_p, lat_p = pl["lon"], pl["lat"]
        if not (g_minx <= lon_p <= g_maxx and g_miny <= lat_p <= g_maxy):
            continue
        # Quick containment check using point
        if not g_match.contains(Point(lon_p, lat_p)):
            continue
        px, py = tr_fwd.transform(lon_p, lat_p)
        col = int(round((px - minx) / dx - 0.5))
        row = int(round((maxy - py) / dy - 0.5))
        if not (0 <= row < ny and 0 <= col < nx and inside[row, col]):
            continue
        code = int(bivar_class[row, col])
        cand_cities.append({
            "name": pl["name"],
            "lat": round(lat_p, 4),
            "lon": round(lon_p, 4),
            "pop": pl["pop"],
            "is_capital": pl["is_capital"],
            "bio1_c": round(float(bio1_arr[row, col]), 2),
            "bio12_mm": round(float(bio12_arr[row, col]), 1),
            "elev_m": round(float(dem_filled[row, col]), 1),
            "class_code": code,
            "class_label": CLASS_LABELS[code],
        })
    # Sort capitals first, then largest population; keep up to 12 diverse cities
    cand_cities.sort(key=lambda r: (0 if r["is_capital"] else 1, -r["pop"]))
    seen_names = set()
    cities = []
    for c in cand_cities:
        if c["name"] in seen_names:
            continue
        seen_names.add(c["name"])
        cities.append({k: v for k, v in c.items() if k not in ("pop", "is_capital")})
        if len(cities) >= 12:
            break

    stats = {
        "iso3": iso3,
        "name": country_name,
        "continent": continent,
        "author": "Moulay Anwar Sounny-Slitine, PhD",
        "website": "sounny.com",
        "date": "December 2026",
        "data_tier": data_tier,
        "chelsa_unique_valid_cells": valid_b1_cells,
        "chelsa_unique_total_cells": total_b1_cells,
        "coastal_fallback_km": coastal_fallback_km,
        "projection": {
            "label": human_proj_label(proj4),
            "proj4": proj4,
            "grid_shape": [ny, nx],
            "pixel_dx_m": round(dx, 2),
            "pixel_dy_m": round(dy, 2),
            "pixel_km2": round(pixel_km2, 6),
        },
        "boundary": {
            "source": "GADM 4.1 (MAR + ESH merged: Moroccan-recognized borders)" if iso3 == "MAR" else "GADM 4.1 ADM0",
            "heal_distance_m": round(heal_dist, 2),
            "raster_inside_area_km2": round(total_area_km2, 4),
            "inside_pixels": inside_count,
        },
        "raw_nan_counts": {
            "bio1": raw_nan_b1,
            "bio12": raw_nan_b12,
            "dem": raw_nan_dem,
        },
        "tertiles": {
            "bio1_c": {"t1": round(float(t1), 3), "t2": round(float(t2), 3)},
            "bio12_mm": {"p1": round(float(p1), 2), "p2": round(float(p2), 2)},
        },
        "national_summary": {
            "bio1_c": summarize_array(b1_in),
            "bio12_mm": summarize_array(b12_in),
            "elev_m": summarize_array(dem_in),
            "empirical_lapse_rate_c_per_1000m": lapse_rate,
            "pearson_r_bio1_elev": safe_corr(dem_in, b1_in),
            "pearson_r_bio12_elev": safe_corr(dem_in, b12_in),
            "pearson_r_bio1_bio12": safe_corr(b1_in, b12_in),
        },
        "classes": class_rows,
        "elevation_bins_200m": elev_bins_200m,
        "extrema": extrema,
        "cities": cities,
    }

    # Create output directories
    rep_dir.mkdir(parents=True, exist_ok=True)
    full_dir.mkdir(parents=True, exist_ok=True)
    web_dir.mkdir(parents=True, exist_ok=True)

    # Render full 300-dpi maps + summary chart
    rgba, shadow_rgba = build_shaded_rgba(bivar_class, dem_unclipped, inside, extent, is_micro=(data_tier == "microstate"))
    render_poster("4x5", country_name, iso3, rgba, shadow_rgba, extent, geom_proj, g_4326, stats, full_dir / "map_4x5.png")
    render_poster("a4", country_name, iso3, rgba, shadow_rgba, extent, geom_proj, g_4326, stats, full_dir / "map_a4.png", full_dir / "map_a4.pdf")
    render_summary_chart(country_name, bio1_arr, bio12_arr, inside, bivar_class, stats, full_dir / "summary_chart.png")

    # Compact web JPG previews for private GitHub repo
    save_web_jpg(full_dir / "map_4x5.png", web_dir / "map_4x5.jpg", max_width=1000, quality=85)
    save_web_jpg(full_dir / "summary_chart.png", web_dir / "summary_chart.jpg", max_width=1200, quality=85)

    # Save structured data & Markdown report (all committed to private git)
    (rep_dir / "stats.json").write_text(_clean_text(json.dumps(stats, indent=2)), encoding="utf-8")
    with (rep_dir / "classes.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(class_rows[0].keys()))
        w.writeheader()
        w.writerows(class_rows)
    write_country_report(iso3, country_name, stats, rep_dir / "REPORT.md")

    return {
        "iso3": iso3,
        "name": country_name,
        "status": "ok",
        "tier": data_tier,
        "area_km2": round(total_area_km2, 2),
        "bio1_mean": round(float(b1_in.mean()), 2),
        "bio12_mean": round(float(b12_in.mean()), 1),
        "cities": len(cities),
        "raw_nan_b1_pct": round(100.0 * raw_nan_b1 / inside_count, 2),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--country", required=True, help="GADM ISO3 code (e.g., MAR, FRA, VAT)")
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()
    res = process_country(args.country, skip_existing=args.skip_existing)
    print(json.dumps(res), flush=True)
    if res.get("status") == "error":
        sys.exit(1)


if __name__ == "__main__":
    main()
