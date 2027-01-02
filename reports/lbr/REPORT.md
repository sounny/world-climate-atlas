# Liberia (LBR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 95,927 km² (2,680,041 grid pixels; `114,345` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (6.4°N, 9.3°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Liberia Thermo-Pluviometric Map](../../outputs_web/lbr/map_4x5.jpg)

![Liberia Climate-Topography Summary](../../outputs_web/lbr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.88°C` to `26.05°C` (median `25.00°C`, mean `24.96°C`, tertiles `T1 = 24.85°C`, `T2 = 25.15°C`).
- **Annual Precipitation (BIO12):** `1529.6` to `3,760.0 mm/yr` (median `2,320.6 mm/yr`, mean `2,364.1 mm/yr`, tertiles `P1 = 2098.9 mm/yr`, `P2 = 2549.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,389 m` (median `206 m`, mean `214 m`).
- **Dominant Bivariate Class:** **Cool & Moderate (Class 12)** covers `19.42%` (18,624.3 km²).
- **Empirical Lapse Rate:** `-4.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.775` for BIO1 vs elevation, `r = -0.479` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 4,760.42 | 4.96% | 24.65 | 2,019.0 | 370.9 |
| 21 | Moderate & Dry | `#F2B980` | 13,312.17 | 13.88% | 25.01 | 1,957.5 | 249.6 |
| 31 | Hot & Dry | `#D95F02` | 13,903.15 | 14.49% | 25.28 | 1,819.1 | 237.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 18,624.34 | 19.42% | 24.41 | 2,328.5 | 358.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 9,846.03 | 10.26% | 24.97 | 2,291.6 | 169.1 |
| 32 | Hot & Moderate | `#994D32` | 3,505.37 | 3.65% | 25.41 | 2,337.0 | 83.9 |
| 13 | Cool & Wet | `#1C6BA0` | 7,913.02 | 8.25% | 24.48 | 2,731.4 | 239.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 8,672.98 | 9.04% | 24.99 | 2,782.2 | 110.1 |
| 33 | Hot & Wet | `#2E1E36` | 15,389.75 | 16.04% | 25.48 | 2,985.8 | 44.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.05 | 2,513.8 | 3 | 5.151 | -9.296 |
| Coldest pixel | 19.88 | 2,318.7 | 1,285 | 7.513 | -8.528 |
| Wettest pixel | 25.17 | 3,760.0 | 101 | 6.712 | -11.346 |
| Driest pixel | 25.64 | 1,529.6 | 211 | 6.287 | -7.920 |
| Highest pixel | 20.53 | 2,695.4 | 1,390 | 8.146 | -9.926 |
| Lowest pixel | 25.85 | 3,423.5 | 0 | 6.844 | -11.394 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Monrovia | 6.315 | -10.800 | 28 | 25.90 | 3,205.7 | 33 (Hot & Wet) |
| Buchanan | 5.916 | -10.053 | 2 | 25.85 | 2,686.9 | 33 (Hot & Wet) |
| Gbarnga | 7.010 | -9.490 | 253 | 25.25 | 1,786.0 | 31 (Hot & Dry) |
| Kakata | 6.526 | -10.349 | 81 | 25.15 | 2,737.0 | 33 (Hot & Wet) |
| Harper | 4.375 | -7.717 | 6 | 25.95 | 2,279.7 | 32 (Hot & Moderate) |
| Voinjama | 8.417 | -9.750 | 540 | 23.95 | 2,333.3 | 12 (Cool & Moderate) |
| Zwedru | 6.070 | -8.130 | 214 | 25.34 | 1,797.2 | 31 (Hot & Dry) |
| Robertsport | 6.753 | -11.369 | 31 | 25.94 | 3,415.3 | 33 (Hot & Wet) |
| Sanniquellie | 7.371 | -8.685 | 437 | 24.45 | 2,088.6 | 11 (Cool & Dry) |
| Greenville | 5.011 | -9.039 | 8 | 25.85 | 2,493.2 | 32 (Hot & Moderate) |
| Bensonville | 6.433 | -10.600 | 61 | 25.48 | 3,314.7 | 33 (Hot & Wet) |
| Barclayville | 4.674 | -8.232 | 15 | 25.72 | 2,651.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
