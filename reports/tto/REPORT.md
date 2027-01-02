# Trinidad and Tobago (TTO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 5,160 km² (1,254,899 grid pixels; `6,578` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (10.5°N, 61.3°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Trinidad and Tobago Thermo-Pluviometric Map](../../outputs_web/tto/map_4x5.jpg)

![Trinidad and Tobago Climate-Topography Summary](../../outputs_web/tto/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.06°C` to `26.41°C` (median `25.99°C`, mean `25.81°C`, tertiles `T1 = 25.91°C`, `T2 = 26.07°C`).
- **Annual Precipitation (BIO12):** `1298.4` to `2,635.7 mm/yr` (median `2,114.7 mm/yr`, mean `2,086.6 mm/yr`, tertiles `P1 = 1926.7 mm/yr`, `P2 = 2264.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `936 m` (median `48 m`, mean `88 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.26%` (1,045.5 km²).
- **Empirical Lapse Rate:** `-4.18°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.965` for BIO1 vs elevation, `r = 0.336` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 248.73 | 4.82% | 25.45 | 1,777.8 | 172.1 |
| 21 | Moderate & Dry | `#F2B980` | 425.92 | 8.25% | 26.01 | 1,808.8 | 44.6 |
| 31 | Hot & Dry | `#D95F02` | 1,045.45 | 20.26% | 26.20 | 1,715.2 | 18.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 611.10 | 11.84% | 25.32 | 2,124.2 | 191.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 706.62 | 13.69% | 26.00 | 2,104.1 | 49.8 |
| 32 | Hot & Moderate | `#994D32` | 402.37 | 7.80% | 26.15 | 2,099.7 | 28.0 |
| 13 | Cool & Wet | `#1C6BA0` | 860.28 | 16.67% | 25.18 | 2,436.4 | 203.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 587.53 | 11.39% | 25.98 | 2,385.2 | 48.7 |
| 33 | Hot & Wet | `#2E1E36` | 272.31 | 5.28% | 26.16 | 2,329.7 | 24.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.42 | 1,554.8 | 1 | 10.068 | -61.921 |
| Coldest pixel | 22.06 | 2,571.6 | 908 | 10.723 | -61.246 |
| Wettest pixel | 22.90 | 2,635.7 | 675 | 10.730 | -61.212 |
| Driest pixel | 26.28 | 1,298.4 | 19 | 10.672 | -61.764 |
| Highest pixel | 22.11 | 2,594.5 | 936 | 10.730 | -61.243 |
| Lowest pixel | 26.25 | 1,557.2 | -1 | 10.633 | -61.431 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Port-of-Spain | 10.652 | -61.517 | 4 | 26.25 | 1,441.0 | 31 (Hot & Dry) |
| San Fernando | 10.280 | -61.459 | 124 | 26.01 | 1,732.6 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
