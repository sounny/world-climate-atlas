# Canada (CAN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 9,986,470 km² (2,067,919 grid pixels; `24,670,838` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 98.3°W, parallels 49°/76°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Canada Thermo-Pluviometric Map](../../outputs_web/can/map_4x5.jpg)

![Canada Climate-Topography Summary](../../outputs_web/can/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-30.54°C` to `11.13°C` (median `-2.95°C`, mean `-4.03°C`, tertiles `T1 = -6.48°C`, `T2 = -0.05°C`).
- **Annual Precipitation (BIO12):** `103.5` to `6,482.0 mm/yr` (median `562.3 mm/yr`, mean `726.6 mm/yr`, tertiles `P1 = 468.3 mm/yr`, `P2 = 752.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `5,586 m` (median `348 m`, mean `463 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `21.79%` (2,175,923.6 km²).
- **Empirical Lapse Rate:** `-3.54°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = 0.130` for BIO1 vs elevation, `r = 0.246` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 4,573 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,175,923.62 | 21.79% | -13.05 | 353.8 | 257.6 |
| 21 | Moderate & Dry | `#F2B980` | 529,018.72 | 5.30% | -3.35 | 411.9 | 337.7 |
| 31 | Hot & Dry | `#D95F02` | 623,879.42 | 6.25% | 2.91 | 415.4 | 650.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 893,466.72 | 8.95% | -10.09 | 570.2 | 405.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,437,528.51 | 14.39% | -2.93 | 582.8 | 437.7 |
| 32 | Hot & Moderate | `#994D32` | 997,831.35 | 9.99% | 1.91 | 574.9 | 584.9 |
| 13 | Cool & Wet | `#1C6BA0` | 259,431.42 | 2.60% | -8.86 | 1,063.4 | 947.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,362,279.35 | 13.64% | -3.03 | 1,158.2 | 715.7 |
| 33 | Hot & Wet | `#2E1E36` | 1,707,110.99 | 17.09% | 3.43 | 1,309.1 | 400.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.13 | 1,193.6 | 4 | 49.069 | -123.688 |
| Coldest pixel | -30.54 | 4,340.8 | 5,586 | 60.586 | -140.429 |
| Wettest pixel | 3.30 | 6,482.0 | 695 | 53.035 | -128.156 |
| Driest pixel | -15.18 | 103.5 | 94 | 80.545 | -70.654 |
| Highest pixel | -30.54 | 4,340.8 | 5,586 | 60.586 | -140.429 |
| Lowest pixel | -8.25 | 380.5 | -3 | 68.590 | -132.702 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Ottawa | 45.419 | -75.702 | 72 | 6.55 | 959.4 | 33 (Hot & Wet) |
| Toronto | 43.665 | -79.389 | 92 | 8.55 | 875.5 | 33 (Hot & Wet) |
| Montréal | 45.502 | -73.585 | 52 | 6.76 | 1,161.1 | 33 (Hot & Wet) |
| Vancouver | 49.275 | -123.124 | 23 | 10.70 | 2,145.5 | 33 (Hot & Wet) |
| Calgary | 51.085 | -114.082 | 1,081 | 4.32 | 445.7 | 31 (Hot & Dry) |
| Edmonton | 53.552 | -113.502 | 662 | 3.17 | 447.3 | 31 (Hot & Dry) |
| Hamilton | 43.250 | -79.830 | 131 | 9.10 | 977.5 | 33 (Hot & Wet) |
| Winnipeg | 49.883 | -97.166 | 235 | 3.25 | 563.0 | 32 (Hot & Moderate) |
| Québec | 46.840 | -71.246 | 14 | 5.30 | 1,170.9 | 33 (Hot & Wet) |
| Oshawa | 43.880 | -78.850 | 97 | 8.20 | 959.4 | 33 (Hot & Wet) |
| Kitchener | 43.450 | -80.500 | 332 | 7.45 | 919.4 | 33 (Hot & Wet) |
| Halifax | 44.650 | -63.600 | 39 | 7.00 | 1,533.9 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
