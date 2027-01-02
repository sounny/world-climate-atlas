# Liechtenstein (LIE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 160 km² (1,563,296 grid pixels; `334` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (47.1°N, 9.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Liechtenstein Thermo-Pluviometric Map](../../outputs_web/lie/map_4x5.jpg)

![Liechtenstein Climate-Topography Summary](../../outputs_web/lie/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-2.31°C` to `9.85°C` (median `5.75°C`, mean `5.68°C`, tertiles `T1 = 3.11°C`, `T2 = 9.10°C`).
- **Annual Precipitation (BIO12):** `1155.0` to `2,175.0 mm/yr` (median `1,433.8 mm/yr`, mean `1,522.8 mm/yr`, tertiles `P1 = 1290.9 mm/yr`, `P2 = 1694.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `428 m` to `2,534 m` (median `1,066 m`, mean `1,103 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `27.98%` (44.6 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-5.73°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.994` for BIO1 vs elevation, `r = 0.929` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 9.81 | 6.15% | 8.62 | 1,253.3 | 624.2 |
| 31 | Hot & Dry | `#D95F02` | 43.38 | 27.18% | 9.62 | 1,222.9 | 467.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 8.54 | 5.35% | 2.22 | 1,628.6 | 1,687.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 34.84 | 21.83% | 5.74 | 1,452.9 | 1,094.9 |
| 32 | Hot & Moderate | `#994D32` | 9.81 | 6.15% | 9.69 | 1,310.0 | 449.7 |
| 13 | Cool & Wet | `#1C6BA0` | 44.65 | 27.98% | 1.21 | 1,907.2 | 1,826.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 8.54 | 5.35% | 4.26 | 1,769.5 | 1,295.6 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 9.85 | 1,398.8 | 432 | 47.270 | 9.532 |
| Coldest pixel | -2.31 | 2,009.6 | 2,488 | 47.054 | 9.587 |
| Wettest pixel | -1.90 | 2,175.0 | 2,425 | 47.062 | 9.608 |
| Driest pixel | 9.38 | 1,155.0 | 526 | 47.055 | 9.504 |
| Highest pixel | -2.02 | 2,008.4 | 2,534 | 47.055 | 9.588 |
| Lowest pixel | 9.85 | 1,398.0 | 428 | 47.269 | 9.531 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Vaduz | 47.134 | 9.517 | 458 | 9.72 | 1,202.0 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
