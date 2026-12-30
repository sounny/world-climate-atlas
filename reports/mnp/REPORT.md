# Northern Mariana Islands (MNP) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 504 km² (5,968 grid pixels; `881` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.0°N, 145.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Northern Mariana Islands Thermo-Pluviometric Map](../../outputs_web/mnp/map_4x5.jpg)

![Northern Mariana Islands Climate-Topography Summary](../../outputs_web/mnp/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.03°C` to `26.95°C` (median `26.45°C`, mean `26.21°C`, tertiles `T1 = 26.19°C`, `T2 = 26.61°C`).
- **Annual Precipitation (BIO12):** `1553.5` to `2,944.2 mm/yr` (median `2,175.6 mm/yr`, mean `2,220.8 mm/yr`, tertiles `P1 = 2084.4 mm/yr`, `P2 = 2277.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `887 m` (median `86 m`, mean `145 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `13.34%` (67.3 km²).
- **Empirical Lapse Rate:** `-4.53°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.949` for BIO1 vs elevation, `r = 0.135` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 66.09 | 13.10% | 25.45 | 1,930.4 | 278.7 |
| 21 | Moderate & Dry | `#F2B980` | 56.37 | 11.18% | 26.40 | 1,897.2 | 49.3 |
| 31 | Hot & Dry | `#D95F02` | 45.64 | 9.05% | 26.79 | 2,028.4 | 34.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 38.37 | 7.61% | 25.06 | 2,189.5 | 385.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 62.46 | 12.38% | 26.46 | 2,185.7 | 106.4 |
| 32 | Hot & Moderate | `#994D32` | 67.27 | 13.34% | 26.77 | 2,164.3 | 37.8 |
| 13 | Cool & Wet | `#1C6BA0` | 63.64 | 12.62% | 25.65 | 2,609.0 | 289.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 49.27 | 9.77% | 26.41 | 2,553.6 | 115.8 |
| 33 | Hot & Wet | `#2E1E36` | 55.27 | 10.96% | 26.75 | 2,443.4 | 42.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.95 | 2,085.8 | 2 | 15.241 | 145.713 |
| Coldest pixel | 23.03 | 2,084.3 | 752 | 18.772 | 145.663 |
| Wettest pixel | 25.55 | 2,944.2 | 299 | 14.147 | 145.220 |
| Driest pixel | 25.94 | 1,553.5 | 33 | 20.547 | 144.887 |
| Highest pixel | 23.17 | 2,166.7 | 887 | 18.767 | 145.674 |
| Lowest pixel | 26.32 | 1,601.3 | 0 | 20.028 | 145.228 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Capitol Hill | 15.211 | 145.751 | 219 | 25.99 | 2,290.6 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
