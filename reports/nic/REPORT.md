# Nicaragua (NIC) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 128,196 km² (2,032,560 grid pixels; `155,628` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.8°N, 85.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Nicaragua Thermo-Pluviometric Map](../../outputs_web/nic/map_4x5.jpg)

![Nicaragua Climate-Topography Summary](../../outputs_web/nic/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `15.09°C` to `29.25°C` (median `25.30°C`, mean `25.19°C`, tertiles `T1 = 24.83°C`, `T2 = 25.65°C`).
- **Annual Precipitation (BIO12):** `822.9` to `5,226.3 mm/yr` (median `2,328.1 mm/yr`, mean `2,314.2 mm/yr`, tertiles `P1 = 1899.6 mm/yr`, `P2 = 2658.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `2,015 m` (median `106 m`, mean `222 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `18.68%` (23,951.7 km²).
- **Empirical Lapse Rate:** `-5.13°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.790` for BIO1 vs elevation, `r = -0.396` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 15,251.45 | 11.90% | 22.96 | 1,456.1 | 731.3 |
| 21 | Moderate & Dry | `#F2B980` | 3,528.76 | 2.75% | 25.22 | 1,455.1 | 364.6 |
| 31 | Hot & Dry | `#D95F02` | 23,951.65 | 18.68% | 27.28 | 1,464.2 | 105.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 19,452.55 | 15.17% | 23.83 | 2,272.8 | 383.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 16,262.35 | 12.69% | 25.20 | 2,387.6 | 109.6 |
| 32 | Hot & Moderate | `#994D32` | 7,016.96 | 5.47% | 26.38 | 2,223.4 | 65.2 |
| 13 | Cool & Wet | `#1C6BA0` | 8,027.87 | 6.26% | 23.92 | 3,137.8 | 305.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 21,317.68 | 16.63% | 25.32 | 3,181.8 | 54.0 |
| 33 | Hot & Wet | `#2E1E36` | 13,386.32 | 10.44% | 25.87 | 3,181.9 | 12.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.25 | 1,525.2 | 17 | 12.861 | -86.820 |
| Coldest pixel | 15.09 | 1,504.6 | 1,976 | 13.760 | -86.421 |
| Wettest pixel | 24.34 | 5,226.3 | 174 | 10.797 | -83.870 |
| Driest pixel | 26.72 | 822.9 | 391 | 13.713 | -86.729 |
| Highest pixel | 15.28 | 1,503.8 | 2,015 | 13.758 | -86.421 |
| Lowest pixel | 26.35 | 3,042.8 | -2 | 14.273 | -83.235 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Managua | 12.155 | -86.270 | 52 | 28.17 | 1,338.2 | 31 (Hot & Dry) |
| León | 12.436 | -86.879 | 102 | 27.65 | 1,830.6 | 31 (Hot & Dry) |
| Chinandega | 12.630 | -87.130 | 65 | 27.85 | 1,883.5 | 31 (Hot & Dry) |
| Masaya | 11.969 | -86.095 | 240 | 26.21 | 1,463.1 | 31 (Hot & Dry) |
| Matagalpa | 12.917 | -85.917 | 763 | 22.65 | 1,532.9 | 11 (Cool & Dry) |
| Estelí | 13.090 | -86.360 | 832 | 23.24 | 1,444.9 | 11 (Cool & Dry) |
| Granada‎ | 11.934 | -85.950 | 51 | 26.97 | 1,300.5 | 31 (Hot & Dry) |
| Juigalpa | 12.110 | -85.380 | 156 | 26.19 | 1,275.1 | 31 (Hot & Dry) |
| Jinotega | 13.091 | -86.000 | 1,013 | 21.09 | 1,376.1 | 11 (Cool & Dry) |
| Bluefields | 12.000 | -83.765 | 9 | 25.82 | 3,814.0 | 33 (Hot & Wet) |
| Bilwi | 14.033 | -83.383 | 16 | 26.12 | 3,004.5 | 33 (Hot & Wet) |
| Ocotal | 13.630 | -86.473 | 607 | 24.67 | 1,004.4 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
