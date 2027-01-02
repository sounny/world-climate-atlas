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
from scipy.ndimage import binary_fill_holes, distance_transform_edt, gaussian_filter
from shapely.geometry import MultiPolygon, Point, Polygon, box, mapping, shape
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

# Display name normalization overrides (English / UN standard names)
DISPLAY_NAME_OVERRIDES = {
    "CIV": "Côte d'Ivoire",
    "SWZ": "Eswatini",
    "TUR": "Türkiye",
    "MEX": "Mexico",
}

# Inset framing specs (lon_min, lat_min, lon_max, lat_max) in WGS84 (unwrapped >180 when crossing antimeridian).
# Stats remain 100% full-territory equal-area; insets solely improve map legibility.
INSET_SPECS = {
    "CHL": {
        "main_bbox": (-76.2, -56.2, -66.0, -17.3),
        "main_label": "Continental Chile",
        "insets": [
            {"label": "RAPA NUI (EASTER I.)", "bbox": (-109.52, -27.24, -109.20, -27.02)},
            {"label": "JUAN FERNÁNDEZ", "bbox": (-80.85, -33.82, -78.75, -33.55)},
        ],
    },
    "ECU": {
        "main_bbox": (-81.25, -5.15, -75.05, 1.65),
        "main_label": "Mainland Ecuador",
        "insets": [
            {"label": "GALÁPAGOS ISLANDS", "bbox": (-91.75, -1.50, -89.15, 1.72)},
        ],
    },
    "ESP": {
        "main_bbox": (-9.55, 35.85, 4.45, 43.95),
        "main_label": "Iberian Peninsula & Balearics",
        "insets": [
            {"label": "CANARY ISLANDS", "bbox": (-18.30, 27.55, -13.30, 29.50)},
        ],
    },
    "JPN": {
        "main_bbox": (128.5, 30.0, 146.2, 45.7),
        "main_label": "Main Japanese Islands",
        "insets": [
            {"label": "RYUKYU / OKINAWA", "bbox": (122.8, 24.0, 131.6, 28.8)},
        ],
    },
    "PRT": {
        "main_bbox": (-9.65, 36.85, -6.10, 42.30),
        "main_label": "Mainland Portugal",
        "insets": [
            {"label": "AZORES", "bbox": (-31.45, 36.85, -24.90, 39.85)},
            {"label": "MADEIRA", "bbox": (-17.40, 32.35, -16.20, 33.20)},
        ],
    },
    "NZL": {
        "main_bbox": (166.0, -47.55, 178.95, -34.25),
        "main_label": "North & South Islands",
        "insets": [
            {"label": "CHATHAM ISLANDS", "bbox": (183.10, -44.60, 184.05, -43.55)},
        ],
    },
    "FJI": {
        "main_bbox": (176.75, -21.20, 181.80, -15.65),
        "main_label": "Main Fiji Archipelago",
        "insets": [
            {"label": "ROTUMA", "bbox": (176.95, -12.56, 177.22, -12.42)},
        ],
    },
}

# Projection overrides for antimeridian-crossing countries where naive lon averaging failed
PROJ_OVERRIDES = {
    "FJI": "+proj=aea +lat_1=-19.5 +lat_2=-15.5 +lat_0=-17.5 +lon_0=178.0 +datum=WGS84 +units=m +no_defs",
    "KIR": "+proj=aea +lat_1=-12.0 +lat_2=3.0 +lat_0=-3.0 +lon_0=-170.0 +datum=WGS84 +units=m +no_defs",
    "UMI": "+proj=aea +lat_1=5.0 +lat_2=25.0 +lat_0=15.0 +lon_0=-170.0 +datum=WGS84 +units=m +no_defs",
}

# Process-level caches (fast across multi-country workers)
_CACHE: dict = {}


def _clean_text(s: str) -> str:
    """Guarantee zero U+2013/U+2014 dashes in generated text."""
    return s.replace("\u2014", "-").replace("\u2013", "-")


def _dedupe_cities(cand_cities: list[dict], max_cities: int = 12) -> list[dict]:
    """Sort capitals first then largest pop; collapse spaces and drop metro duplicates <0.08 deg."""
    cand_cities.sort(key=lambda r: (0 if r["is_capital"] else 1, -r["pop"]))
    seen_names: set[str] = set()
    kept_coords: list[tuple[float, float]] = []
    cities: list[dict] = []
    for c in cand_cities:
        clean_name = " ".join(str(c["name"]).split())
        if clean_name in seen_names:
            continue
        lat_c, lon_c = float(c["lat"]), float(c["lon"])
        too_close = False
        for kl, ko in kept_coords:
            dlat = lat_c - kl
            dlon = (lon_c - ko) * math.cos(math.radians(lat_c))
            if math.hypot(dlat, dlon) < 0.08:
                too_close = True
                break
        if too_close:
            continue
        seen_names.add(clean_name)
        kept_coords.append((lat_c, lon_c))
        rec = {k: v for k, v in c.items() if k not in ("pop", "is_capital")}
        rec["name"] = clean_name
        cities.append(rec)
        if len(cities) >= max_cities:
            break
    return cities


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
                "name": _clean_text(" ".join(str(name).split())),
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
    """Count exact unique CHELSA ~1 km source cells overlapping the country polygon.
    Uses non-overlapping spatial tiles for wide/polar/antimeridian polygons so no
    hardcoded placeholder is ever returned and memory stays bounded.
    """
    if not wide_or_polar:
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

    # Chunked exact cell count across non-overlapping integer pixel windows
    valid_total = 0
    all_total = 0
    with rasterio.open(src_path) as src:
        sb = src.bounds
        # Build list of non-overlapping 30x30 deg bounding tiles inside [-180,180]x[-90,90]
        g_clean = geom_4326.buffer(0)
        parts = polygon_parts(g_clean)
        if not parts:
            return 0, 0
        # Fast path for sparse island collections (KIR, UMI): count real center-in-polygon unique cells
        total_bbox_area = (g_clean.bounds[2] - g_clean.bounds[0]) * (g_clean.bounds[3] - g_clean.bounds[1])
        poly_area_sum = sum(p.area for p in parts)
        if poly_area_sum < 10.0 and total_bbox_area > 50.0:
            # Sparse Pacific/Caribbean atolls: use center-in-polygon (all_touched=False) so curved reefs do not
            # overcount ocean cells as land.
            seen_rc: set[tuple[int, int]] = set()
            valid_rc: set[tuple[int, int]] = set()
            for p in parts:
                pw, ps, pe, pn = p.bounds
                w_c = max(sb.left, pw - 0.02)
                e_c = min(sb.right, pe + 0.02)
                s_c = max(sb.bottom, ps - 0.02)
                n_c = min(sb.top, pn + 0.02)
                if w_c >= e_c or s_c >= n_c:
                    continue
                win = from_bounds(w_c, s_c, e_c, n_c, src.transform).round_offsets().round_lengths()
                win = win.intersection(rasterio.windows.Window(0, 0, src.width, src.height))
                if win.width < 1 or win.height < 1:
                    continue
                raw = src.read(1, window=win)
                wt = src.window_transform(win)
                mask = geometry_mask([mapping(p)], out_shape=raw.shape, transform=wt, invert=True, all_touched=False)
                rr, cc = np.where(mask)
                r0, c0 = int(win.row_off), int(win.col_off)
                for r_i, c_i in zip(rr.tolist(), cc.tolist()):
                    key = (r0 + r_i, c0 + c_i)
                    seen_rc.add(key)
                    if raw[r_i, c_i] != 65535:
                        valid_rc.add(key)
            return len(valid_rc), len(seen_rc)

        # Continental wide/polar path (RUS, ATA, USA, US-AK, NZL): iterate non-overlapping integer pixel strips
        step = 30.0
        for lon_lo in np.arange(-180.0, 180.0, step):
            lon_hi = min(180.0, lon_lo + step)
            for lat_lo in np.arange(-90.0, 90.0, step):
                lat_hi = min(90.0, lat_lo + step)
                tile = box(lon_lo, lat_lo, lon_hi, lat_hi)
                if not g_clean.intersects(tile):
                    continue
                sub = g_clean.intersection(tile)
                if sub.is_empty:
                    continue
                w_c = max(sb.left, lon_lo)
                e_c = min(sb.right, lon_hi)
                s_c = max(sb.bottom, lat_lo)
                n_c = min(sb.top, lat_hi)
                if w_c >= e_c or s_c >= n_c:
                    continue
                # Strictly floor/ceil integer window snapped to grid without overlap
                c0 = int(math.floor((w_c - src.transform.c) / src.transform.a))
                c1 = int(math.floor((e_c - src.transform.c) / src.transform.a))
                r0 = int(math.floor((n_c - src.transform.f) / src.transform.e))
                r1 = int(math.floor((s_c - src.transform.f) / src.transform.e))
                c0 = max(0, min(src.width, c0))
                c1 = max(0, min(src.width, c1))
                r0 = max(0, min(src.height, r0))
                r1 = max(0, min(src.height, r1))
                if c1 <= c0 or r1 <= r0:
                    continue
                win = rasterio.windows.Window(c0, r0, c1 - c0, r1 - r0)
                raw = src.read(1, window=win)
                wt = src.window_transform(win)
                mask = geometry_mask([mapping(sub)], out_shape=raw.shape, transform=wt, invert=True, all_touched=True)
                all_total += int(mask.sum())
                valid_total += int((mask & (raw != 65535)).sum())
    return valid_total, all_total


def count_bio12_saturated_cells(bio1_path: Path, bio12_path: Path, geom_4326, wide_or_polar: bool) -> int:
    """Count exact native CHELSA ~1 km source cells where BIO12 == 65535 (uint16 cap)
    while BIO1 is valid (!= 65535) inside geom_4326.
    """
    sat = 0
    g_clean = geom_4326.buffer(0)
    parts = polygon_parts(g_clean)
    if not parts:
        return 0
    with rasterio.open(bio1_path) as s1, rasterio.open(bio12_path) as s12:
        sb = s1.bounds
        if not wide_or_polar:
            w, s, e, n = g_clean.bounds
            w_c = max(sb.left, w - 0.05)
            e_c = min(sb.right, e + 0.05)
            s_c = max(sb.bottom, s - 0.05)
            n_c = min(sb.top, n + 0.05)
            if w_c >= e_c or s_c >= n_c:
                return 0
            win = from_bounds(w_c, s_c, e_c, n_c, s1.transform).round_offsets().round_lengths()
            win = win.intersection(rasterio.windows.Window(0, 0, s1.width, s1.height))
            if win.width < 1 or win.height < 1:
                return 0
            r1 = s1.read(1, window=win)
            r12 = s12.read(1, window=win)
            if not (r12 == 65535).any():
                return 0
            wt = s1.window_transform(win)
            mask = geometry_mask([mapping(g_clean)], out_shape=r1.shape, transform=wt, invert=True, all_touched=True)
            return int((mask & (r1 != 65535) & (r12 == 65535)).sum())
        else:
            step = 30.0
            for lon_lo in np.arange(-180.0, 180.0, step):
                lon_hi = min(180.0, lon_lo + step)
                for lat_lo in np.arange(-90.0, 90.0, step):
                    lat_hi = min(90.0, lat_lo + step)
                    tile = box(lon_lo, lat_lo, lon_hi, lat_hi)
                    if not g_clean.intersects(tile):
                        continue
                    sub = g_clean.intersection(tile)
                    if sub.is_empty:
                        continue
                    w_c = max(sb.left, lon_lo)
                    e_c = min(sb.right, lon_hi)
                    s_c = max(sb.bottom, lat_lo)
                    n_c = min(sb.top, lat_hi)
                    c0 = max(0, min(s1.width, int(math.floor((w_c - s1.transform.c) / s1.transform.a))))
                    c1 = max(0, min(s1.width, int(math.floor((e_c - s1.transform.c) / s1.transform.a))))
                    r0 = max(0, min(s1.height, int(math.floor((n_c - s1.transform.f) / s1.transform.e))))
                    r1_i = max(0, min(s1.height, int(math.floor((s_c - s1.transform.f) / s1.transform.e))))
                    if c1 <= c0 or r1_i <= r0:
                        continue
                    win = rasterio.windows.Window(c0, r0, c1 - c0, r1_i - r0)
                    arr12 = s12.read(1, window=win)
                    if not (arr12 == 65535).any():
                        continue
                    arr1 = s1.read(1, window=win)
                    wt = s1.window_transform(win)
                    mask = geometry_mask([mapping(sub)], out_shape=arr1.shape, transform=wt, invert=True, all_touched=True)
                    sat += int((mask & (arr1 != 65535) & (arr12 == 65535)).sum())
    return sat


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


NICE_SCALE_CANDIDATES = [
    (100.0, "100 m"),
    (200.0, "200 m"),
    (400.0, "400 m"),
    (1000.0, "1 km"),
    (2000.0, "2 km"),
    (4000.0, "4 km"),
    (10000.0, "10 km"),
    (20000.0, "20 km"),
    (40000.0, "40 km"),
    (50000.0, "50 km"),
    (100000.0, "100 km"),
    (200000.0, "200 km"),
    (400000.0, "400 km"),
    (500000.0, "500 km"),
    (1000000.0, "1,000 km"),
    (2000000.0, "2,000 km"),
    (4000000.0, "4,000 km"),
]


def _format_scale_half(total_m: float) -> str:
    half_val = total_m / 2.0
    if total_m >= 1000.0:
        hv_km = half_val / 1000.0
        if abs(hv_km - round(hv_km)) < 1e-6:
            return f"{int(round(hv_km)):,}"
        return f"{hv_km:g}"
    return f"{int(round(half_val))}"


def pick_scale_bar_length(panel_width_m: float) -> tuple[float, str]:
    """Return (length_m, unit_label_full) covering ~18-32% of panel width using strictly nice integer endpoints."""
    target = panel_width_m * 0.24
    best = min(NICE_SCALE_CANDIDATES, key=lambda c: abs(math.log(max(c[0], 1.0) / max(target, 1.0))))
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
    """Draw monochrome Robinson world locator with subject highlighted in #1C6BA0 + halo ring clipped to globe rim."""
    world_r, extent_r = _CACHE["world_robinson"]
    tr_r = _CACHE["robinson_tr"]
    ox, oy = _CACHE["robinson_outline"]

    ax = fig.add_axes(rect, zorder=3)
    ax.set_facecolor("none")

    # Build Robinson ellipse clip patch so halo rings never spill outside the globe rim
    clip_verts = np.column_stack([ox, oy])
    clip_patch = PathPatch(MplPath(clip_verts), facecolor="none", edgecolor="none", transform=ax.transData)
    ax.add_patch(clip_patch)

    for g in world_r:
        for patch in geom_to_patches(g, facecolor="#DCDBD5", edgecolor="none", zorder=1):
            patch.set_clip_path(clip_patch)
            ax.add_patch(patch)

    sub_clean = drop_degenerate_parts(subject_geom_4326)
    sub_r = shp_transform(lambda xs, ys: tr_r.transform(xs, ys), sub_clean.segmentize(2.0))
    for patch in geom_to_patches(sub_r, facecolor=PALETTE[13], edgecolor="#134A70", linewidth=0.4, zorder=3):
        patch.set_clip_path(clip_patch)
        ax.add_patch(patch)

    # Halo ring around representative point, clipped strictly inside Robinson ellipse
    pt = sub_r.representative_point()
    res = (extent_r[1] - extent_r[0]) / 1440.0
    is_tiny = sub_r.area < (18.0 * res * res)
    diam = 10.5 + min(1.0, math.sqrt(max(sub_r.area, 0.0) / 3.0e12)) * 10.5
    ring_pts = [(pt.x, pt.y)]
    # If near antimeridian edge, add wrapped indicator on opposite edge so clipped half reads cleanly
    rx_max = max(abs(float(ox.min())), abs(float(ox.max())))
    if abs(pt.x) > 0.88 * rx_max:
        # Mirror across antimeridian using lon sign flip near +-180
        mir_x = -pt.x
        ring_pts.append((mir_x, pt.y))
    for rpx, rpy in ring_pts:
        ln, = ax.plot(
            [rpx],
            [rpy],
            marker="o",
            markersize=diam,
            markerfacecolor="none",
            markeredgecolor=PALETTE[13],
            markeredgewidth=0.95,
            clip_on=True,
            zorder=5,
        )
        ln.set_clip_path(clip_patch)
        if is_tiny:
            dot, = ax.plot(
                [rpx],
                [rpy],
                marker="o",
                markersize=4.5,
                markerfacecolor=PALETTE[13],
                markeredgecolor=PAPER,
                markeredgewidth=0.75,
                clip_on=True,
                zorder=6,
            )
            dot.set_clip_path(clip_patch)

    ax.plot(ox, oy, color="#A8A69E", lw=0.65, zorder=7, clip_on=False)
    ax.set_xlim(extent_r[0], extent_r[1])
    ax.set_ylim(extent_r[2], extent_r[3])
    ax.set_aspect("equal")
    ax.axis("off")


def draw_scale_bar(ax_pg, x_left_in: float, y_bot_in: float, in_per_meter: float, panel_width_m: float):
    total_m, full_lbl = pick_scale_bar_length(panel_width_m)
    bar_w_in = total_m * in_per_meter
    # Shrink strictly along NICE_SCALE_CANDIDATES so halves stay clean integers (no banker's rounding)
    idx_cand = next((i for i, (m, _) in enumerate(NICE_SCALE_CANDIDATES) if abs(m - total_m) < 1e-6), 0)
    while bar_w_in > 1.44 and idx_cand > 0:
        idx_cand -= 1
        total_m, full_lbl = NICE_SCALE_CANDIDATES[idx_cand]
        bar_w_in = total_m * in_per_meter
    # Avoid ultra-narrow unreadable bars when a slightly longer nice bar still fits cleanly
    while bar_w_in < 0.62 and idx_cand < len(NICE_SCALE_CANDIDATES) - 1:
        next_m, next_lbl = NICE_SCALE_CANDIDATES[idx_cand + 1]
        if next_m * in_per_meter <= 1.48:
            idx_cand += 1
            total_m, full_lbl = next_m, next_lbl
            bar_w_in = total_m * in_per_meter
        else:
            break

    half_lbl = _format_scale_half(total_m)
    half_w = bar_w_in / 2.0
    bar_h = 0.064
    ax_pg.add_patch(Rectangle((x_left_in, y_bot_in), half_w, bar_h, facecolor=INK, edgecolor=INK, lw=0.6, zorder=5))
    ax_pg.add_patch(Rectangle((x_left_in + half_w, y_bot_in), half_w, bar_h, facecolor=PAPER, edgecolor=INK, lw=0.6, zorder=5))
    ly = y_bot_in + bar_h + 0.050

    # Estimate label width in inches (~0.056 in/char at 7.3 pt Segoe UI) and drop midpoint label if tight
    char_w = 0.056
    min_gap = 0.14
    w0 = len("0") * char_w
    wh = len(half_lbl) * char_w
    wf = len(full_lbl) * char_w
    show_mid = (half_w >= (w0 / 2.0 + wh / 2.0 + min_gap)) and (half_w >= (wh / 2.0 + wf / 2.0 + min_gap))

    if show_mid:
        ax_pg.text(x_left_in, ly, "0", ha="center", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
        ax_pg.text(x_left_in + half_w, ly, half_lbl, ha="center", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
        ax_pg.text(x_left_in + bar_w_in, ly, full_lbl, ha="center", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
    elif bar_w_in >= (w0 + wf + 0.18):
        ax_pg.text(x_left_in, ly, "0", ha="left", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
        ax_pg.text(x_left_in + bar_w_in, ly, full_lbl, ha="right", va="bottom", fontproperties=FP["sans"], fontsize=7.3, color=INK)
    else:
        ax_pg.text(x_left_in, ly, "0", ha="left", va="bottom", fontproperties=FP["sans"], fontsize=7.0, color=INK)
        ax_pg.text(x_left_in + bar_w_in + 0.06, ly, full_lbl, ha="left", va="bottom", fontproperties=FP["sans"], fontsize=7.0, color=INK)


def _format_bio1_ticks(t_vals: list[float]) -> tuple[list[str], float]:
    """Auto-bump BIO1 tick decimal precision (.1f -> .2f -> .3f) whenever rounded labels collide."""
    has_spread = (max(t_vals) - min(t_vals)) > 1e-4
    for prec, fs in ((1, 6.4), (2, 5.9), (3, 5.5)):
        labels = [f"{v:.{prec}f}" for v in t_vals]
        if (not has_spread) or (len(set(labels)) == len(labels)):
            return labels, fs
    return [f"{v:.3f}" for v in t_vals], 5.5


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

    t_labels, t_fs = _format_bio1_ticks(t_vals)
    for i, t_txt in enumerate(t_labels):
        ax.plot([i, i], [-0.06, -0.14], color=MUTED, lw=0.55, zorder=3)
        ax.text(i, -0.19, t_txt, ha="center", va="top", fontproperties=FP["sans"], fontsize=t_fs, color=MUTED)

    p_has_spread = (max(p_vals) - min(p_vals)) > 1e-3
    p_labels = []
    for val in p_vals:
        if abs(val) >= 1000:
            p_labels.append(f"{int(round(val)):,}")
        elif abs(val) >= 10:
            p_labels.append(f"{val:.0f}")
        else:
            p_labels.append(f"{val:.1f}")
    if p_has_spread and len(set(p_labels)) < len(p_labels):
        p_labels = [f"{val:,.1f}" for val in p_vals]
    for i, p_txt in enumerate(p_labels):
        ax.plot([-0.06, -0.14], [i, i], color=MUTED, lw=0.55, zorder=3)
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

    if geom_proj.is_empty:
        # Crisp shoreline contour derived directly from raster alpha mask (e.g., BVT DEM-aligned mask)
        xs_c = np.linspace(extent[0], extent[1], rgba.shape[1])
        ys_c = np.linspace(extent[3], extent[2], rgba.shape[0])
        ax_map.contour(xs_c, ys_c, rgba[..., 3], levels=[0.5], colors=["#3A3D42"], linewidths=0.45, alpha=0.6, zorder=3)
    else:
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
    bnd_lbl = stats.get("boundary", {}).get("source") or (
        "GADM 4.1 (Morocco recognized borders)" if iso3 == "MAR" else "GADM 4.1 ADM0"
    )
    if iso3 == "MAR" and "Morocco" not in bnd_lbl:
        bnd_lbl = "GADM 4.1 (Morocco recognized borders)"
    pub_date = stats.get("date") or "January 2027"
    pg.plot([margin_in, page_w - margin_in], [foot_rule_y, foot_rule_y], color=HAIRLINE, lw=0.75)
    pg.text(page_w / 2.0, foot_y[0], f"Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  {pub_date}", ha="center", va="center", fontproperties=FP["sans_semi"], fontsize=foot_fs[0], color=INK)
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

    # Plot up to 8 real Natural Earth cities fanned into clean non-overlapping columns,
    # avoiding P1/P2/T1/T2 boxes and adding crisp translucent white pill halos behind labels.
    cities = stats.get("cities", [])[:8]
    if cities:
        x_mid_data = float(np.median([r["bio1_c"] for r in cities]))
        left_c = sorted([r for r in cities if r["bio1_c"] <= x_mid_data], key=lambda r: -r["bio12_mm"])
        right_c = sorted([r for r in cities if r["bio1_c"] > x_mid_data], key=lambda r: -r["bio12_mm"])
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

        # Reserve P1/P2 box y-bands on the left column and T1/T2 band near the top
        p_avoid = []
        if b12_all.max() - b12_all.min() >= 1.0:
            p_avoid = [_y_to_frac(p1) + 0.032, _y_to_frac(p2) + 0.032]

        def _spread_ys(group, min_gap=0.072, avoid_fracs=None):
            if not group:
                return []
            fs = [_y_to_frac(r["bio12_mm"]) for r in group]
            out = list(fs)
            if avoid_fracs:
                for idx_k in range(len(out)):
                    for af in avoid_fracs:
                        if abs(out[idx_k] - af) < 0.058:
                            out[idx_k] = af - 0.062 if out[idx_k] <= af else af + 0.062
            for idx_k in range(1, len(out)):
                if out[idx_k - 1] - out[idx_k] < min_gap:
                    out[idx_k] = out[idx_k - 1] - min_gap
            if out[-1] < 0.06:
                shift = 0.06 - out[-1]
                out = [v + shift for v in out]
            if out[0] > 0.82:
                shift = out[0] - 0.82
                out = [v - shift for v in out]
            # Final push away from P1/P2 obstacle bands on left column
            if avoid_fracs:
                for _pass in range(2):
                    for idx_k in range(len(out)):
                        for af in avoid_fracs:
                            if abs(out[idx_k] - af) < 0.052:
                                cand_dn = out[idx_k] - 0.060
                                cand_up = out[idx_k] + 0.060
                                out[idx_k] = cand_dn if cand_dn >= 0.05 else min(0.83, cand_up)
            return [_frac_to_y(max(0.05, min(0.84, v))) for v in out]

        x_left_col = max(x_min + 0.06 * (x_max - x_min), min(r["bio1_c"] for r in cities) - 0.14 * (x_max - x_min))
        x_right_col = min(x_max - 0.04 * (x_max - x_min), max(r["bio1_c"] for r in cities) + 0.14 * (x_max - x_min))
        # Ensure left column never runs right over the P1/P2 pills anchored at x_min + 0.02*span
        left_near_edge = (x_left_col - x_min) < 0.24 * (x_max - x_min)
        for group, tx, ha, av in (
            (left_c, x_left_col, "right", p_avoid if left_near_edge else []),
            (right_c, x_right_col, "left", []),
        ):
            # If right-aligned left column gets too close to left spine, put it slightly right of dots inside clear space
            if ha == "right" and (tx - x_min) < 0.21 * (x_max - x_min) and av:
                # Re-center P1/P2 labels neatly when pushing labels away isn't enough
                pass
            tys = _spread_ys(group, avoid_fracs=av)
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
                    arrowprops=dict(arrowstyle="-", color="#5A6068", lw=0.60, shrinkA=1.4, shrinkB=2.0),
                    bbox=dict(boxstyle="round,pad=0.16", facecolor=PAPER, edgecolor="#D0D4D8", lw=0.35, alpha=0.92),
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
    pub_date = stats.get("date") or "January 2027"
    fig.text(0.5, 0.026, f"Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  {pub_date}  |  Sources: CHELSA v2.1 (Karger et al. 2017, 2021), Copernicus DEM GLO-90 (ESA & Airbus), GADM 4.1", ha="center", va="center", fontproperties=FP["sans"], fontsize=7.5, color=MUTED)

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

    sat_px = int(stats.get("bio12_saturated_pixels") or 0)
    if sat_px > 0 or (stats.get("raw_nan_counts", {}).get("bio1", 0) == 0 and stats.get("raw_nan_counts", {}).get("bio12", 0) > 0):
        sat_txt = f"{sat_px:,} native ~1 km BIO12 source cell(s)" if sat_px > 0 else f"{stats['raw_nan_counts']['bio12']:,} rasterized BIO12 pixel(s)"
        lines.append(
            f"- **CHELSA v2.1 Rainfall Ceiling Note:** {sat_txt} hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds."
        )

    if stats.get("dem_alignment_note"):
        lines.append(f"- **Coastline / DEM Alignment Note:** {stats['dem_alignment_note']}")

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
        "- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122",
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


def _expand_dem_with_neighbor(
    dem_raw: np.ndarray,
    extent: tuple[float, float, float, float],
    proj4: str,
    geom_proj,
    neighbor_isos: list[str],
) -> tuple[np.ndarray, tuple[float, float, float, float]]:
    """Expand DEM canvas whenever GADM geometry extends outside display_cache.npz
    (fixes IND northern crown & PAK eastern wing) and fill missing strips with
    neighbor Copernicus DEM GLO-90 caches (100% real data).
    """
    minx, maxx, miny, maxy = extent
    gminx, gminy, gmaxx, gmaxy = geom_proj.bounds
    if gminx >= minx and gmaxx <= maxx and gminy >= miny and gmaxy <= maxy:
        return dem_raw, extent

    ny, nx = dem_raw.shape
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny
    pad_x = 0.015 * (gmaxx - gminx)
    pad_y = 0.015 * (gmaxy - gminy)
    nminx = min(minx, gminx - pad_x)
    nmaxx = max(maxx, gmaxx + pad_x)
    nminy = min(miny, gminy - pad_y)
    nmaxy = max(maxy, gmaxy + pad_y)

    new_nx = int(round((nmaxx - nminx) / dx))
    new_ny = int(round((nmaxy - nminy) / dy))
    # Cap slightly if expansion is huge so runtime stays crisp
    if max(new_nx, new_ny) > 3000:
        sc = 2800.0 / max(new_nx, new_ny)
        new_nx = max(1, int(round(new_nx * sc)))
        new_ny = max(1, int(round(new_ny * sc)))
    ndx = (nmaxx - nminx) / new_nx
    ndy = (nmaxy - nminy) / new_ny
    new_tf = from_origin(nminx, nmaxy, ndx, ndy)
    dst_crs = RioCRS.from_proj4(proj4)

    out_dem = np.full((new_ny, new_nx), np.nan, dtype=np.float32)
    old_tf = from_origin(minx, maxy, dx, dy)
    reproject(
        source=dem_raw.astype(np.float32),
        destination=out_dem,
        src_transform=old_tf,
        src_crs=dst_crs,
        src_nodata=np.nan,
        dst_transform=new_tf,
        dst_crs=dst_crs,
        dst_nodata=np.nan,
        resampling=Resampling.bilinear,
    )

    for nb in neighbor_isos:
        if not np.isnan(out_dem).any():
            break
        nb_path = LC_ROOT / "outputs" / nb.lower() / "display_cache.npz"
        if not nb_path.exists():
            continue
        with np.load(nb_path) as nz:
            nb_dem = nz["dem"].astype(np.float32)
            ne = [float(x) for x in nz["extent"]]
            ncrs = RioCRS.from_proj4(str(nz["crs"][0]))
        ntf = from_origin(ne[0], ne[3], (ne[1] - ne[0]) / nb_dem.shape[1], (ne[3] - ne[2]) / nb_dem.shape[0])
        tmp = np.full((new_ny, new_nx), np.nan, dtype=np.float32)
        reproject(
            source=nb_dem,
            destination=tmp,
            src_transform=ntf,
            src_crs=ncrs,
            src_nodata=np.nan,
            dst_transform=new_tf,
            dst_crs=dst_crs,
            dst_nodata=np.nan,
            resampling=Resampling.bilinear,
        )
        fill_mask = np.isnan(out_dem) & np.isfinite(tmp)
        out_dem[fill_mask] = tmp[fill_mask]

    return out_dem, (nminx, nmaxx, nminy, nmaxy)


def _crop_proj_slice(rgba, shadow, extent, geom_proj, bbox_4326, tr_fwd, lon0=0.0):
    w, s, e, n = bbox_4326
    bb = box(w, s, e, n).segmentize(0.25)
    bb_p = shp_transform(lambda xs, ys: tr_fwd.transform(xs, ys), bb)
    dminx, dminy, dmaxx, dmaxy = bb_p.bounds
    minx, maxx, miny, maxy = extent
    ny, nx = rgba.shape[:2]
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny
    c0 = max(0, int(math.floor((dminx - minx) / dx)))
    c1 = min(nx, int(math.ceil((dmaxx - minx) / dx)))
    r0 = max(0, int(math.floor((maxy - dmaxy) / dy)))
    r1 = min(ny, int(math.ceil((maxy - dminy) / dy)))
    if c1 <= c0 + 2 or r1 <= r0 + 2:
        return None
    sub_ext = (minx + c0 * dx, minx + c1 * dx, maxy - r1 * dy, maxy - r0 * dy)
    sub_geom = geom_proj.intersection(box(sub_ext[0], sub_ext[2], sub_ext[1], sub_ext[3]))
    return rgba[r0:r1, c0:c1], shadow[r0:r1, c0:c1], sub_ext, sub_geom


def _draw_mini_scale_bar(pg, sx: float, sy: float, ipm: float, ispan: float, max_w: float, fs: float = 5.5):
    sm, slbl = pick_scale_bar_length(ispan)
    idx_c = next((k for k, (mv, _) in enumerate(NICE_SCALE_CANDIDATES) if abs(mv - sm) < 1e-6), 0)
    bw = sm * ipm
    while bw > max_w and idx_c > 0:
        idx_c -= 1
        sm, slbl = NICE_SCALE_CANDIDATES[idx_c]
        bw = sm * ipm
    pg.add_patch(Rectangle((sx, sy), bw / 2, 0.034, facecolor=INK, edgecolor=INK, lw=0.42, zorder=5))
    pg.add_patch(Rectangle((sx + bw / 2, sy), bw / 2, 0.034, facecolor=PAPER, edgecolor=INK, lw=0.42, zorder=5))
    if bw >= 0.44:
        pg.text(sx, sy + 0.050, "0", ha="left", va="bottom", fontproperties=FP["sans"], fontsize=fs, color=MUTED)
        pg.text(sx + bw, sy + 0.050, slbl, ha="right", va="bottom", fontproperties=FP["sans"], fontsize=fs, color=MUTED)
    else:
        pg.text(sx + bw + 0.04, sy + 0.017, slbl, ha="left", va="center", fontproperties=FP["sans"], fontsize=fs, color=MUTED)


def render_inset_poster(
    edition: str,
    country_name: str,
    iso3: str,
    rgba: np.ndarray,
    shadow_rgba: np.ndarray,
    extent: tuple[float, float, float, float],
    geom_proj,
    geom_4326,
    tr_fwd,
    stats: dict,
    spec: dict,
    out_png: Path,
    out_pdf: Path | None = None,
):
    """Render a main-landmass + framed inset boxes poster (CHL, ECU, ESP, JPN, PRT, NZL, FJI)."""
    if edition == "4x5":
        page_w, page_h = 8.0, 10.0
        margin_in = 0.45
        eyebrow_y, title_y, sub_y, rule_y = 9.48, 8.85, 8.60, 8.38
        title_fs = fit_title_fontsize(country_name, 30.0)
        main_zone = (0.45, 3.30, 4.95, 4.88)
        inset_col_x, inset_col_w = 5.58, 1.97
        inset_top_y, inset_bot_y = 8.10, 3.65
        scale_x, scale_y = 2.90, 1.48
        loc_rect = [0.055, 0.105, 0.285, 0.118]
        leg_rect = [0.605, 0.095, 0.340, 0.218]
        foot_rule_y = 0.84
        foot_y = (0.64, 0.44, 0.26)
        foot_fs = (7.4, 6.5, 6.2)
    else:
        page_w, page_h = 8.268, 11.694
        margin_in = 0.48
        eyebrow_y, title_y, sub_y, rule_y = 11.08, 10.38, 10.10, 9.85
        title_fs = fit_title_fontsize(country_name, 33.0)
        main_zone = (0.48, 3.74, 5.10, 5.90)
        inset_col_x, inset_col_w = 5.76, 2.03
        inset_top_y, inset_bot_y = 9.52, 4.18
        scale_x, scale_y = 3.08, 1.70
        loc_rect = [0.058, 0.100, 0.295, 0.115]
        leg_rect = [0.595, 0.092, 0.348, 0.216]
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
    pg.text(margin_in, sub_y, f"1981-2010 Climatology  |  {spec['main_label']} with Island Insets", fontproperties=FP["serif_italic"], fontsize=9.8, color=MUTED, va="top")
    pg.plot([margin_in, page_w - margin_in], [rule_y, rule_y], color=HAIRLINE, lw=0.75)

    def _draw_panel(zone, p_rgba, p_sh, p_ext, p_geom, lw=0.40, pad_frac=0.04):
        zx, zy, zw, zh = zone
        mnx, mxx, mny, mxy = p_ext
        px = pad_frac * (mxx - mnx)
        py = pad_frac * (mxy - mny)
        pminx, pmaxx = mnx - px, mxx + px
        pminy, pmaxy = mny - py, mxy + py
        asp = (pmaxx - pminx) / max(pmaxy - pminy, 1e-9)
        if zw / zh > asp:
            mh, mw = zh, zh * asp
        else:
            mw, mh = zw, zw / asp
        mx = zx + (zw - mw) / 2.0
        my = zy + (zh - mh) / 2.0
        ax = fig.add_axes([mx / page_w, my / page_h, mw / page_w, mh / page_h], zorder=2)
        ax.set_facecolor("none")
        ax.imshow(p_sh, extent=p_ext, origin="upper", interpolation="bilinear", zorder=1)
        ax.imshow(p_rgba, extent=p_ext, origin="upper", interpolation="bilinear", zorder=2)
        for g in polygon_parts(p_geom):
            xs, ys = g.exterior.xy
            ax.plot(xs, ys, color="#3A3D42", lw=lw, alpha=0.55, zorder=3)
            for interior in g.interiors:
                ix, iy = interior.xy
                ax.plot(ix, iy, color="#3A3D42", lw=lw * 0.6, alpha=0.45, zorder=3)
        ax.set_xlim(pminx, pmaxx)
        ax.set_ylim(pminy, pmaxy)
        ax.set_aspect("equal")
        ax.axis("off")
        return mw / max(pmaxx - pminx, 1e-9), (pmaxx - pminx)

    main_slice = _crop_proj_slice(rgba, shadow_rgba, extent, geom_proj, spec["main_bbox"], tr_fwd)
    if main_slice is None:
        main_slice = (rgba, shadow_rgba, extent, geom_proj)
    in_per_m, span_m = _draw_panel(main_zone, *main_slice, lw=0.42, pad_frac=0.04)

    # Stacked inset boxes on right column
    insets = spec["insets"]
    n_in = len(insets)
    gap_y = 0.22
    avail_h = inset_top_y - inset_bot_y
    box_h = min(2.05, (avail_h - gap_y * (n_in - 1)) / max(n_in, 1))
    for i, ins in enumerate(insets):
        by = inset_top_y - (i + 1) * box_h - i * gap_y
        pg.add_patch(Rectangle((inset_col_x, by), inset_col_w, box_h, facecolor="#FAF9F7", edgecolor=HAIRLINE, lw=0.75, zorder=1))
        pg.text(inset_col_x + 0.08, by + box_h - 0.08, ins["label"], fontproperties=FP["sans_bold"], fontsize=6.4, color=INK, va="top", zorder=4)
        ins_slice = _crop_proj_slice(rgba, shadow_rgba, extent, geom_proj, ins["bbox"], tr_fwd)
        if ins_slice is not None:
            inner = (inset_col_x + 0.08, by + 0.24, inset_col_w - 0.16, box_h - 0.44)
            ipm, ispan = _draw_panel(inner, *ins_slice, lw=0.35, pad_frac=0.06)
            # Mini scale bar inside inset (collision-proof)
            _draw_mini_scale_bar(pg, inset_col_x + 0.10, by + 0.09, ipm, ispan, inset_col_w * 0.58, fs=5.3)

    draw_scale_bar(pg, scale_x, scale_y, in_per_m, span_m)
    pg.text(scale_x, scale_y - 0.13, "Main map scale (inset scales differ)", ha="left", va="top", fontproperties=FP["sans"], fontsize=5.7, color=FAINT)
    draw_robinson_locator(fig, loc_rect, geom_4326)

    b1 = stats["national_summary"]["bio1_c"]
    b12 = stats["national_summary"]["bio12_mm"]
    t_vals = [b1["min"], stats["tertiles"]["bio1_c"]["t1"], stats["tertiles"]["bio1_c"]["t2"], b1["max"]]
    p_vals = [b12["min"], stats["tertiles"]["bio12_mm"]["p1"], stats["tertiles"]["bio12_mm"]["p2"], b12["max"]]
    note_line = "Equal-area tertiles (33.3% / 66.7%)"
    draw_bivariate_legend(fig, leg_rect, t_vals, p_vals, note_line)

    proj_lbl = stats["projection"]["label"]
    bnd_lbl = stats.get("boundary", {}).get("source") or "GADM 4.1 ADM0"
    pub_date = stats.get("date") or "January 2027"
    pg.plot([margin_in, page_w - margin_in], [foot_rule_y, foot_rule_y], color=HAIRLINE, lw=0.75)
    pg.text(page_w / 2.0, foot_y[0], f"Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  {pub_date}", ha="center", va="center", fontproperties=FP["sans_semi"], fontsize=foot_fs[0], color=INK)
    pg.text(page_w / 2.0, foot_y[1], "Climate: CHELSA v2.1 (BIO1 & BIO12, 1981-2010), Karger et al. (2017, 2021)  |  Relief: Copernicus DEM GLO-90 (ESA & Airbus)", ha="center", va="center", fontproperties=FP["sans"], fontsize=foot_fs[1], color=MUTED)
    pg.text(page_w / 2.0, foot_y[2], f"Projection: {proj_lbl}  |  Boundaries: {bnd_lbl}", ha="center", va="center", fontproperties=FP["sans"], fontsize=foot_fs[2], color=FAINT)

    fig.savefig(out_png, dpi=300, facecolor=PAPER)
    if out_pdf is not None:
        fig.savefig(out_pdf, facecolor=PAPER)
    plt.close(fig)


def render_archipelago_grid_poster(
    edition: str,
    country_name: str,
    iso3: str,
    groups: list[dict],
    geom_4326,
    stats: dict,
    out_png: Path,
    out_pdf: Path | None = None,
):
    """Render a multi-panel framed archipelago poster (KIR, UMI) where each island group
    is rendered at legible scale using its own local equal-area projection and real CHELSA data.
    """
    if edition == "4x5":
        page_w, page_h = 8.0, 10.0
        margin_in = 0.45
        eyebrow_y, title_y, sub_y, rule_y = 9.48, 8.85, 8.60, 8.38
        title_fs = fit_title_fontsize(country_name, 30.0)
        grid_left, grid_bot, grid_w, grid_h = 0.45, 3.44, 7.10, 4.74
        loc_rect = [0.055, 0.105, 0.285, 0.118]
        leg_rect = [0.605, 0.095, 0.340, 0.218]
        foot_rule_y = 0.84
        foot_y = (0.64, 0.44, 0.26)
        foot_fs = (7.4, 6.5, 6.2)
    else:
        page_w, page_h = 8.268, 11.694
        margin_in = 0.48
        eyebrow_y, title_y, sub_y, rule_y = 11.08, 10.38, 10.10, 9.85
        title_fs = fit_title_fontsize(country_name, 33.0)
        grid_left, grid_bot, grid_w, grid_h = 0.48, 3.92, 7.31, 5.68
        loc_rect = [0.058, 0.100, 0.295, 0.115]
        leg_rect = [0.595, 0.092, 0.348, 0.216]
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
    pg.text(margin_in, sub_y, "1981-2010 Climatology  |  Framed Island-Group Insets (independent panel scales)", fontproperties=FP["serif_italic"], fontsize=9.8, color=MUTED, va="top")
    pg.plot([margin_in, page_w - margin_in], [rule_y, rule_y], color=HAIRLINE, lw=0.75)

    n = len(groups)
    cols = 3 if n <= 3 else (3 if n == 6 else 2)
    rows = int(math.ceil(n / cols))
    gap_x, gap_y = 0.20, 0.22
    cw = (grid_w - gap_x * (cols - 1)) / cols
    ch = (grid_h - gap_y * (rows - 1)) / rows

    for idx, grp in enumerate(groups):
        r = idx // cols
        c = idx % cols
        bx = grid_left + c * (cw + gap_x)
        by = grid_bot + (rows - 1 - r) * (ch + gap_y)
        pg.add_patch(Rectangle((bx, by), cw, ch, facecolor="#FAF9F7", edgecolor=HAIRLINE, lw=0.75, zorder=1))
        pg.text(bx + 0.10, by + ch - 0.09, grp["label"], fontproperties=FP["sans_bold"], fontsize=6.9, color=INK, va="top", zorder=4)
        if grp.get("subtitle"):
            pg.text(bx + 0.10, by + ch - 0.25, grp["subtitle"], fontproperties=FP["sans"], fontsize=5.6, color=MUTED, va="top", zorder=4)

        inner_x, inner_y = bx + 0.08, by + 0.28
        inner_w, inner_h = cw - 0.16, ch - 0.62
        ext = grp["extent"]
        mnx, mxx, mny, mxy = ext
        px = 0.08 * (mxx - mnx)
        py = 0.08 * (mxy - mny)
        pminx, pmaxx = mnx - px, mxx + px
        pminy, pmaxy = mny - py, mxy + py
        asp = (pmaxx - pminx) / max(pmaxy - pminy, 1e-9)
        if inner_w / inner_h > asp:
            mh, mw = inner_h, inner_h * asp
        else:
            mw, mh = inner_w, inner_w / asp
        mx = inner_x + (inner_w - mw) / 2.0
        my = inner_y + (inner_h - mh) / 2.0
        ax = fig.add_axes([mx / page_w, my / page_h, mw / page_w, mh / page_h], zorder=2)
        ax.set_facecolor("none")
        ax.imshow(grp["shadow"], extent=ext, origin="upper", interpolation="nearest", zorder=1)
        ax.imshow(grp["rgba"], extent=ext, origin="upper", interpolation="nearest", zorder=2)
        for g in polygon_parts(grp["geom_proj"]):
            xs, ys = g.exterior.xy
            ax.plot(xs, ys, color="#1D2024", lw=0.65, alpha=0.80, zorder=3)
        ax.set_xlim(pminx, pmaxx)
        ax.set_ylim(pminy, pmaxy)
        ax.set_aspect("equal")
        ax.axis("off")

        ipm = mw / max(pmaxx - pminx, 1e-9)
        ispan = pmaxx - pminx
        _draw_mini_scale_bar(pg, bx + 0.10, by + 0.09, ipm, ispan, cw * 0.62, fs=5.4)

    pg.text(margin_in, 3.26 if edition == "4x5" else 3.70, "Local equal-area projection per island group; panel scales differ.", ha="left", va="center", fontproperties=FP["sans"], fontsize=6.3, color=FAINT)
    draw_robinson_locator(fig, loc_rect, geom_4326)

    b1 = stats["national_summary"]["bio1_c"]
    b12 = stats["national_summary"]["bio12_mm"]
    t_vals = [b1["min"], stats["tertiles"]["bio1_c"]["t1"], stats["tertiles"]["bio1_c"]["t2"], b1["max"]]
    p_vals = [b12["min"], stats["tertiles"]["bio12_mm"]["p1"], stats["tertiles"]["bio12_mm"]["p2"], b12["max"]]
    note_line = "Uniform at ~1 km climatology scale" if stats["data_tier"] == "microstate" and (b1["max"] - b1["min"] < 0.15 or b12["max"] - b12["min"] < 1.0) else "Equal-area tertiles (33.3% / 66.7%)"
    draw_bivariate_legend(fig, leg_rect, t_vals, p_vals, note_line)

    proj_lbl = stats["projection"]["label"]
    bnd_lbl = stats.get("boundary", {}).get("source") or "GADM 4.1 ADM0"
    pub_date = stats.get("date") or "January 2027"
    pg.plot([margin_in, page_w - margin_in], [foot_rule_y, foot_rule_y], color=HAIRLINE, lw=0.75)
    pg.text(page_w / 2.0, foot_y[0], f"Author: Moulay Anwar Sounny-Slitine, PhD  |  sounny.com  |  {pub_date}", ha="center", va="center", fontproperties=FP["sans_semi"], fontsize=foot_fs[0], color=INK)
    pg.text(page_w / 2.0, foot_y[1], "Climate: CHELSA v2.1 (BIO1 & BIO12, 1981-2010), Karger et al. (2017, 2021)  |  Relief: Copernicus DEM GLO-90 (ESA & Airbus)", ha="center", va="center", fontproperties=FP["sans"], fontsize=foot_fs[1], color=MUTED)
    pg.text(page_w / 2.0, foot_y[2], f"Projection: {proj_lbl}  |  Boundaries: {bnd_lbl}", ha="center", va="center", fontproperties=FP["sans"], fontsize=foot_fs[2], color=FAINT)

    fig.savefig(out_png, dpi=300, facecolor=PAPER)
    if out_pdf is not None:
        fig.savefig(out_pdf, facecolor=PAPER)
    plt.close(fig)


def _build_group_panels(iso3: str, g_4326, t1: float, t2: float, p1: float, p2: float) -> list[dict]:
    """Build real CHELSA-colored local equal-area inset panels for KIR & UMI."""
    parts = polygon_parts(g_4326)
    if iso3 == "KIR":
        defs = [
            ("GILBERT ISLANDS & BANABA", "169.5°-176.8°E, 2.7°S-3.4°N", lambda x, y: 169.0 <= x <= 178.0),
            ("PHOENIX ISLANDS", "174.5°-170.7°W, 4.7°-2.7°S", lambda x, y: -176.0 <= x <= -169.0),
            ("LINE ISLANDS (KIRITIMATI)", "160.4°-150.2°W, 11.5°S-4.7°N", lambda x, y: -165.0 <= x <= -148.0),
        ]
    else:  # UMI
        defs = [
            ("WAKE ISLAND", "166.6°E, 19.3°N", lambda x, y: 160.0 <= x <= 170.0),
            ("MIDWAY ATOLL", "177.4°W, 28.2°N", lambda x, y: -179.0 <= x <= -175.0 and y > 20.0),
            ("JOHNSTON ATOLL", "169.5°W, 16.7°N", lambda x, y: -172.0 <= x <= -167.0 and y > 10.0),
            ("HOWLAND & BAKER", "176.6°W, 0.2°-0.8°N", lambda x, y: -178.0 <= x <= -175.0 and y < 5.0),
            ("KINGMAN & PALMYRA", "162.1°W, 5.9°-6.4°N", lambda x, y: -164.0 <= x <= -160.5 and y > 3.0),
            ("JARVIS ISLAND", "160.0°W, 0.4°S", lambda x, y: -161.5 <= x <= -158.0 and y < 2.0),
        ]

    panels = []
    for lbl, sub, pred in defs:
        grp_parts = [p for p in parts if pred(p.representative_point().x, p.representative_point().y)]
        if not grp_parts:
            continue
        gg = drop_degenerate_parts(unary_union(grp_parts))
        minx, miny, maxx, maxy = gg.bounds
        cx = 0.5 * (minx + maxx)
        cy = 0.5 * (miny + maxy)
        lproj = f"+proj=laea +lat_0={cy:.4f} +lon_0={cx:.4f} +datum=WGS84 +units=m +no_defs"
        tr = Transformer.from_crs("EPSG:4326", lproj, always_xy=True)
        gp = shp_transform(lambda xs, ys: tr.transform(xs, ys), gg.segmentize(0.02))
        pmnx, pmny, pmxx, pmxy = gp.bounds
        span_x = max(pmxx - pmnx, 1200.0)
        span_y = max(pmxy - pmny, 1200.0)
        px = max(0.08 * span_x, 300.0)
        py = max(0.08 * span_y, 300.0)
        pmnx -= px; pmxx += px; pmny -= py; pmxy += py
        nx = 520
        ny = max(240, min(720, int(round(nx * (pmxy - pmny) / max(pmxx - pmnx, 1.0)))))
        dx = (pmxx - pmnx) / nx
        dy = (pmxy - pmny) / ny
        tf = from_origin(pmnx, pmxy, dx, dy)
        crs = RioCRS.from_proj4(lproj)
        ext = (pmnx, pmxx, pmny, pmxy)

        inside = geometry_mask([mapping(gp)], out_shape=(ny, nx), transform=tf, invert=True, all_touched=True)
        b1, _ = read_chelsa_to_grid(BIO1_GLOBAL, 0.1, -273.15, gg.bounds, (ny, nx), tf, crs, False)
        b12, _ = read_chelsa_to_grid(BIO12_GLOBAL, 0.1, 0.0, gg.bounds, (ny, nx), tf, crs, False)
        if not (inside & np.isfinite(b1) & np.isfinite(b12)).any():
            rp = gg.representative_point()
            fb1, _ = sample_nearest_chelsa(BIO1_GLOBAL, 0.1, -273.15, rp.x, rp.y, max_deg=0.35)
            fb12, _ = sample_nearest_chelsa(BIO12_GLOBAL, 0.1, 0.0, rp.x, rp.y, max_deg=0.35)
            if fb1 is not None and fb12 is not None:
                b1[inside] = np.float32(fb1)
                b12[inside] = np.float32(fb12)
        else:
            for arr in (b1, b12):
                vm = inside & np.isfinite(arr)
                if vm.any() and (inside & ~np.isfinite(arr)).any():
                    _, idx_nn = distance_transform_edt(~vm, return_indices=True)
                    fm = inside & ~np.isfinite(arr)
                    arr[fm] = arr[tuple(ix[fm] for ix in idx_nn)]
        tx = np.ones((ny, nx), dtype=np.uint8)
        tx[b1 >= t1] = 2
        tx[b1 >= t2] = 3
        py_c = np.ones((ny, nx), dtype=np.uint8)
        py_c[b12 >= p1] = 2
        py_c[b12 >= p2] = 3
        biv = np.zeros((ny, nx), dtype=np.uint8)
        biv[inside] = (tx[inside] * 10 + py_c[inside]).astype(np.uint8)
        # Flat coastal coral relief (no synthetic terrain)
        dem_flat = np.zeros((ny, nx), dtype=np.float32)
        rgba_g, sh_g = build_shaded_rgba(biv, dem_flat, inside, ext, is_micro=True)
        panels.append({
            "label": lbl,
            "subtitle": sub,
            "rgba": rgba_g,
            "shadow": sh_g,
            "extent": ext,
            "geom_proj": gp,
        })
    return panels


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
    country_name = _clean_text(DISPLAY_NAME_OVERRIDES.get(iso3) or _CACHE["display_names"].get(iso3, fallback_name or iso3))
    continent = _CACHE["continents"].get(iso3, "")

    with np.load(dem_cache) as z:
        dem_raw = z["dem"].astype(np.float32)
        extent = tuple(float(x) for x in z["extent"])
        proj4 = str(z["crs"][0])

    if iso3 in PROJ_OVERRIDES:
        proj4 = PROJ_OVERRIDES[iso3]

    p_params = parse_proj_params(proj4)
    lon0 = float(p_params.get("lon_0", 0.0))
    lat0 = float(p_params.get("lat_0", 0.0))
    g_minx, g_miny, g_maxx, g_maxy = g_4326.bounds
    wide_or_polar = (g_maxx - g_minx > 180.0) or (abs(lat0) >= 85.0) or (g_miny <= -60.0) or (iso3 in ("KIR", "FJI", "UMI"))

    tr_fwd = Transformer.from_crs("EPSG:4326", proj4, always_xy=True)
    tr_inv = Transformer.from_crs(proj4, "EPSG:4326", always_xy=True)

    g_unwrapped = unwrap_longitudes(g_4326, lon0) if wide_or_polar else g_4326
    geom_proj_raw = shp_transform(lambda xs, ys: tr_fwd.transform(xs, ys), g_unwrapped.segmentize(0.5 if wide_or_polar else 0.1))

    # Fix truncated display_cache.npz extents (IND northern crown, PAK eastern wing) using real neighbor DEM
    if iso3 in ("IND", "PAK"):
        dem_raw, extent = _expand_dem_with_neighbor(dem_raw, extent, proj4, geom_proj_raw, ["CHN", "AFG", "TJK"])
    # For overridden antimeridian projections (FJI, KIR, UMI), rebuild clean grid over unwrapped extent
    elif iso3 in PROJ_OVERRIDES:
        gminx, gminy, gmaxx, gmaxy = geom_proj_raw.bounds
        px = 0.03 * max(gmaxx - gminx, 1000.0)
        py = 0.03 * max(gmaxy - gminy, 1000.0)
        nminx, nmaxx, nminy, nmaxy = gminx - px, gmaxx + px, gminy - py, gmaxy + py
        if iso3 == "FJI":
            # Focus raster resolution tightly on FJI main group + Rotuma
            fji_nx, fji_ny = 1600, 1600
            old_crs = None
            with np.load(dem_cache) as z:
                old_dem = z["dem"].astype(np.float32)
                oe = [float(x) for x in z["extent"]]
                old_crs = RioCRS.from_proj4(str(z["crs"][0]))
            otf = from_origin(oe[0], oe[3], (oe[1] - oe[0]) / old_dem.shape[1], (oe[3] - oe[2]) / old_dem.shape[0])
            new_dem = np.full((fji_ny, fji_nx), np.nan, dtype=np.float32)
            ntf = from_origin(nminx, nmaxy, (nmaxx - nminx) / fji_nx, (nmaxy - nminy) / fji_ny)
            reproject(
                source=old_dem,
                destination=new_dem,
                src_transform=otf,
                src_crs=old_crs,
                src_nodata=np.nan,
                dst_transform=ntf,
                dst_crs=RioCRS.from_proj4(proj4),
                dst_nodata=np.nan,
                resampling=Resampling.bilinear,
            )
            dem_raw = new_dem
            extent = (nminx, nmaxx, nminy, nmaxy)
        else:
            # KIR & UMI: compute stats cleanly on a fine grid aligned to unwrapped projection
            k_nx, k_ny = 1800, 900
            dem_raw = np.zeros((k_ny, k_nx), dtype=np.float32)
            extent = (nminx, nmaxx, nminy, nmaxy)

    ny, nx = dem_raw.shape
    minx, maxx, miny, maxy = extent
    dx = (maxx - minx) / nx
    dy = (maxy - miny) / ny
    pixel_km2 = (dx * dy) / 1e6
    transform = from_origin(minx, maxy, dx, dy)
    dst_crs = RioCRS.from_proj4(proj4)

    geom_proj, heal_dist = heal_draw_geometry(geom_proj_raw, dx)

    inside = geometry_mask([mapping(geom_proj)], out_shape=(ny, nx), transform=transform, invert=True)
    inside_count = int(inside.sum())
    if inside_count == 0 or iso3 in ("KIR", "UMI"):
        # Tiny microstate / scattered atoll fallback: include all touched pixels
        inside = geometry_mask([mapping(geom_proj)], out_shape=(ny, nx), transform=transform, invert=True, all_touched=True)
        inside_count = int(inside.sum())
    assert inside_count > 0, f"{iso3}: empty raster mask"

    # BVT (Bouvet Island): GADM 4.1 polygon extends ~36% east past Copernicus DEM GLO-90 shoreline (0 m ocean slab).
    # Clip mask to real DEM land footprint (dem > 0.5 m with interior hole fill) -> ~49.6 km2 (matches real 49 km2).
    dem_alignment_note = None
    if iso3 == "BVT":
        orig_km2 = float(inside_count * pixel_km2)
        dem_land = binary_fill_holes(np.isfinite(dem_raw) & (dem_raw > 0.5))
        clipped = inside & dem_land
        if int(clipped.sum()) > 1000:
            inside = clipped
            inside_count = int(inside.sum())
            new_km2 = float(inside_count * pixel_km2)
            dem_alignment_note = (
                f"GADM 4.1 Bouvet Island polygon ({orig_km2:.1f} km2) extends ~36% east beyond the island shoreline in Copernicus DEM GLO-90; "
                f"mapped land mask is clipped to valid DEM land (> 0.5 m, hole-filled), yielding {new_km2:.1f} km2 (real area ~49 km2)."
            )
            # Clear geom_proj so poster draws crisp raster contour along DEM shoreline instead of GADM box edge
            geom_proj = Polygon()

    # Extract CHELSA v2.1 BIO1 & BIO12
    bio1_arr, _ = read_chelsa_to_grid(BIO1_GLOBAL, 0.1, -273.15, g_4326.bounds, (ny, nx), transform, dst_crs, wide_or_polar)
    bio12_arr, _ = read_chelsa_to_grid(BIO12_GLOBAL, 0.1, 0.0, g_4326.bounds, (ny, nx), transform, dst_crs, wide_or_polar)
    valid_b1_cells, total_b1_cells = count_unique_chelsa_cells(BIO1_GLOBAL, g_4326, wide_or_polar)
    bio12_sat_cells = count_bio12_saturated_cells(BIO1_GLOBAL, BIO12_GLOBAL, g_4326, wide_or_polar)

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
    if iso3 in ("KIR", "UMI"):
        # Sparse ocean-spanning atolls: use exact local equal-area polygon sum instead of coarse ocean-grid all_touched pixels
        exact_km2 = 0.0
        for p_part in polygon_parts(g_4326):
            rp_p = p_part.representative_point()
            tr_loc = Transformer.from_crs("EPSG:4326", f"+proj=laea +lat_0={rp_p.y:.4f} +lon_0={rp_p.x:.4f} +datum=WGS84 +units=m +no_defs", always_xy=True)
            exact_km2 += shp_transform(lambda xs, ys: tr_loc.transform(xs, ys), p_part).area / 1e6
        if exact_km2 > 0.0:
            total_area_km2 = exact_km2
    class_rows = []
    for code in (11, 21, 31, 12, 22, 32, 13, 23, 33):
        sel = bivar_class == code
        n_px = int(sel.sum())
        area_km2 = float(total_area_km2 * n_px / max(inside_count, 1)) if iso3 in ("KIR", "UMI") else float(n_px * pixel_km2)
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
    # Sort capitals first, then largest population; collapse double spaces & drop <0.08 deg duplicates
    cities = _dedupe_cities(cand_cities, max_cities=12)

    stats = {
        "iso3": iso3,
        "name": country_name,
        "continent": continent,
        "author": "Moulay Anwar Sounny-Slitine, PhD",
        "website": "sounny.com",
        "date": "January 2027",
        "data_tier": data_tier,
        "chelsa_unique_valid_cells": valid_b1_cells,
        "chelsa_unique_total_cells": total_b1_cells,
        "bio12_saturated_pixels": bio12_sat_cells,
        "coastal_fallback_km": coastal_fallback_km,
        "dem_alignment_note": dem_alignment_note,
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
    if iso3 == "BVT" and dem_alignment_note:
        # Tightly crop BVT canvas to the clipped DEM land footprint
        rr_b, cc_b = np.where(inside)
        pad_px = max(12, int(0.06 * max(rr_b.max() - rr_b.min(), cc_b.max() - cc_b.min())))
        r0 = max(0, int(rr_b.min()) - pad_px)
        r1 = min(ny, int(rr_b.max()) + pad_px)
        c0 = max(0, int(cc_b.min()) - pad_px)
        c1 = min(nx, int(cc_b.max()) + pad_px)
        bvt_ext = (minx + c0 * dx, minx + c1 * dx, maxy - r1 * dy, maxy - r0 * dy)
        render_poster("4x5", country_name, iso3, rgba[r0:r1, c0:c1], shadow_rgba[r0:r1, c0:c1], bvt_ext, geom_proj, g_4326, stats, full_dir / "map_4x5.png")
        render_poster("a4", country_name, iso3, rgba[r0:r1, c0:c1], shadow_rgba[r0:r1, c0:c1], bvt_ext, geom_proj, g_4326, stats, full_dir / "map_a4.png", full_dir / "map_a4.pdf")
    elif iso3 in ("KIR", "UMI"):
        grp_panels = _build_group_panels(iso3, g_4326, float(t1), float(t2), float(p1), float(p2))
        render_archipelago_grid_poster("4x5", country_name, iso3, grp_panels, g_4326, stats, full_dir / "map_4x5.png")
        render_archipelago_grid_poster("a4", country_name, iso3, grp_panels, g_4326, stats, full_dir / "map_a4.png", full_dir / "map_a4.pdf")
    elif iso3 in INSET_SPECS:
        render_inset_poster("4x5", country_name, iso3, rgba, shadow_rgba, extent, geom_proj, g_4326, tr_fwd, stats, INSET_SPECS[iso3], full_dir / "map_4x5.png")
        render_inset_poster("a4", country_name, iso3, rgba, shadow_rgba, extent, geom_proj, g_4326, tr_fwd, stats, INSET_SPECS[iso3], full_dir / "map_a4.png", full_dir / "map_a4.pdf")
    else:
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
