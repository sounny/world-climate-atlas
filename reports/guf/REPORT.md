# French Guiana (GUF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 83,302 km² (3,124,642 grid pixels; `98,690` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (3.9°N, 53.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![French Guiana Thermo-Pluviometric Map](../../outputs_web/guf/map_4x5.jpg)

![French Guiana Climate-Topography Summary](../../outputs_web/guf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.39°C` to `26.45°C` (median `25.65°C`, mean `25.62°C`, tertiles `T1 = 25.52°C`, `T2 = 25.76°C`).
- **Annual Precipitation (BIO12):** `1917.9` to `4,371.9 mm/yr` (median `2,539.6 mm/yr`, mean `2,643.9 mm/yr`, tertiles `P1 = 2410.4 mm/yr`, `P2 = 2720.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `826 m` (median `136 m`, mean `136 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.28%` (16,059.1 km²).
- **Empirical Lapse Rate:** `-3.85°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.549` for BIO1 vs elevation, `r = -0.417` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,439.67 | 2.93% | 25.32 | 2,317.0 | 229.4 |
| 21 | Moderate & Dry | `#F2B980` | 9,268.48 | 11.13% | 25.67 | 2,307.1 | 167.5 |
| 31 | Hot & Dry | `#D95F02` | 16,059.08 | 19.28% | 25.96 | 2,264.8 | 146.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 11,051.18 | 13.27% | 25.26 | 2,587.2 | 191.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 11,116.50 | 13.34% | 25.65 | 2,527.8 | 132.4 |
| 32 | Hot & Moderate | `#994D32` | 5,599.56 | 6.72% | 25.90 | 2,510.3 | 113.2 |
| 13 | Cool & Wet | `#1C6BA0` | 14,276.38 | 17.14% | 25.27 | 3,014.4 | 143.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 7,382.26 | 8.86% | 25.62 | 3,098.1 | 65.8 |
| 33 | Hot & Wet | `#2E1E36` | 6,108.62 | 7.33% | 25.99 | 3,303.9 | 22.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.45 | 2,258.0 | 3 | 5.747 | -53.941 |
| Coldest pixel | 22.39 | 2,723.1 | 810 | 3.028 | -53.079 |
| Wettest pixel | 24.85 | 4,371.9 | 255 | 4.554 | -52.130 |
| Driest pixel | 26.15 | 1,917.9 | 79 | 4.637 | -54.371 |
| Highest pixel | 22.53 | 2,781.7 | 826 | 3.544 | -53.574 |
| Lowest pixel | 26.08 | 2,949.4 | -4 | 5.320 | -52.874 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Cayenne | 4.933 | -52.330 | 3 | 26.15 | 3,276.8 | 33 (Hot & Wet) |
| Saint-Laurent-du-Maroni | 5.498 | -54.032 | 4 | 26.00 | 2,464.7 | 32 (Hot & Moderate) |
| Kourou | 5.160 | -52.650 | 0 | 26.05 | 2,982.4 | 33 (Hot & Wet) |
| Sinnamary | 5.380 | -52.960 | 4 | 26.15 | 2,838.3 | 33 (Hot & Wet) |
| Saint-Georges | 3.910 | -51.810 | 12 | 25.73 | 3,428.6 | 23 (Moderate & Wet) |
| Roura | 4.730 | -52.330 | 5 | 25.85 | 3,592.6 | 33 (Hot & Wet) |
| Iracoubo | 5.480 | -53.220 | 5 | 26.15 | 2,712.2 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
