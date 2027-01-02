# Fiji (FJI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 18,984 km² (88,744 grid pixels; `26,195` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 178.0°E, parallels -20°/-16°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Fiji Thermo-Pluviometric Map](../../outputs_web/fji/map_4x5.jpg)

![Fiji Climate-Topography Summary](../../outputs_web/fji/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `17.88°C` to `26.85°C` (median `24.43°C`, mean `24.07°C`, tertiles `T1 = 23.84°C`, `T2 = 24.89°C`).
- **Annual Precipitation (BIO12):** `1618.4` to `3,952.3 mm/yr` (median `2,532.2 mm/yr`, mean `2,632.1 mm/yr`, tertiles `P1 = 2387.8 mm/yr`, `P2 = 2771.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,235 m` (median `142 m`, mean `209 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.12%` (3,440.0 km²).
- **Empirical Lapse Rate:** `-6.11°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.829` for BIO1 vs elevation, `r = 0.271` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,233.25 | 6.50% | 23.08 | 2,203.0 | 328.2 |
| 21 | Moderate & Dry | `#F2B980` | 2,171.29 | 11.44% | 24.41 | 2,063.5 | 120.2 |
| 31 | Hot & Dry | `#D95F02` | 2,923.43 | 15.40% | 25.33 | 2,065.7 | 84.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,654.67 | 8.72% | 22.46 | 2,576.9 | 426.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,804.63 | 9.51% | 24.52 | 2,596.3 | 167.7 |
| 32 | Hot & Moderate | `#994D32` | 2,868.66 | 15.11% | 25.26 | 2,507.6 | 102.6 |
| 13 | Cool & Wet | `#1C6BA0` | 3,440.04 | 18.12% | 22.36 | 3,310.6 | 413.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,352.05 | 12.39% | 24.32 | 3,209.5 | 132.7 |
| 33 | Hot & Wet | `#2E1E36` | 536.08 | 2.82% | 25.20 | 3,079.6 | 39.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.85 | 3,844.4 | 1 | -12.481 | 177.124 |
| Coldest pixel | 17.88 | 3,282.0 | 1,206 | -17.796 | 178.011 |
| Wettest pixel | 22.93 | 3,952.3 | 387 | -17.676 | 178.510 |
| Driest pixel | 24.05 | 1,618.4 | 1 | -21.011 | -178.749 |
| Highest pixel | 17.91 | 3,247.2 | 1,235 | -17.796 | 178.008 |
| Lowest pixel | 26.05 | 2,373.1 | 0 | -16.302 | -179.251 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Suva | -18.133 | 178.442 | 46 | 24.66 | 2,952.9 | 23 (Moderate & Wet) |
| Lautoka | -17.616 | 177.467 | 17 | 25.25 | 1,954.9 | 31 (Hot & Dry) |
| Nandi | -17.800 | 177.417 | 8 | 25.21 | 1,803.5 | 31 (Hot & Dry) |
| Labasa | -16.417 | 179.383 | 4 | 25.21 | 2,413.7 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
