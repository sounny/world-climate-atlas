# Cuba (CUB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 111,067 km² (529,572 grid pixels; `147,586` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (21.6°N, 79.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cuba Thermo-Pluviometric Map](../../outputs_web/cub/map_4x5.jpg)

![Cuba Climate-Topography Summary](../../outputs_web/cub/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `16.14°C` to `27.25°C` (median `25.35°C`, mean `25.21°C`, tertiles `T1 = 25.04°C`, `T2 = 25.65°C`).
- **Annual Precipitation (BIO12):** `745.9` to `3,003.0 mm/yr` (median `1,352.2 mm/yr`, mean `1,400.5 mm/yr`, tertiles `P1 = 1284.1 mm/yr`, `P2 = 1417.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `1,824 m` (median `48 m`, mean `97 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `24.63%` (27,357.6 km²).
- **Empirical Lapse Rate:** `-5.37°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.802` for BIO1 vs elevation, `r = 0.741` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,726.29 | 1.55% | 24.75 | 1,230.5 | 85.8 |
| 21 | Moderate & Dry | `#F2B980` | 7,938.49 | 7.15% | 25.34 | 1,226.1 | 35.8 |
| 31 | Hot & Dry | `#D95F02` | 27,357.60 | 24.63% | 26.16 | 1,157.8 | 35.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 9,464.90 | 8.52% | 24.79 | 1,363.9 | 78.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 16,921.23 | 15.24% | 25.33 | 1,354.7 | 49.4 |
| 32 | Hot & Moderate | `#994D32` | 10,636.25 | 9.58% | 25.88 | 1,336.3 | 36.7 |
| 13 | Cool & Wet | `#1C6BA0` | 25,831.18 | 23.26% | 23.96 | 1,742.2 | 262.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 9,509.58 | 8.56% | 25.27 | 1,511.2 | 60.4 |
| 33 | Hot & Wet | `#2E1E36` | 1,681.62 | 1.51% | 25.92 | 1,547.1 | 52.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.25 | 965.0 | 0 | 20.044 | -75.091 |
| Coldest pixel | 16.13 | 2,588.8 | 1,707 | 19.988 | -76.836 |
| Wettest pixel | 20.99 | 3,003.0 | 917 | 20.488 | -74.847 |
| Driest pixel | 27.07 | 745.9 | 1 | 19.906 | -75.047 |
| Highest pixel | 16.45 | 2,590.6 | 1,824 | 19.993 | -76.836 |
| Lowest pixel | 25.95 | 1,226.2 | -2 | 21.626 | -77.152 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Havana | 23.134 | -82.366 | 22 | 25.45 | 1,371.4 | 22 (Moderate & Moderate) |
| Santiago de Cuba | 20.025 | -75.821 | 46 | 26.24 | 1,116.0 | 31 (Hot & Dry) |
| Camagüey | 21.381 | -77.917 | 97 | 25.24 | 1,366.9 | 22 (Moderate & Moderate) |
| Holguín | 20.887 | -76.263 | 140 | 25.57 | 1,303.4 | 22 (Moderate & Moderate) |
| Guantánamo | 20.145 | -75.206 | 53 | 26.65 | 1,135.8 | 31 (Hot & Dry) |
| Santa Clara | 22.400 | -79.967 | 126 | 24.17 | 1,678.1 | 13 (Cool & Wet) |
| Las Tunas | 20.960 | -76.954 | 88 | 25.76 | 1,336.8 | 32 (Hot & Moderate) |
| Bayamo | 20.380 | -76.643 | 56 | 26.25 | 1,362.8 | 32 (Hot & Moderate) |
| Pinar del Rio | 22.418 | -83.698 | 56 | 24.65 | 1,362.5 | 12 (Cool & Moderate) |
| Cienfuegos | 22.144 | -80.440 | 14 | 25.36 | 1,197.7 | 21 (Moderate & Dry) |
| Matanzas | 23.041 | -81.578 | 5 | 25.19 | 1,309.9 | 22 (Moderate & Moderate) |
| Ciego de Ávila | 21.840 | -78.762 | 46 | 25.35 | 1,391.8 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
