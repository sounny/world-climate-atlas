# Laos (LAO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 229,879 km² (1,531,588 grid pixels; `286,854` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.5°N, 103.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Laos Thermo-Pluviometric Map](../../outputs_web/lao/map_4x5.jpg)

![Laos Climate-Topography Summary](../../outputs_web/lao/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.01°C` to `27.67°C` (median `22.88°C`, mean `22.77°C`, tertiles `T1 = 21.63°C`, `T2 = 24.25°C`).
- **Annual Precipitation (BIO12):** `917.5` to `4,946.2 mm/yr` (median `1,973.2 mm/yr`, mean `2,077.9 mm/yr`, tertiles `P1 = 1750.7 mm/yr`, `P2 = 2249.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `52 m` to `2,760 m` (median `646 m`, mean `667 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `14.24%` (32,746.0 km²).
- **Empirical Lapse Rate:** `-6.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.960` for BIO1 vs elevation, `r = -0.007` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 24,899.17 | 10.83% | 20.07 | 1,539.7 | 1,061.3 |
| 21 | Moderate & Dry | `#F2B980` | 32,745.96 | 14.24% | 22.87 | 1,474.5 | 690.7 |
| 31 | Hot & Dry | `#D95F02` | 18,981.05 | 8.26% | 25.41 | 1,482.9 | 316.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 25,519.49 | 11.10% | 19.89 | 1,957.9 | 1,121.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 18,926.87 | 8.23% | 22.89 | 1,969.4 | 632.5 |
| 32 | Hot & Moderate | `#994D32` | 32,179.81 | 14.00% | 25.78 | 2,010.1 | 209.6 |
| 13 | Cool & Wet | `#1C6BA0` | 26,207.36 | 11.40% | 19.57 | 2,807.7 | 1,135.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 24,953.35 | 10.86% | 22.96 | 2,785.6 | 594.8 |
| 33 | Hot & Wet | `#2E1E36` | 25,465.61 | 11.08% | 25.42 | 2,665.8 | 244.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.67 | 1,945.2 | 53 | 13.936 | 105.955 |
| Coldest pixel | 10.01 | 2,887.7 | 2,754 | 18.979 | 103.148 |
| Wettest pixel | 21.44 | 4,946.2 | 860 | 18.556 | 103.553 |
| Driest pixel | 26.85 | 917.5 | 240 | 17.712 | 101.429 |
| Highest pixel | 10.37 | 2,901.0 | 2,760 | 18.982 | 103.152 |
| Lowest pixel | 27.65 | 1,931.6 | 52 | 13.928 | 105.969 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Vientiane | 17.967 | 102.600 | 175 | 26.37 | 1,817.9 | 32 (Hot & Moderate) |
| Louangphrabang | 19.884 | 102.142 | 291 | 25.80 | 1,371.8 | 31 (Hot & Dry) |
| Pakxe | 15.122 | 105.818 | 108 | 26.56 | 2,111.6 | 32 (Hot & Moderate) |
| Savannakhet | 16.538 | 104.773 | 143 | 26.05 | 1,436.2 | 31 (Hot & Dry) |
| Thakhek | 17.411 | 104.836 | 178 | 25.35 | 2,550.4 | 33 (Hot & Wet) |
| Xam Nua | 20.417 | 104.033 | 1,010 | 19.96 | 1,449.9 | 11 (Cool & Dry) |
| Phonsavan | 19.452 | 103.196 | 1,099 | 20.22 | 1,409.4 | 11 (Cool & Dry) |
| Xaignabouri | 19.250 | 101.750 | 517 | 23.97 | 1,600.4 | 21 (Moderate & Dry) |
| Champasak | 14.883 | 105.867 | 98 | 26.65 | 2,454.2 | 33 (Hot & Wet) |
| Ban Houayxay | 20.277 | 100.413 | 372 | 25.77 | 1,583.6 | 31 (Hot & Dry) |
| Phongsali | 21.683 | 102.100 | 1,372 | 18.38 | 1,909.2 | 12 (Cool & Moderate) |
| Saravan | 15.716 | 106.427 | 178 | 26.05 | 1,900.7 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
