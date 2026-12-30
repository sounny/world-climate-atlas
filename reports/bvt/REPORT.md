# Bouvet Island (BVT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Antarctica  
**Mapped Area:** 77 km² (2,670,396 grid pixels; `194` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (54.4°S, 3.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bouvet Island Thermo-Pluviometric Map](../../outputs_web/bvt/map_4x5.jpg)

![Bouvet Island Climate-Topography Summary](../../outputs_web/bvt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-3.55°C` to `-0.55°C` (median `-1.38°C`, mean `-1.56°C`, tertiles `T1 = -2.00°C`, `T2 = -0.77°C`).
- **Annual Precipitation (BIO12):** `1496.7` to `3,757.4 mm/yr` (median `2,373.2 mm/yr`, mean `2,459.7 mm/yr`, tertiles `P1 = 2059.4 mm/yr`, `P2 = 2766.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `739 m` (median `184 m`, mean `225 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `30.71%` (23.7 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-4.52°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.986` for BIO1 vs elevation, `r = 0.942` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 3.35 | 4.35% | -0.99 | 1,950.7 | 59.2 |
| 31 | Hot & Dry | `#D95F02` | 22.36 | 28.99% | -0.57 | 1,810.8 | 0.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 2.03 | 2.63% | -2.25 | 2,622.0 | 425.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 20.33 | 26.36% | -1.40 | 2,406.3 | 178.4 |
| 32 | Hot & Moderate | `#994D32` | 3.35 | 4.35% | -0.65 | 2,117.9 | 1.0 |
| 13 | Cool & Wet | `#1C6BA0` | 23.68 | 30.71% | -2.78 | 3,193.3 | 507.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 2.03 | 2.63% | -1.89 | 2,824.6 | 301.7 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | -0.55 | 1,572.8 | 0 | -54.402 | 3.433 |
| Coldest pixel | -3.55 | 3,709.2 | 658 | -54.404 | 3.354 |
| Wettest pixel | -3.55 | 3,757.4 | 701 | -54.413 | 3.354 |
| Driest pixel | -0.55 | 1,496.7 | 0 | -54.420 | 3.478 |
| Highest pixel | -3.30 | 3,580.8 | 739 | -54.407 | 3.351 |
| Lowest pixel | -0.67 | 2,058.9 | 0 | -54.386 | 3.351 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
