# Tajikistan (TJK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 142,114 km² (1,863,015 grid pixels; `214,411` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (38.5°N, 71.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Tajikistan Thermo-Pluviometric Map](../../outputs_web/tjk/map_4x5.jpg)

![Tajikistan Climate-Topography Summary](../../outputs_web/tjk/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-28.65°C` to `19.25°C` (median `-3.14°C`, mean `-0.24°C`, tertiles `T1 = -7.53°C`, `T2 = 4.88°C`).
- **Annual Precipitation (BIO12):** `120.8` to `2,323.5 mm/yr` (median `546.9 mm/yr`, mean `644.3 mm/yr`, tertiles `P1 = 396.8 mm/yr`, `P2 = 762.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `288 m` to `7,283 m` (median `3,343 m`, mean `2,965 m`).
- **Dominant Bivariate Class:** **Moderate & Wet (Class 23)** covers `18.34%` (26,058.5 km²).
- **Empirical Lapse Rate:** `-6.75°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.994` for BIO1 vs elevation, `r = 0.144` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 19,692.16 | 13.86% | -9.97 | 287.3 | 4,524.5 |
| 21 | Moderate & Dry | `#F2B980` | 11,154.24 | 7.85% | -5.69 | 232.0 | 3,801.2 |
| 31 | Hot & Dry | `#D95F02` | 16,525.02 | 11.63% | 16.27 | 284.7 | 570.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 15,265.14 | 10.74% | -11.68 | 544.3 | 4,617.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 10,158.68 | 7.15% | -1.13 | 588.0 | 2,941.0 |
| 32 | Hot & Moderate | `#994D32` | 21,947.59 | 15.44% | 11.89 | 555.2 | 1,176.9 |
| 13 | Cool & Wet | `#1C6BA0` | 12,414.11 | 8.74% | -12.35 | 1,133.0 | 4,605.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 26,058.49 | 18.34% | -1.66 | 1,158.2 | 3,174.7 |
| 33 | Hot & Wet | `#2E1E36` | 8,898.81 | 6.26% | 9.20 | 888.1 | 1,611.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.25 | 213.1 | 393 | 37.461 | 68.015 |
| Coldest pixel | -28.65 | 1,711.1 | 7,245 | 38.946 | 72.020 |
| Wettest pixel | -6.14 | 2,323.5 | 3,957 | 38.922 | 68.563 |
| Driest pixel | -3.77 | 120.8 | 3,578 | 38.131 | 73.928 |
| Highest pixel | -27.56 | 1,676.2 | 7,283 | 38.943 | 72.017 |
| Lowest pixel | 16.35 | 297.5 | 288 | 40.287 | 69.252 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dushanbe | 38.560 | 68.774 | 795 | 14.28 | 764.3 | 33 (Hot & Wet) |
| Khujand | 40.290 | 69.620 | 322 | 16.33 | 266.5 | 31 (Hot & Dry) |
| Qurghonteppa | 37.837 | 68.771 | 427 | 17.65 | 312.5 | 31 (Hot & Dry) |
| Konibodom | 40.292 | 70.427 | 406 | 16.41 | 197.4 | 31 (Hot & Dry) |
| Uroteppa | 39.922 | 69.001 | 964 | 11.14 | 417.1 | 32 (Hot & Moderate) |
| Kulob | 37.921 | 69.776 | 576 | 16.40 | 634.1 | 32 (Hot & Moderate) |
| Khorugh | 37.487 | 71.548 | 2,114 | 3.95 | 348.7 | 21 (Moderate & Dry) |
| Leninobod | 39.750 | 69.000 | 1,442 | 8.45 | 422.8 | 32 (Hot & Moderate) |
| Kuybyshevskiy | 37.979 | 68.689 | 412 | 17.75 | 383.0 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
