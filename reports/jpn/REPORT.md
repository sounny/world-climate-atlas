# Japan (JPN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 373,580 km² (226,076 grid pixels; `566,242` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (37.5°N, 137.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Japan Thermo-Pluviometric Map](../../outputs_web/jpn/map_4x5.jpg)

![Japan Climate-Topography Summary](../../outputs_web/jpn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-5.08°C` to `24.92°C` (median `12.05°C`, mean `11.52°C`, tertiles `T1 = 9.49°C`, `T2 = 14.25°C`).
- **Annual Precipitation (BIO12):** `780.0` to `6,514.9 mm/yr` (median `1,978.9 mm/yr`, mean `2,088.2 mm/yr`, tertiles `P1 = 1700.4 mm/yr`, `P2 = 2301.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-5 m` to `3,519 m` (median `277 m`, mean `390 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `13.79%` (51,511.9 km²).
- **Empirical Lapse Rate:** `-5.91°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.490` for BIO1 vs elevation, `r = 0.388` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 73 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 51,511.92 | 13.79% | 6.36 | 1,346.8 | 271.7 |
| 21 | Moderate & Dry | `#F2B980` | 34,253.70 | 9.17% | 11.88 | 1,459.1 | 319.7 |
| 31 | Hot & Dry | `#D95F02` | 38,761.59 | 10.38% | 15.62 | 1,467.6 | 92.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 41,359.25 | 11.07% | 6.33 | 1,976.5 | 609.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 38,936.75 | 10.42% | 12.18 | 2,003.6 | 418.5 |
| 32 | Hot & Moderate | `#994D32` | 44,229.56 | 11.84% | 15.91 | 1,981.8 | 147.9 |
| 13 | Cool & Wet | `#1C6BA0` | 31,656.04 | 8.47% | 6.64 | 2,951.0 | 1,015.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 51,307.02 | 13.73% | 11.99 | 2,863.9 | 540.4 |
| 33 | Hot & Wet | `#2E1E36` | 41,564.15 | 11.13% | 16.77 | 2,793.1 | 219.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.92 | 1,094.9 | 1 | 24.286 | 153.976 |
| Coldest pixel | -5.08 | 2,419.4 | 2,074 | 43.664 | 142.859 |
| Wettest pixel | 14.98 | 6,514.9 | 1,062 | 30.298 | 130.580 |
| Driest pixel | 12.29 | 780.0 | 633 | 36.313 | 138.340 |
| Highest pixel | -5.02 | 3,204.8 | 3,519 | 35.361 | 138.731 |
| Lowest pixel | 12.25 | 1,874.1 | -5 | 40.013 | 140.001 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tokyo | 35.687 | 139.750 | 31 | 15.36 | 1,535.9 | 31 (Hot & Dry) |
| Ōsaka | 34.691 | 135.504 | 12 | 16.75 | 1,411.4 | 31 (Hot & Dry) |
| Yokohama | 35.431 | 139.602 | 26 | 15.78 | 1,609.0 | 31 (Hot & Dry) |
| Nagoya | 35.157 | 136.913 | 13 | 15.91 | 1,678.8 | 31 (Hot & Dry) |
| Fukuoka | 33.597 | 130.408 | 9 | 17.21 | 1,721.6 | 32 (Hot & Moderate) |
| Sapporo | 43.077 | 141.338 | 18 | 8.34 | 1,568.7 | 11 (Cool & Dry) |
| Sendai | 38.268 | 140.870 | 49 | 12.46 | 1,495.3 | 21 (Moderate & Dry) |
| Hiroshima | 34.390 | 132.441 | 4 | 16.65 | 1,519.3 | 31 (Hot & Dry) |
| Kyoto | 35.032 | 135.748 | 62 | 15.55 | 1,473.3 | 31 (Hot & Dry) |
| Kōbe | 34.680 | 135.170 | 11 | 16.95 | 1,337.9 | 31 (Hot & Dry) |
| Kawasaki | 35.530 | 139.705 | 4 | 15.85 | 1,483.3 | 31 (Hot & Dry) |
| Kitakyūshū | 33.870 | 130.820 | 60 | 16.75 | 2,002.1 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
