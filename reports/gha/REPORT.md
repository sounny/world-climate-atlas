# Ghana (GHA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 239,479 km² (2,845,012 grid pixels; `284,750` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.0°N, 1.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Ghana Thermo-Pluviometric Map](../../outputs_web/gha/map_4x5.jpg)

![Ghana Climate-Topography Summary](../../outputs_web/gha/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.58°C` to `29.05°C` (median `27.34°C`, mean `27.16°C`, tertiles `T1 = 26.49°C`, `T2 = 27.84°C`).
- **Annual Precipitation (BIO12):** `766.5` to `2,117.9 mm/yr` (median `1,204.2 mm/yr`, mean `1,236.1 mm/yr`, tertiles `P1 = 1118.2 mm/yr`, `P2 = 1296.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-32 m` to `871 m` (median `161 m`, mean `180 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.73%` (56,829.9 km²).
- **Empirical Lapse Rate:** `-5.69°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.246` for BIO1 vs elevation, `r = 0.035` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,140.40 | 1.31% | 26.29 | 998.6 | 112.9 |
| 21 | Moderate & Dry | `#F2B980` | 31,470.43 | 13.14% | 27.28 | 1,015.7 | 185.1 |
| 31 | Hot & Dry | `#D95F02` | 45,215.46 | 18.88% | 28.42 | 1,020.9 | 179.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 19,855.96 | 8.29% | 26.19 | 1,228.5 | 215.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 29,574.47 | 12.35% | 27.28 | 1,205.8 | 169.5 |
| 32 | Hot & Moderate | `#994D32` | 30,395.94 | 12.69% | 28.24 | 1,187.6 | 139.0 |
| 13 | Cool & Wet | `#1C6BA0` | 56,829.93 | 23.73% | 25.72 | 1,517.1 | 202.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 18,781.22 | 7.84% | 27.28 | 1,421.7 | 173.8 |
| 33 | Hot & Wet | `#2E1E36` | 4,215.15 | 1.76% | 27.99 | 1,347.6 | 114.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.05 | 985.2 | 126 | 10.423 | 0.221 |
| Coldest pixel | 22.58 | 1,829.0 | 825 | 6.261 | -0.562 |
| Wettest pixel | 25.26 | 2,117.9 | 148 | 5.088 | -2.039 |
| Driest pixel | 26.46 | 766.5 | 0 | 5.748 | 0.220 |
| Highest pixel | 23.91 | 1,644.8 | 871 | 7.848 | 0.624 |
| Lowest pixel | 25.43 | 2,024.2 | -32 | 5.279 | -2.039 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Accra | 5.552 | -0.219 | 9 | 26.25 | 848.0 | 11 (Cool & Dry) |
| Kumasi | 6.692 | -1.632 | 270 | 25.98 | 1,354.4 | 13 (Cool & Wet) |
| Tamale | 9.400 | -0.840 | 195 | 28.09 | 1,225.9 | 32 (Hot & Moderate) |
| Tema | 5.640 | 0.010 | 10 | 26.75 | 795.5 | 21 (Moderate & Dry) |
| Obuasi | 6.190 | -1.660 | 244 | 25.50 | 1,505.8 | 13 (Cool & Wet) |
| Koforidua | 6.090 | -0.260 | 174 | 25.93 | 1,297.5 | 13 (Cool & Wet) |
| Cape Coast | 5.110 | -1.250 | 24 | 26.19 | 1,060.1 | 11 (Cool & Dry) |
| Ho | 6.600 | 0.470 | 162 | 26.33 | 1,393.5 | 13 (Cool & Wet) |
| Bolgatanga | 10.790 | -0.850 | 185 | 28.60 | 992.5 | 31 (Hot & Dry) |
| Wa | 10.060 | -2.500 | 326 | 27.26 | 1,091.9 | 21 (Moderate & Dry) |
| Bawku | 11.060 | -0.240 | 241 | 28.57 | 948.8 | 31 (Hot & Dry) |
| Sunyani | 7.336 | -2.336 | 282 | 26.36 | 1,266.8 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
