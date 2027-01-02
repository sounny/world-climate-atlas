#!/usr/bin/env python3
"""
Colorblind-safe 3x3 bivariate palette utilities with exact Machado (2009)
color vision deficiency (CVD) simulation and CIELAB Delta E76 verification.
"""

from __future__ import annotations

import numpy as np

# Default Blue-Neutral-Orange/Plum 3x3 bivariate palette (no red-green axis).
# Keys are 10*T_tertile + P_tertile where T=1..3 (cool->hot), P=1..3 (dry->wet).
DEFAULT_PALETTE = {
    11: "#E4E1DB",  # Cool & Dry (warm stone, distinct from pure white paper)
    21: "#F2B980",  # Moderate & Dry (light apricot)
    31: "#D95F02",  # Hot & Dry (vivid burnt orange)
    12: "#8AB8D8",  # Cool & Moderate (sky cerulean)
    22: "#9E93A6",  # Moderate & Moderate (muted lavender grey)
    32: "#994D32",  # Hot & Moderate (rust terracotta)
    13: "#1C6BA0",  # Cool & Wet (deep cerulean blue)
    23: "#2E4A6E",  # Moderate & Wet (slate navy)
    33: "#2E1E36",  # Hot & Wet (deep plum)
}

CLASS_ORDER = [11, 21, 31, 12, 22, 32, 13, 23, 33]

# Machado, Oliveira & Fernandes (2009) severity=1.0 simulation matrices (linear RGB)
MACHADO_MATRICES = {
    "normal": np.eye(3, dtype=np.float64),
    "deuteranopia": np.array(
        [
            [0.367322, 0.860646, -0.227968],
            [0.280085, 0.672501, 0.047413],
            [-0.011820, 0.042940, 0.968881],
        ],
        dtype=np.float64,
    ),
    "protanopia": np.array(
        [
            [0.152286, 1.052583, -0.204868],
            [0.114503, 0.786281, 0.099216],
            [-0.003882, -0.048116, 1.051998],
        ],
        dtype=np.float64,
    ),
    "tritanopia": np.array(
        [
            [1.255528, -0.076749, -0.178779],
            [-0.078411, 0.930809, 0.147602],
            [0.004733, 0.691367, 0.303900],
        ],
        dtype=np.float64,
    ),
}


def hex_to_rgb01(hex_color: str) -> np.ndarray:
    h = hex_color.lstrip("#")
    return np.array([int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)], dtype=np.float64)


def rgb01_to_hex(rgb: np.ndarray) -> str:
    c = np.clip(np.round(rgb * 255.0), 0, 255).astype(int)
    return f"#{c[0]:02X}{c[1]:02X}{c[2]:02X}"


def srgb_to_linear(rgb: np.ndarray) -> np.ndarray:
    return np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)


def linear_to_srgb(lin: np.ndarray) -> np.ndarray:
    lin_c = np.clip(lin, 0.0, 1.0)
    return np.where(lin_c <= 0.0031308, lin_c * 12.92, 1.055 * (lin_c ** (1.0 / 2.4)) - 0.055)


def simulate_cvd_rgb(rgb01: np.ndarray, cvd_type: str) -> np.ndarray:
    """Apply Machado (2009) CVD transform to an sRGB array of shape (..., 3)."""
    if cvd_type == "normal":
        return np.clip(rgb01, 0.0, 1.0)
    mat = MACHADO_MATRICES[cvd_type]
    lin = srgb_to_linear(np.clip(rgb01, 0.0, 1.0))
    sim_lin = lin @ mat.T
    return np.clip(linear_to_srgb(sim_lin), 0.0, 1.0)


def linear_rgb_to_lab(lin: np.ndarray) -> np.ndarray:
    """Convert linear sRGB (D65) to CIELAB."""
    m = np.array(
        [
            [0.4124564, 0.3575761, 0.1804375],
            [0.2126729, 0.7151522, 0.0721750],
            [0.0193339, 0.1191920, 0.9503041],
        ],
        dtype=np.float64,
    )
    xyz = lin @ m.T
    xn, yn, zn = 0.95047, 1.00000, 1.08883
    x = xyz[..., 0] / xn
    y = xyz[..., 1] / yn
    z = xyz[..., 2] / zn

    delta = 6.0 / 29.0
    d3 = delta ** 3

    def f(t):
        return np.where(t > d3, np.cbrt(t), t / (3.0 * delta * delta) + 4.0 / 29.0)

    fx, fy, fz = f(x), f(y), f(z)
    L = 116.0 * fy - 16.0
    a = 500.0 * (fx - fy)
    b = 200.0 * (fy - fz)
    return np.stack([L, a, b], axis=-1)


def srgb_to_lab(rgb01: np.ndarray) -> np.ndarray:
    return linear_rgb_to_lab(srgb_to_linear(np.clip(rgb01, 0.0, 1.0)))


def relative_luminance(hex_color: str) -> float:
    lin = srgb_to_linear(hex_to_rgb01(hex_color))
    return float(0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2])


def text_color_for(hex_color: str) -> str:
    """Return crisp high-contrast label color for a palette swatch."""
    h = hex_color.upper()
    if h == "#9E93A6":
        return "#1D2024"
    if h == "#D95F02":
        return "#000000"
    lum = relative_luminance(hex_color)
    return "#1F2328" if lum > 0.30 else "#FFFFFF"


def evaluate_palette(palette: dict[int, str]) -> dict:
    """Compute all 36 pairwise CIELAB Delta E76 distances under normal & CVD."""
    codes = CLASS_ORDER
    rgbs = np.stack([hex_to_rgb01(palette[c]) for c in codes], axis=0)
    results = {}
    for mode in ("normal", "deuteranopia", "protanopia", "tritanopia"):
        sim_rgb = simulate_cvd_rgb(rgbs, mode)
        lab = srgb_to_lab(sim_rgb)
        min_de = 1e9
        min_pair = None
        all_des = []
        for i in range(len(codes)):
            for j in range(i + 1, len(codes)):
                de = float(np.linalg.norm(lab[i] - lab[j]))
                all_des.append(de)
                if de < min_de:
                    min_de = de
                    min_pair = (codes[i], codes[j])
        results[mode] = {
            "min_delta_e": round(min_de, 2),
            "min_pair": list(min_pair),
            "median_delta_e": round(float(np.median(all_des)), 2),
            "mean_delta_e": round(float(np.mean(all_des)), 2),
            "simulated_hex": {str(c): rgb01_to_hex(sim_rgb[k]) for k, c in enumerate(codes)},
        }
    return results


def verify_or_report(palette: dict[int, str] | None = None) -> tuple[dict[int, str], dict]:
    pal = dict(palette or DEFAULT_PALETTE)
    res = evaluate_palette(pal)
    for mode in ("normal", "deuteranopia", "protanopia", "tritanopia"):
        r = res[mode]
        print(f"  CVD [{mode:12s}]: min dE={r['min_delta_e']:5.2f} (pair {r['min_pair']}), "
              f"med={r['median_delta_e']:5.2f}, mean={r['mean_delta_e']:5.2f}")
    return pal, res


if __name__ == "__main__":
    print("Evaluating default 3x3 colorblind-safe palette (Machado 2009, CIELAB dE76):")
    verify_or_report()
