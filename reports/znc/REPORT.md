# Northern Cyprus (ZNC) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 3,314 km² (601,591 grid pixels; `5,156` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (35.3°N, 33.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Northern Cyprus Thermo-Pluviometric Map](../../outputs_web/znc/map_4x5.jpg)

![Northern Cyprus Climate-Topography Summary](../../outputs_web/znc/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `15.42°C` to `20.85°C` (median `19.99°C`, mean `19.88°C`, tertiles `T1 = 19.72°C`, `T2 = 20.25°C`).
- **Annual Precipitation (BIO12):** `332.3` to `669.8 mm/yr` (median `455.9 mm/yr`, mean `455.0 mm/yr`, tertiles `P1 = 392.5 mm/yr`, `P2 = 494.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `999 m` (median `96 m`, mean `127 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `29.68%` (983.4 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry).
- **Empirical Lapse Rate:** `-4.44°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.886` for BIO1 vs elevation, `r = 0.334` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 121.22 | 3.66% | 20.13 | 379.1 | 115.6 |
| 31 | Hot & Dry | `#D95F02` | 983.38 | 29.68% | 20.61 | 355.0 | 58.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 318.93 | 9.62% | 19.22 | 467.4 | 252.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 665.94 | 20.10% | 20.00 | 447.1 | 92.6 |
| 32 | Hot & Moderate | `#994D32` | 119.72 | 3.61% | 20.36 | 438.0 | 38.1 |
| 13 | Cool & Wet | `#1C6BA0` | 785.66 | 23.71% | 18.99 | 551.9 | 237.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 317.44 | 9.58% | 19.92 | 563.8 | 49.7 |
| 33 | Hot & Wet | `#2E1E36` | 1.50 | 0.05% | 20.29 | 497.6 | 17.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 20.85 | 345.5 | 45 | 35.204 | 33.630 |
| Coldest pixel | 15.42 | 572.9 | 965 | 35.321 | 33.163 |
| Wettest pixel | 19.46 | 669.8 | 121 | 35.604 | 34.412 |
| Driest pixel | 20.85 | 332.3 | 14 | 35.137 | 33.787 |
| Highest pixel | 15.53 | 572.6 | 999 | 35.320 | 33.162 |
| Lowest pixel | 20.34 | 454.1 | -1 | 35.214 | 32.924 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kyrenia | 35.326 | 33.333 | 55 | 20.21 | 463.5 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
