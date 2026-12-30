# Ireland (IRL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 70,312 km² (2,124,105 grid pixels; `140,964` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (53.2°N, 8.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Ireland Thermo-Pluviometric Map](../../outputs_web/irl/map_4x5.jpg)

![Ireland Climate-Topography Summary](../../outputs_web/irl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `6.00°C` to `11.41°C` (median `9.75°C`, mean `9.69°C`, tertiles `T1 = 9.57°C`, `T2 = 9.90°C`).
- **Annual Precipitation (BIO12):** `791.2` to `3,049.9 mm/yr` (median `1,251.8 mm/yr`, mean `1,343.9 mm/yr`, tertiles `P1 = 1130.6 mm/yr`, `P2 = 1402.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-25 m` to `986 m` (median `82 m`, mean `108 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `16.33%` (11,480.6 km²).
- **Empirical Lapse Rate:** `-4.25°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.871` for BIO1 vs elevation, `r = 0.397` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,622.92 | 5.15% | 9.40 | 1,063.2 | 143.8 |
| 21 | Moderate & Dry | `#F2B980` | 10,592.17 | 15.06% | 9.77 | 1,024.1 | 82.3 |
| 31 | Hot & Dry | `#D95F02` | 9,222.31 | 13.12% | 10.14 | 994.0 | 47.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 8,333.95 | 11.85% | 9.31 | 1,275.3 | 154.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 7,823.84 | 11.13% | 9.72 | 1,236.0 | 78.4 |
| 32 | Hot & Moderate | `#994D32` | 7,279.68 | 10.35% | 10.23 | 1,254.6 | 44.9 |
| 13 | Cool & Wet | `#1C6BA0` | 11,480.56 | 16.33% | 8.92 | 1,790.0 | 243.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 5,021.35 | 7.14% | 9.75 | 1,694.0 | 83.2 |
| 33 | Hot & Wet | `#2E1E36` | 6,935.52 | 9.86% | 10.25 | 1,750.1 | 50.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.41 | 2,041.7 | 41 | 51.770 | -10.542 |
| Coldest pixel | 6.00 | 1,701.9 | 876 | 52.971 | -6.462 |
| Wettest pixel | 7.58 | 3,049.9 | 628 | 51.897 | -9.938 |
| Driest pixel | 10.55 | 791.2 | 1 | 53.629 | -6.188 |
| Highest pixel | 6.42 | 2,912.1 | 986 | 51.999 | -9.744 |
| Lowest pixel | 10.23 | 1,125.0 | -25 | 52.647 | -8.694 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Cork | 51.893 | -8.465 | 8 | 10.64 | 1,145.6 | 32 (Hot & Moderate) |
| Limerick | 52.665 | -8.623 | 9 | 10.15 | 1,172.2 | 32 (Hot & Moderate) |
| Galway | 53.272 | -9.049 | 8 | 10.15 | 1,300.6 | 32 (Hot & Moderate) |
| Waterford | 52.258 | -7.112 | 12 | 10.59 | 1,099.7 | 31 (Hot & Dry) |
| Dundalk | 54.000 | -6.396 | 4 | 10.15 | 998.4 | 31 (Hot & Dry) |
| Drogheda | 53.709 | -6.351 | 34 | 10.30 | 881.5 | 31 (Hot & Dry) |
| Tralee | 52.267 | -9.717 | 5 | 10.35 | 1,379.2 | 32 (Hot & Moderate) |
| Kilkenny | 52.655 | -7.252 | 46 | 9.95 | 989.2 | 31 (Hot & Dry) |
| Sligo | 54.267 | -8.483 | 22 | 9.81 | 1,224.1 | 22 (Moderate & Moderate) |
| Killarney | 52.050 | -9.517 | 24 | 10.05 | 1,741.6 | 33 (Hot & Wet) |
| Shannon | 52.704 | -8.864 | 2 | 10.25 | 1,167.4 | 32 (Hot & Moderate) |
| Muineachan | 54.250 | -6.967 | 69 | 9.55 | 1,004.2 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
