# Bulgaria (BGR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 111,590 km² (2,574,110 grid pixels; `178,462` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (42.8°N, 25.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bulgaria Thermo-Pluviometric Map](../../outputs_web/bgr/map_4x5.jpg)

![Bulgaria Climate-Topography Summary](../../outputs_web/bgr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-2.66°C` to `15.95°C` (median `11.54°C`, mean `10.90°C`, tertiles `T1 = 10.85°C`, `T2 = 12.12°C`).
- **Annual Precipitation (BIO12):** `393.8` to `1,317.3 mm/yr` (median `632.0 mm/yr`, mean `674.1 mm/yr`, tertiles `P1 = 589.6 mm/yr`, `P2 = 695.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,872 m` (median `304 m`, mean `478 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.94%` (28,942.2 km²).
- **Empirical Lapse Rate:** `-5.31°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.957` for BIO1 vs elevation, `r = 0.823` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,180.14 | 1.06% | 10.35 | 557.9 | 713.2 |
| 21 | Moderate & Dry | `#F2B980` | 11,853.26 | 10.62% | 11.56 | 552.2 | 250.6 |
| 31 | Hot & Dry | `#D95F02` | 24,163.08 | 21.65% | 12.82 | 541.6 | 146.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 7,014.97 | 6.29% | 10.04 | 650.9 | 671.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 18,280.26 | 16.38% | 11.57 | 637.3 | 307.1 |
| 32 | Hot & Moderate | `#994D32` | 11,901.29 | 10.67% | 12.52 | 622.8 | 197.0 |
| 13 | Cool & Wet | `#1C6BA0` | 28,942.20 | 25.94% | 8.00 | 870.0 | 1,042.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 7,122.18 | 6.38% | 11.37 | 744.6 | 401.5 |
| 33 | Hot & Wet | `#2E1E36` | 1,132.15 | 1.01% | 12.64 | 722.6 | 237.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.95 | 451.8 | 69 | 41.379 | 23.346 |
| Coldest pixel | -2.66 | 1,144.9 | 2,846 | 42.180 | 23.587 |
| Wettest pixel | 5.18 | 1,317.3 | 1,644 | 41.696 | 24.878 |
| Driest pixel | 15.85 | 393.8 | 89 | 41.438 | 23.262 |
| Highest pixel | -2.34 | 1,138.8 | 2,872 | 42.180 | 23.584 |
| Lowest pixel | 13.05 | 446.0 | -1 | 43.559 | 28.590 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Sofia | 42.685 | 23.315 | 567 | 11.05 | 625.1 | 22 (Moderate & Moderate) |
| Plovdiv | 42.154 | 24.754 | 160 | 12.95 | 579.8 | 31 (Hot & Dry) |
| Varna | 43.216 | 27.895 | 42 | 12.61 | 483.6 | 31 (Hot & Dry) |
| Burgas | 42.515 | 27.475 | 4 | 13.42 | 529.6 | 31 (Hot & Dry) |
| Ruse | 43.854 | 25.973 | 46 | 12.45 | 601.1 | 32 (Hot & Moderate) |
| Stara Zagora | 42.423 | 25.623 | 215 | 12.43 | 623.3 | 32 (Hot & Moderate) |
| Pleven | 43.424 | 24.613 | 88 | 12.71 | 561.1 | 31 (Hot & Dry) |
| Sliven | 42.679 | 26.330 | 257 | 11.85 | 601.7 | 22 (Moderate & Moderate) |
| Dobrich | 43.585 | 27.840 | 209 | 11.35 | 540.3 | 21 (Moderate & Dry) |
| Shumen | 43.270 | 26.929 | 238 | 11.28 | 637.6 | 22 (Moderate & Moderate) |
| Pernik | 42.610 | 23.023 | 756 | 10.08 | 605.6 | 12 (Cool & Moderate) |
| Khaskovo | 41.944 | 25.563 | 218 | 12.83 | 564.8 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
