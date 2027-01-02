# Norway (NOR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 325,502 km² (868,687 grid pixels; `917,341` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (64.5°N, 14.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Norway Thermo-Pluviometric Map](../../outputs_web/nor/map_4x5.jpg)

![Norway Climate-Topography Summary](../../outputs_web/nor/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-7.50°C` to `8.75°C` (median `1.70°C`, mean `1.99°C`, tertiles `T1 = 0.33°C`, `T2 = 3.40°C`).
- **Annual Precipitation (BIO12):** `445.6` to `6,332.8 mm/yr` (median `1,366.3 mm/yr`, mean `1,615.1 mm/yr`, tertiles `P1 = 1059.8 mm/yr`, `P2 = 1774.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,320 m` (median `474 m`, mean `554 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `16.28%` (52,988.3 km²).
- **Empirical Lapse Rate:** `-5.37°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.656` for BIO1 vs elevation, `r = 0.135` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 52,988.34 | 16.28% | -1.05 | 796.6 | 545.3 |
| 21 | Moderate & Dry | `#F2B980` | 27,198.05 | 8.36% | 1.55 | 858.9 | 617.8 |
| 31 | Hot & Dry | `#D95F02` | 28,314.68 | 8.70% | 5.27 | 905.8 | 240.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 33,079.44 | 10.16% | -1.33 | 1,365.4 | 1,008.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 40,336.00 | 12.39% | 1.80 | 1,381.8 | 583.1 |
| 32 | Hot & Moderate | `#994D32` | 35,085.25 | 10.78% | 5.44 | 1,400.7 | 227.0 |
| 13 | Cool & Wet | `#1C6BA0` | 22,433.29 | 6.89% | -1.14 | 2,532.7 | 1,087.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 40,966.63 | 12.59% | 1.89 | 2,691.1 | 642.5 |
| 33 | Hot & Wet | `#2E1E36` | 45,100.77 | 13.86% | 5.34 | 2,603.1 | 274.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 8.75 | 1,347.8 | 2 | 57.979 | 7.541 |
| Coldest pixel | -7.50 | 1,483.8 | 2,255 | 61.655 | 8.543 |
| Wettest pixel | 0.77 | 6,332.8 | 1,094 | 61.747 | 5.472 |
| Driest pixel | 3.78 | 445.6 | 274 | 61.661 | 9.597 |
| Highest pixel | -7.00 | 1,468.7 | 2,320 | 61.649 | 8.544 |
| Lowest pixel | 5.45 | 1,561.5 | -1 | 68.249 | 13.804 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Oslo | 59.919 | 10.748 | 26 | 6.59 | 924.1 | 31 (Hot & Dry) |
| Bergen | 60.391 | 5.324 | 17 | 7.81 | 2,722.0 | 33 (Hot & Wet) |
| Stavanger | 58.970 | 5.680 | 20 | 8.22 | 1,553.2 | 32 (Hot & Moderate) |
| Trondheim | 63.417 | 10.417 | 93 | 5.90 | 961.6 | 31 (Hot & Dry) |
| Bærum | 59.913 | 11.347 | 226 | 5.61 | 954.5 | 31 (Hot & Dry) |
| Drammen | 59.739 | 10.199 | 12 | 6.51 | 954.9 | 31 (Hot & Dry) |
| Skien | 59.200 | 9.600 | 12 | 7.35 | 880.1 | 31 (Hot & Dry) |
| Kristiansand | 58.146 | 7.975 | 22 | 8.17 | 1,461.2 | 32 (Hot & Moderate) |
| Tromsø | 69.635 | 18.992 | 248 | 1.18 | 2,029.8 | 23 (Moderate & Wet) |
| Ålesund | 62.460 | 6.263 | 19 | 6.94 | 1,935.7 | 33 (Hot & Wet) |
| Sandnes | 58.845 | 5.690 | 42 | 8.15 | 1,725.2 | 32 (Hot & Moderate) |
| Haugesund | 59.412 | 5.277 | 24 | 8.41 | 1,661.4 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
