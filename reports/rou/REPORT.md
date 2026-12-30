# Romania (ROU) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 238,355 km² (2,644,792 grid pixels; `400,084` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (45.8°N, 25.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Romania Thermo-Pluviometric Map](../../outputs_web/rou/map_4x5.jpg)

![Romania Climate-Topography Summary](../../outputs_web/rou/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-2.55°C` to `13.25°C` (median `10.04°C`, mean `9.50°C`, tertiles `T1 = 9.00°C`, `T2 = 11.11°C`).
- **Annual Precipitation (BIO12):** `283.1` to `1,811.2 mm/yr` (median `637.7 mm/yr`, mean `691.6 mm/yr`, tertiles `P1 = 587.2 mm/yr`, `P2 = 719.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `2,468 m` (median `266 m`, mean `398 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.26%` (55,437.2 km²).
- **Empirical Lapse Rate:** `-5.57°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.967` for BIO1 vs elevation, `r = 0.789` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,750.45 | 0.73% | 7.86 | 562.7 | 586.6 |
| 21 | Moderate & Dry | `#F2B980` | 24,116.72 | 10.12% | 10.13 | 543.6 | 196.5 |
| 31 | Hot & Dry | `#D95F02` | 53,584.36 | 22.48% | 11.95 | 505.0 | 60.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 22,263.90 | 9.34% | 7.91 | 657.5 | 571.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 33,380.30 | 14.00% | 10.02 | 646.6 | 287.0 |
| 32 | Hot & Moderate | `#994D32` | 23,807.33 | 9.99% | 11.61 | 626.3 | 125.8 |
| 13 | Cool & Wet | `#1C6BA0` | 55,437.19 | 23.26% | 6.07 | 959.2 | 949.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 21,954.60 | 9.21% | 10.00 | 811.7 | 345.7 |
| 33 | Hot & Wet | `#2E1E36` | 2,059.83 | 0.86% | 11.34 | 763.9 | 167.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 13.25 | 538.0 | 27 | 43.885 | 23.305 |
| Coldest pixel | -2.55 | 1,255.2 | 2,423 | 45.445 | 25.454 |
| Wettest pixel | 0.45 | 1,811.2 | 1,677 | 47.905 | 24.476 |
| Driest pixel | 12.35 | 283.1 | 0 | 45.058 | 29.647 |
| Highest pixel | -2.35 | 1,249.0 | 2,468 | 45.447 | 25.454 |
| Lowest pixel | 11.93 | 389.9 | -3 | 45.028 | 29.110 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bucharest | 44.435 | 26.098 | 89 | 11.55 | 618.7 | 32 (Hot & Moderate) |
| Iași | 47.168 | 27.575 | 68 | 10.38 | 536.9 | 21 (Moderate & Dry) |
| Cluj-Napoca | 46.788 | 23.598 | 333 | 9.35 | 599.1 | 22 (Moderate & Moderate) |
| Timișoara | 45.759 | 21.223 | 92 | 11.65 | 600.7 | 32 (Hot & Moderate) |
| Galați | 45.456 | 28.046 | 34 | 11.47 | 521.5 | 31 (Hot & Dry) |
| Brașov | 45.648 | 25.607 | 606 | 8.24 | 783.4 | 13 (Cool & Wet) |
| Craiova | 44.326 | 23.826 | 124 | 12.30 | 561.9 | 31 (Hot & Dry) |
| Constanța | 44.203 | 28.610 | 28 | 12.35 | 453.5 | 31 (Hot & Dry) |
| Ploiești | 44.947 | 26.037 | 152 | 10.94 | 592.1 | 22 (Moderate & Moderate) |
| Oradea | 47.050 | 21.920 | 126 | 11.15 | 623.0 | 32 (Hot & Moderate) |
| Brăila | 45.292 | 27.969 | 23 | 11.65 | 487.3 | 31 (Hot & Dry) |
| Bacău | 46.578 | 26.920 | 161 | 10.05 | 540.4 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
