# Guatemala (GTM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 109,147 km² (3,223,081 grid pixels; `133,739` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.7°N, 90.4°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Guatemala Thermo-Pluviometric Map](../../outputs_web/gtm/map_4x5.jpg)

![Guatemala Climate-Topography Summary](../../outputs_web/gtm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.97°C` to `27.75°C` (median `24.43°C`, mean `22.48°C`, tertiles `T1 = 22.02°C`, `T2 = 25.32°C`).
- **Annual Precipitation (BIO12):** `593.1` to `5,415.6 mm/yr` (median `2,148.9 mm/yr`, mean `2,214.8 mm/yr`, tertiles `P1 = 1769.1 mm/yr`, `P2 = 2472.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `4,182 m` (median `332 m`, mean `740 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `14.14%` (15,429.2 km²).
- **Empirical Lapse Rate:** `-5.47°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.987` for BIO1 vs elevation, `r = 0.098` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 12,001.38 | 11.00% | 18.68 | 1,400.7 | 1,518.9 |
| 21 | Moderate & Dry | `#F2B980` | 9,328.45 | 8.55% | 24.04 | 1,293.3 | 565.5 |
| 31 | Hot & Dry | `#D95F02` | 15,052.59 | 13.79% | 25.96 | 1,509.2 | 176.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 8,951.77 | 8.20% | 16.64 | 2,069.6 | 1,828.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 12,856.46 | 11.78% | 24.58 | 2,228.7 | 284.7 |
| 32 | Hot & Moderate | `#994D32` | 14,574.12 | 13.35% | 26.13 | 2,077.4 | 81.0 |
| 13 | Cool & Wet | `#1C6BA0` | 15,429.22 | 14.14% | 16.35 | 3,153.9 | 1,783.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 14,197.48 | 13.01% | 23.96 | 3,066.0 | 373.2 |
| 33 | Hot & Wet | `#2E1E36` | 6,755.71 | 6.19% | 26.16 | 3,034.9 | 92.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.75 | 1,955.6 | 5 | 14.188 | -91.772 |
| Coldest pixel | 3.97 | 3,306.6 | 4,127 | 15.045 | -91.904 |
| Wettest pixel | 23.83 | 5,415.6 | 556 | 14.797 | -91.945 |
| Driest pixel | 24.54 | 593.1 | 694 | 14.871 | -90.562 |
| Highest pixel | 4.17 | 3,319.0 | 4,182 | 15.044 | -91.904 |
| Lowest pixel | 25.95 | 3,321.7 | 0 | 15.902 | -88.912 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Guatemala City | 14.623 | -90.529 | 1,525 | 19.10 | 1,263.4 | 11 (Cool & Dry) |
| Quetzaltenango | 14.830 | -91.520 | 2,373 | 14.10 | 3,409.9 | 13 (Cool & Wet) |
| El Progreso | 14.922 | -90.016 | 288 | 26.26 | 962.4 | 31 (Hot & Dry) |
| San Luis | 16.200 | -89.440 | 384 | 23.77 | 2,470.0 | 22 (Moderate & Moderate) |
| Escuintla | 14.300 | -90.780 | 335 | 25.00 | 2,851.5 | 23 (Moderate & Wet) |
| Huehuetenango | 15.320 | -91.470 | 1,905 | 16.75 | 1,233.2 | 11 (Cool & Dry) |
| Chimaltenango | 14.662 | -90.820 | 1,801 | 17.46 | 1,672.1 | 11 (Cool & Dry) |
| Totonicapán | 14.914 | -91.358 | 2,499 | 13.38 | 2,349.1 | 12 (Cool & Moderate) |
| Cobán | 15.470 | -90.380 | 1,318 | 18.45 | 2,905.8 | 13 (Cool & Wet) |
| Mazatenango | 14.530 | -91.510 | 363 | 25.13 | 4,043.4 | 23 (Moderate & Wet) |
| Puerto Barrios | 15.717 | -88.593 | 8 | 25.58 | 2,621.5 | 33 (Hot & Wet) |
| Jutiapa | 14.290 | -89.900 | 896 | 22.79 | 1,098.5 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
