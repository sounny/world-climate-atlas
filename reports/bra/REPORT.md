# Brazil (BRA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 8,511,040 km² (2,284,099 grid pixels; `10,244,955` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 53.1°W, parallels -27°/-1°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Brazil Thermo-Pluviometric Map](../../outputs_web/bra/map_4x5.jpg)

![Brazil Climate-Topography Summary](../../outputs_web/bra/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `9.72°C` to `29.42°C` (median `25.41°C`, mean `24.74°C`, tertiles `T1 = 24.86°C`, `T2 = 25.83°C`).
- **Annual Precipitation (BIO12):** `378.3` to `5,265.8 mm/yr` (median `1,837.6 mm/yr`, mean `1,829.8 mm/yr`, tertiles `P1 = 1543.1 mm/yr`, `P2 = 2113.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,541 m` (median `250 m`, mean `320 m`).
- **Dominant Bivariate Class:** **Moderate & Wet (Class 23)** covers `17.10%` (1,455,078.9 km²).
- **Empirical Lapse Rate:** `-7.09°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.653` for BIO1 vs elevation, `r = -0.414` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,438,854.97 | 16.91% | 22.83 | 1,225.0 | 551.3 |
| 21 | Moderate & Dry | `#F2B980` | 421,900.52 | 4.96% | 25.35 | 1,034.7 | 379.0 |
| 31 | Hot & Dry | `#D95F02` | 976,260.47 | 11.47% | 26.84 | 1,035.7 | 271.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,099,918.59 | 12.92% | 21.53 | 1,782.2 | 585.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 960,036.54 | 11.28% | 25.35 | 1,899.1 | 270.4 |
| 32 | Hot & Moderate | `#994D32` | 777,049.65 | 9.13% | 26.58 | 1,817.6 | 168.2 |
| 13 | Cool & Wet | `#1C6BA0` | 298,234.95 | 3.50% | 22.18 | 2,420.2 | 556.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,455,078.90 | 17.10% | 25.44 | 2,581.5 | 164.0 |
| 33 | Hot & Wet | `#2E1E36` | 1,083,705.84 | 12.73% | 26.29 | 2,481.8 | 65.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.42 | 1,061.6 | 113 | -5.366 | -41.833 |
| Coldest pixel | 9.72 | 1,657.5 | 2,496 | -20.442 | -41.804 |
| Wettest pixel | 20.33 | 5,265.8 | 981 | 0.736 | -66.147 |
| Driest pixel | 25.77 | 378.3 | 337 | -9.863 | -38.853 |
| Highest pixel | 9.96 | 1,653.3 | 2,541 | -20.425 | -41.805 |
| Lowest pixel | 26.83 | 1,673.6 | -1 | -2.466 | -43.227 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Brasília | -15.781 | -47.918 | 1,151 | 21.22 | 1,539.3 | 11 (Cool & Dry) |
| São Paulo | -23.557 | -46.627 | 738 | 20.04 | 1,502.7 | 11 (Cool & Dry) |
| Rio de Janeiro | -22.907 | -43.212 | 45 | 23.86 | 1,377.0 | 11 (Cool & Dry) |
| Belo Horizonte | -19.913 | -43.917 | 850 | 21.14 | 1,599.0 | 12 (Cool & Moderate) |
| Porto Alegre | -30.048 | -51.202 | 27 | 19.68 | 1,438.4 | 11 (Cool & Dry) |
| Recife | -8.060 | -34.909 | 4 | 26.04 | 1,838.7 | 32 (Hot & Moderate) |
| Fortaleza | -3.748 | -38.582 | 17 | 26.83 | 1,297.8 | 31 (Hot & Dry) |
| Salvador | -12.968 | -38.482 | 43 | 25.21 | 1,708.4 | 22 (Moderate & Moderate) |
| Curitiba | -25.418 | -49.322 | 925 | 17.32 | 1,515.7 | 11 (Cool & Dry) |
| Campinas | -22.908 | -47.056 | 691 | 21.06 | 1,598.5 | 12 (Cool & Moderate) |
| Belém | -1.448 | -48.482 | 11 | 26.85 | 2,825.0 | 33 (Hot & Wet) |
| Goiânia | -16.718 | -49.302 | 787 | 23.34 | 1,576.3 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
