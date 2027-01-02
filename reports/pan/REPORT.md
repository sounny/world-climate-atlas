# Panama (PAN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 75,522 km² (1,067,657 grid pixels; `92,949` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.5°N, 80.1°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Panama Thermo-Pluviometric Map](../../outputs_web/pan/map_4x5.jpg)

![Panama Climate-Topography Summary](../../outputs_web/pan/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `6.01°C` to `26.95°C` (median `25.35°C`, mean `24.52°C`, tertiles `T1 = 24.66°C`, `T2 = 25.85°C`).
- **Annual Precipitation (BIO12):** `1417.5` to `6,139.6 mm/yr` (median `3,115.3 mm/yr`, mean `3,267.6 mm/yr`, tertiles `P1 = 2708.9 mm/yr`, `P2 = 3655.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-10 m` to `3,384 m` (median `150 m`, mean `310 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.49%` (16,986.3 km²).
- **Empirical Lapse Rate:** `-6.18°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.982` for BIO1 vs elevation, `r = 0.530` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,297.10 | 1.72% | 24.08 | 2,453.0 | 428.1 |
| 21 | Moderate & Dry | `#F2B980` | 7,284.24 | 9.65% | 25.45 | 2,369.8 | 177.3 |
| 31 | Hot & Dry | `#D95F02` | 16,592.82 | 21.97% | 26.25 | 2,213.1 | 50.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 6,890.59 | 9.12% | 23.65 | 3,202.9 | 458.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 11,687.59 | 15.48% | 25.31 | 3,131.9 | 167.6 |
| 32 | Hot & Moderate | `#994D32` | 6,595.90 | 8.73% | 26.13 | 3,079.3 | 45.9 |
| 13 | Cool & Wet | `#1C6BA0` | 16,986.33 | 22.49% | 21.19 | 4,468.7 | 849.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 6,202.40 | 8.21% | 25.20 | 4,262.5 | 134.3 |
| 33 | Hot & Wet | `#2E1E36` | 1,985.43 | 2.63% | 26.17 | 4,172.4 | 36.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.95 | 1,688.2 | 4 | 8.196 | -80.585 |
| Coldest pixel | 6.01 | 4,255.6 | 3,292 | 9.121 | -82.872 |
| Wettest pixel | 15.74 | 6,139.6 | 1,743 | 8.522 | -81.746 |
| Driest pixel | 26.56 | 1,417.5 | 13 | 7.955 | -80.339 |
| Highest pixel | 6.37 | 4,953.7 | 3,384 | 8.808 | -82.540 |
| Lowest pixel | 26.31 | 2,336.5 | -10 | 8.974 | -79.582 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Panama City | 8.970 | -79.535 | 11 | 26.31 | 2,210.9 | 31 (Hot & Dry) |
| Colón | 9.365 | -79.875 | 4 | 26.20 | 3,367.8 | 32 (Hot & Moderate) |
| David | 8.433 | -82.433 | 47 | 26.05 | 4,215.1 | 33 (Hot & Wet) |
| Balboa | 8.950 | -79.567 | 9 | 26.32 | 2,271.6 | 31 (Hot & Dry) |
| Santiago | 8.100 | -80.983 | 98 | 26.13 | 2,459.4 | 31 (Hot & Dry) |
| Chitré | 7.970 | -80.420 | 20 | 26.63 | 1,483.6 | 31 (Hot & Dry) |
| Penonome | 8.510 | -80.360 | 81 | 25.45 | 2,462.7 | 21 (Moderate & Dry) |
| Puerto Armuelles | 8.280 | -82.870 | 43 | 26.06 | 3,589.9 | 32 (Hot & Moderate) |
| Las Tablas | 7.760 | -80.280 | 41 | 26.45 | 1,546.2 | 31 (Hot & Dry) |
| Bocas del Toro | 9.335 | -82.248 | 10 | 25.67 | 3,563.5 | 22 (Moderate & Moderate) |
| Almirante | 9.300 | -82.400 | 8 | 25.49 | 3,220.3 | 22 (Moderate & Moderate) |
| La Palma | 8.398 | -78.140 | 19 | 26.52 | 2,084.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
