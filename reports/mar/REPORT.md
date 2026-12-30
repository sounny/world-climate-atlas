# Morocco (MAR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 680,881 km² (1,495,052 grid pixels; `915,895` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (29.1°N, 8.9°W)  
**Boundaries:** GADM 4.1 (MAR + ESH merged: Moroccan-recognized borders)

---

## Visual Plates

![Morocco Thermo-Pluviometric Map](../../outputs_web/mar/map_4x5.jpg)

![Morocco Climate-Topography Summary](../../outputs_web/mar/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.03°C` to `27.64°C` (median `20.19°C`, mean `20.00°C`, tertiles `T1 = 18.55°C`, `T2 = 21.85°C`).
- **Annual Precipitation (BIO12):** `25.9` to `1,433.8 mm/yr` (median `93.2 mm/yr`, mean `198.1 mm/yr`, tertiles `P1 = 48.9 mm/yr`, `P2 = 220.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-59 m` to `3,935 m` (median `415 m`, mean `629 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `26.32%` (179,223.0 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry).
- **Empirical Lapse Rate:** `-5.41°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.737` for BIO1 vs elevation, `r = 0.424` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 61,612.79 | 9.05% | 21.21 | 39.5 | 209.1 |
| 31 | Hot & Dry | `#D95F02` | 165,347.63 | 24.28% | 23.91 | 39.9 | 280.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 46,828.40 | 6.88% | 17.06 | 184.2 | 1,297.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 117,379.31 | 17.24% | 19.99 | 104.0 | 544.4 |
| 32 | Hot & Moderate | `#994D32` | 62,752.26 | 9.22% | 23.76 | 66.6 | 568.5 |
| 13 | Cool & Wet | `#1C6BA0` | 179,223.00 | 26.32% | 15.58 | 465.5 | 1,067.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 46,124.31 | 6.77% | 19.28 | 369.0 | 364.8 |
| 33 | Hot & Wet | `#2E1E36` | 1,613.11 | 0.24% | 22.12 | 257.0 | 268.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.64 | 46.1 | 204 | 21.339 | -13.430 |
| Coldest pixel | 1.03 | 573.2 | 3,935 | 31.037 | -7.946 |
| Wettest pixel | 13.81 | 1,433.8 | 1,082 | 35.118 | -5.367 |
| Driest pixel | 20.25 | 25.9 | 2 | 20.845 | -17.102 |
| Highest pixel | 1.03 | 573.2 | 3,935 | 31.037 | -7.946 |
| Lowest pixel | 20.35 | 72.7 | -59 | 27.739 | -12.746 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Rabat | 34.025 | -6.836 | 19 | 18.57 | 486.1 | 23 (Moderate & Wet) |
| Casablanca | 33.602 | -7.618 | 4 | 18.55 | 365.6 | 23 (Moderate & Wet) |
| Fez | 34.056 | -5.002 | 379 | 18.75 | 566.2 | 23 (Moderate & Wet) |
| Marrakesh | 31.632 | -8.002 | 457 | 18.65 | 240.5 | 23 (Moderate & Wet) |
| Agadir | 30.440 | -9.620 | 160 | 19.84 | 313.7 | 23 (Moderate & Wet) |
| Tangier | 35.776 | -5.806 | 36 | 18.15 | 678.7 | 13 (Cool & Wet) |
| Meknes | 33.900 | -5.560 | 498 | 17.58 | 490.0 | 13 (Cool & Wet) |
| Kenitra | 34.270 | -6.580 | 3 | 18.35 | 551.2 | 13 (Cool & Wet) |
| Oujda | 34.690 | -1.910 | 553 | 17.25 | 295.3 | 13 (Cool & Wet) |
| Safi | 32.320 | -9.240 | 87 | 18.53 | 371.8 | 13 (Cool & Wet) |
| Ksar El Kebir | 35.020 | -5.910 | 24 | 18.12 | 591.5 | 13 (Cool & Wet) |
| Er Rachidia | 31.940 | -4.450 | 1,049 | 20.00 | 128.0 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
