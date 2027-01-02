# Syria (SYR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 186,925 km² (3,119,812 grid pixels; `267,723` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (35.0°N, 38.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Syria Thermo-Pluviometric Map](../../outputs_web/syr/map_4x5.jpg)

![Syria Climate-Topography Summary](../../outputs_web/syr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.84°C` to `21.73°C` (median `18.62°C`, mean `18.41°C`, tertiles `T1 = 18.05°C`, `T2 = 19.15°C`).
- **Annual Precipitation (BIO12):** `91.1` to `1,742.9 mm/yr` (median `216.4 mm/yr`, mean `282.8 mm/yr`, tertiles `P1 = 166.9 mm/yr`, `P2 = 284.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-21 m` to `2,775 m` (median `446 m`, mean `516 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `16.90%` (31,589.1 km²).
- **Empirical Lapse Rate:** `-5.90°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.884` for BIO1 vs elevation, `r = 0.001` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 11,036.56 | 5.90% | 17.57 | 149.0 | 721.1 |
| 21 | Moderate & Dry | `#F2B980` | 24,118.57 | 12.90% | 18.51 | 138.2 | 609.1 |
| 31 | Hot & Dry | `#D95F02` | 27,153.23 | 14.53% | 20.31 | 139.8 | 325.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 19,082.85 | 10.21% | 16.46 | 219.8 | 852.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 13,689.20 | 7.32% | 18.74 | 230.0 | 442.6 |
| 32 | Hot & Moderate | `#994D32` | 29,536.31 | 15.80% | 19.81 | 216.2 | 312.4 |
| 13 | Cool & Wet | `#1C6BA0` | 31,589.14 | 16.90% | 16.36 | 542.9 | 699.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 21,935.55 | 11.73% | 18.55 | 441.7 | 385.9 |
| 33 | Hot & Wet | `#2E1E36` | 8,783.73 | 4.70% | 19.41 | 399.8 | 336.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 21.73 | 118.3 | 163 | 34.422 | 40.997 |
| Coldest pixel | 3.84 | 818.3 | 2,775 | 33.414 | 35.856 |
| Wettest pixel | 16.45 | 1,742.9 | 572 | 35.155 | 36.045 |
| Driest pixel | 19.45 | 91.1 | 696 | 32.747 | 37.556 |
| Highest pixel | 3.84 | 818.3 | 2,775 | 33.414 | 35.856 |
| Lowest pixel | 19.73 | 488.6 | -21 | 32.742 | 35.808 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Damascus | 33.502 | 36.298 | 696 | 17.55 | 269.8 | 12 (Cool & Moderate) |
| Aleppo | 36.232 | 37.168 | 388 | 18.04 | 371.9 | 13 (Cool & Wet) |
| Homs | 34.732 | 36.718 | 514 | 17.48 | 409.3 | 13 (Cool & Wet) |
| Latakia | 35.540 | 35.780 | 11 | 19.55 | 932.6 | 33 (Hot & Wet) |
| Douma | 33.583 | 36.400 | 658 | 18.03 | 246.8 | 12 (Cool & Moderate) |
| Hamah | 35.150 | 36.730 | 298 | 18.58 | 467.4 | 23 (Moderate & Wet) |
| Dayr az Zawr | 35.330 | 40.130 | 225 | 20.86 | 147.9 | 31 (Hot & Dry) |
| Ar Raqqah | 35.930 | 39.020 | 238 | 20.05 | 183.9 | 32 (Hot & Moderate) |
| Tartus | 34.885 | 35.887 | 17 | 19.80 | 1,247.3 | 33 (Hot & Wet) |
| Dar'a | 32.625 | 36.105 | 519 | 17.51 | 282.0 | 12 (Cool & Moderate) |
| Idlib | 35.930 | 36.632 | 442 | 17.08 | 552.9 | 13 (Cool & Wet) |
| Al Hasakah | 36.483 | 40.750 | 310 | 19.95 | 285.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
