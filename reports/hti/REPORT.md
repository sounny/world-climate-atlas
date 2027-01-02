# Haiti (HTI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 27,115 km² (1,790,117 grid pixels; `34,954` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.9°N, 72.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Haiti Thermo-Pluviometric Map](../../outputs_web/hti/map_4x5.jpg)

![Haiti Climate-Topography Summary](../../outputs_web/hti/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.81°C` to `27.85°C` (median `25.02°C`, mean `24.47°C`, tertiles `T1 = 24.00°C`, `T2 = 25.77°C`).
- **Annual Precipitation (BIO12):** `356.5` to `2,469.4 mm/yr` (median `1,267.3 mm/yr`, mean `1,286.4 mm/yr`, tertiles `P1 = 1095.8 mm/yr`, `P2 = 1455.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `2,652 m` (median `315 m`, mean `404 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `22.73%` (6,163.1 km²).
- **Empirical Lapse Rate:** `-6.20°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.973` for BIO1 vs elevation, `r = 0.418` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 809.30 | 2.98% | 20.79 | 901.6 | 1,015.4 |
| 21 | Moderate & Dry | `#F2B980` | 2,065.80 | 7.62% | 25.11 | 840.7 | 340.2 |
| 31 | Hot & Dry | `#D95F02` | 6,163.11 | 22.73% | 26.65 | 856.8 | 99.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,321.07 | 8.56% | 21.98 | 1,313.3 | 841.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 3,944.95 | 14.55% | 25.02 | 1,272.9 | 315.1 |
| 32 | Hot & Moderate | `#994D32` | 2,772.17 | 10.22% | 26.30 | 1,228.5 | 90.6 |
| 13 | Cool & Wet | `#1C6BA0` | 5,907.82 | 21.79% | 22.02 | 1,767.3 | 774.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 3,027.46 | 11.17% | 24.80 | 1,671.8 | 261.2 |
| 33 | Hot & Wet | `#2E1E36` | 102.92 | 0.38% | 25.96 | 1,517.6 | 85.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.85 | 1,058.0 | 20 | 18.646 | -72.045 |
| Coldest pixel | 10.81 | 1,216.4 | 2,612 | 18.362 | -71.972 |
| Wettest pixel | 20.34 | 2,469.4 | 1,093 | 19.796 | -72.496 |
| Driest pixel | 27.13 | 356.5 | 0 | 19.624 | -73.366 |
| Highest pixel | 10.91 | 1,222.4 | 2,652 | 18.361 | -71.976 |
| Lowest pixel | 27.05 | 832.2 | -4 | 19.370 | -72.654 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Port-au-Prince | 18.543 | -72.338 | 25 | 27.03 | 1,257.3 | 32 (Hot & Moderate) |
| Cap-Haïtien | 19.759 | -72.213 | 125 | 24.94 | 1,931.6 | 23 (Moderate & Wet) |
| Les Cayes | 18.200 | -73.750 | 5 | 26.45 | 950.1 | 31 (Hot & Dry) |
| Gonaïves | 19.450 | -72.683 | 5 | 27.05 | 795.9 | 31 (Hot & Dry) |
| Port-De-Paix | 19.932 | -72.829 | 25 | 26.00 | 1,131.3 | 32 (Hot & Moderate) |
| Jacmel | 18.235 | -72.537 | 22 | 26.39 | 1,008.0 | 31 (Hot & Dry) |
| Jérémie | 18.634 | -74.118 | 94 | 26.09 | 1,310.7 | 32 (Hot & Moderate) |
| Hinche | 19.143 | -72.004 | 236 | 25.77 | 1,005.4 | 21 (Moderate & Dry) |
| Fort-Liberté | 19.666 | -71.845 | 1 | 26.29 | 1,164.0 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
