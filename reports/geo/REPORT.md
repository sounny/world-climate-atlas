# Georgia (GEO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 69,849 km² (1,378,482 grid pixels; `111,129` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (42.2°N, 43.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Georgia Thermo-Pluviometric Map](../../outputs_web/geo/map_4x5.jpg)

![Georgia Climate-Topography Summary](../../outputs_web/geo/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-14.73°C` to `16.03°C` (median `8.01°C`, mean `7.62°C`, tertiles `T1 = 5.33°C`, `T2 = 10.74°C`).
- **Annual Precipitation (BIO12):** `339.3` to `4,421.9 mm/yr` (median `1,348.6 mm/yr`, mean `1,526.0 mm/yr`, tertiles `P1 = 959.5 mm/yr`, `P2 = 1884.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `4,962 m` (median `1,136 m`, mean `1,230 m`).
- **Dominant Bivariate Class:** **Cool & Moderate (Class 12)** covers `15.87%` (11,083.1 km²).
- **Empirical Lapse Rate:** `-6.05°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.991` for BIO1 vs elevation, `r = 0.140` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,268.94 | 4.68% | 3.79 | 832.6 | 1,978.1 |
| 21 | Moderate & Dry | `#F2B980` | 10,285.29 | 14.73% | 8.21 | 784.1 | 1,117.0 |
| 31 | Hot & Dry | `#D95F02` | 9,728.77 | 13.93% | 12.99 | 643.1 | 466.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 11,083.06 | 15.87% | 1.97 | 1,370.3 | 2,151.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 7,790.26 | 11.15% | 7.76 | 1,288.2 | 1,173.7 |
| 32 | Hot & Moderate | `#994D32` | 4,409.69 | 6.31% | 13.03 | 1,513.6 | 289.3 |
| 13 | Cool & Wet | `#1C6BA0` | 8,931.01 | 12.79% | 0.38 | 2,550.1 | 2,377.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 5,207.46 | 7.46% | 8.01 | 2,556.2 | 1,150.9 |
| 33 | Hot & Wet | `#2E1E36` | 9,144.54 | 13.09% | 13.61 | 2,358.1 | 212.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 16.03 | 352.3 | 84 | 41.040 | 46.471 |
| Coldest pixel | -14.73 | 3,030.0 | 4,962 | 42.697 | 44.520 |
| Wettest pixel | 9.49 | 4,421.9 | 973 | 41.512 | 41.620 |
| Driest pixel | 15.45 | 339.3 | 226 | 41.204 | 46.043 |
| Highest pixel | -14.73 | 3,030.0 | 4,962 | 42.697 | 44.520 |
| Lowest pixel | 15.26 | 1,923.3 | -2 | 43.174 | 40.323 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tbilisi | 41.727 | 44.789 | 418 | 12.76 | 602.8 | 31 (Hot & Dry) |
| Kutaisi | 42.250 | 42.730 | 118 | 13.78 | 1,851.4 | 32 (Hot & Moderate) |
| Rustavi | 41.570 | 45.050 | 396 | 13.68 | 467.1 | 31 (Hot & Dry) |
| Batumi | 41.600 | 41.630 | 15 | 14.95 | 3,203.9 | 33 (Hot & Wet) |
| Sukhumi | 43.020 | 41.020 | 132 | 14.63 | 2,134.9 | 33 (Hot & Wet) |
| Poti | 42.156 | 41.672 | 3 | 14.95 | 2,092.2 | 33 (Hot & Wet) |
| Tskhinvali | 42.233 | 43.975 | 867 | 9.29 | 833.0 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
