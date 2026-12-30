# Nigeria (NGA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 908,956 km² (3,166,353 grid pixels; `1,083,107` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (9.6°N, 8.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Nigeria Thermo-Pluviometric Map](../../outputs_web/nga/map_4x5.jpg)

![Nigeria Climate-Topography Summary](../../outputs_web/nga/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.76°C` to `29.55°C` (median `27.02°C`, mean `26.90°C`, tertiles `T1 = 26.34°C`, `T2 = 27.72°C`).
- **Annual Precipitation (BIO12):** `255.6` to `5,668.5 mm/yr` (median `1,111.5 mm/yr`, mean `1,222.4 mm/yr`, tertiles `P1 = 906.5 mm/yr`, `P2 = 1292.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `2,366 m` (median `303 m`, mean `326 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `20.24%` (183,982.5 km²).
- **Empirical Lapse Rate:** `-6.44°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.653` for BIO1 vs elevation, `r = -0.099` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 21,739.31 | 2.39% | 25.72 | 833.8 | 558.3 |
| 21 | Moderate & Dry | `#F2B980` | 113,440.04 | 12.48% | 27.05 | 687.7 | 402.7 |
| 31 | Hot & Dry | `#D95F02` | 167,805.96 | 18.46% | 28.51 | 572.8 | 276.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 97,263.52 | 10.70% | 25.21 | 1,084.9 | 593.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 87,293.96 | 9.60% | 26.99 | 1,135.2 | 336.1 |
| 32 | Hot & Moderate | `#994D32` | 118,427.83 | 13.03% | 28.30 | 1,100.6 | 180.9 |
| 13 | Cool & Wet | `#1C6BA0` | 183,982.48 | 20.24% | 25.27 | 2,111.6 | 342.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 102,251.02 | 11.25% | 27.01 | 1,684.6 | 179.4 |
| 33 | Hot & Wet | `#2E1E36` | 16,751.80 | 1.84% | 27.95 | 1,379.6 | 157.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.55 | 307.4 | 273 | 13.711 | 13.545 |
| Coldest pixel | 13.76 | 3,327.8 | 2,366 | 7.035 | 11.715 |
| Wettest pixel | 19.70 | 5,668.5 | 1,338 | 6.998 | 11.011 |
| Driest pixel | 28.45 | 255.6 | 297 | 13.494 | 12.877 |
| Highest pixel | 13.76 | 3,327.8 | 2,366 | 7.035 | 11.715 |
| Lowest pixel | 26.35 | 2,030.2 | -0 | 6.228 | 4.665 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Abuja | 9.055 | 7.489 | 480 | 26.23 | 1,463.9 | 13 (Cool & Wet) |
| Lagos | 6.445 | 3.390 | 0 | 26.65 | 1,616.6 | 23 (Moderate & Wet) |
| Kano | 12.002 | 8.518 | 477 | 25.94 | 1,096.4 | 12 (Cool & Moderate) |
| Ibadan | 7.382 | 3.928 | 225 | 25.76 | 1,434.5 | 13 (Cool & Wet) |
| Kaduna | 10.522 | 7.438 | 605 | 25.06 | 1,197.4 | 12 (Cool & Moderate) |
| Benin City | 6.342 | 5.618 | 86 | 25.61 | 2,279.6 | 13 (Cool & Wet) |
| Ikare | 7.530 | 5.760 | 401 | 25.15 | 1,647.2 | 13 (Cool & Wet) |
| Port Harcourt | 4.812 | 7.008 | 15 | 26.05 | 2,337.0 | 13 (Cool & Wet) |
| Ogbomosho | 8.132 | 4.238 | 361 | 25.95 | 1,202.6 | 12 (Cool & Moderate) |
| Aba | 5.100 | 7.350 | 53 | 25.65 | 2,534.7 | 13 (Cool & Wet) |
| Maiduguri | 11.852 | 13.158 | 320 | 27.55 | 572.5 | 21 (Moderate & Dry) |
| Zaria | 11.082 | 7.708 | 635 | 25.05 | 1,032.2 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
