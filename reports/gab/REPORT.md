# Gabon (GAB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 264,592 km² (3,275,354 grid pixels; `312,022` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (0.6°S, 11.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Gabon Thermo-Pluviometric Map](../../outputs_web/gab/map_4x5.jpg)

![Gabon Climate-Topography Summary](../../outputs_web/gab/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `21.02°C` to `26.15°C` (median `24.18°C`, mean `24.25°C`, tertiles `T1 = 23.91°C`, `T2 = 24.73°C`).
- **Annual Precipitation (BIO12):** `1146.5` to `4,528.0 mm/yr` (median `1,915.3 mm/yr`, mean `2,028.8 mm/yr`, tertiles `P1 = 1776.0 mm/yr`, `P2 = 2096.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `1,039 m` (median `429 m`, mean `376 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `16.23%` (42,955.0 km²).
- **Empirical Lapse Rate:** `-4.25°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.862` for BIO1 vs elevation, `r = -0.248` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 20,526.22 | 7.76% | 23.65 | 1,630.8 | 565.5 |
| 21 | Moderate & Dry | `#F2B980` | 42,955.03 | 16.23% | 24.21 | 1,631.2 | 444.6 |
| 31 | Hot & Dry | `#D95F02` | 24,716.01 | 9.34% | 25.14 | 1,598.7 | 259.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 35,162.49 | 13.29% | 23.47 | 1,925.6 | 578.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 31,113.59 | 11.76% | 24.24 | 1,904.8 | 422.6 |
| 32 | Hot & Moderate | `#994D32` | 21,921.09 | 8.28% | 25.20 | 1,935.8 | 155.0 |
| 13 | Cool & Wet | `#1C6BA0` | 32,508.22 | 12.29% | 22.90 | 2,551.9 | 584.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 14,128.88 | 5.34% | 24.29 | 2,420.7 | 276.3 |
| 33 | Hot & Wet | `#2E1E36` | 41,560.15 | 15.71% | 25.25 | 2,578.7 | 60.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,403.0 | 138 | -0.065 | 11.655 |
| Coldest pixel | 21.02 | 2,194.3 | 993 | 0.395 | 11.022 |
| Wettest pixel | 23.58 | 4,528.0 | 352 | 0.979 | 10.087 |
| Driest pixel | 24.95 | 1,146.5 | 84 | -3.189 | 11.371 |
| Highest pixel | 21.83 | 2,067.4 | 1,039 | 0.956 | 13.684 |
| Lowest pixel | 25.45 | 3,248.1 | -3 | 0.375 | 9.755 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Libreville | 0.385 | 9.458 | 20 | 25.65 | 3,092.6 | 33 (Hot & Wet) |
| Port-Gentil | -0.720 | 8.780 | 3 | 25.55 | 1,863.9 | 32 (Hot & Moderate) |
| Oyem | 1.617 | 11.583 | 643 | 23.15 | 1,871.3 | 12 (Cool & Moderate) |
| Franceville | -1.633 | 13.583 | 406 | 24.64 | 1,878.3 | 22 (Moderate & Moderate) |
| Moanda | -1.565 | 13.200 | 409 | 24.50 | 1,815.9 | 22 (Moderate & Moderate) |
| Mouila | -1.866 | 11.017 | 89 | 25.35 | 1,940.4 | 32 (Hot & Moderate) |
| Lambaréné | -0.700 | 10.217 | 27 | 25.76 | 2,050.4 | 32 (Hot & Moderate) |
| Tchibanga | -2.921 | 10.997 | 84 | 24.75 | 1,514.3 | 31 (Hot & Dry) |
| Bitam | 2.084 | 11.483 | 568 | 23.65 | 1,559.6 | 11 (Cool & Dry) |
| Makokou | 0.567 | 12.867 | 481 | 24.25 | 1,628.0 | 21 (Moderate & Dry) |
| Koulamoutou | -1.133 | 12.483 | 315 | 25.20 | 1,558.3 | 31 (Hot & Dry) |
| Gamba | -2.650 | 10.000 | 25 | 25.08 | 1,926.8 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
