# Puerto Rico (PRI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 8,971 km² (553,501 grid pixels; `11,695` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.2°N, 66.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Puerto Rico Thermo-Pluviometric Map](../../outputs_web/pri/map_4x5.jpg)

![Puerto Rico Climate-Topography Summary](../../outputs_web/pri/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.17°C` to `26.65°C` (median `25.27°C`, mean `24.90°C`, tertiles `T1 = 24.65°C`, `T2 = 25.72°C`).
- **Annual Precipitation (BIO12):** `991.2` to `3,197.4 mm/yr` (median `1,949.3 mm/yr`, mean `1,908.1 mm/yr`, tertiles `P1 = 1795.0 mm/yr`, `P2 = 2101.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `1,307 m` (median `162 m`, mean `235 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `22.53%` (2,021.1 km²).
- **Empirical Lapse Rate:** `-5.03°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.980` for BIO1 vs elevation, `r = 0.533` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 311.05 | 3.47% | 23.99 | 1,638.5 | 378.9 |
| 21 | Moderate & Dry | `#F2B980` | 658.28 | 7.34% | 25.28 | 1,444.4 | 158.8 |
| 31 | Hot & Dry | `#D95F02` | 2,021.08 | 22.53% | 26.14 | 1,428.4 | 36.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 862.19 | 9.61% | 23.67 | 1,958.2 | 449.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,511.18 | 16.84% | 25.28 | 1,959.7 | 157.3 |
| 32 | Hot & Moderate | `#994D32` | 617.01 | 6.88% | 25.94 | 1,922.9 | 44.6 |
| 13 | Cool & Wet | `#1C6BA0` | 1,817.16 | 20.26% | 23.15 | 2,342.2 | 552.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 820.93 | 9.15% | 25.14 | 2,285.7 | 180.3 |
| 33 | Hot & Wet | `#2E1E36` | 352.35 | 3.93% | 25.91 | 2,275.6 | 23.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.65 | 1,348.5 | 12 | 18.029 | -67.029 |
| Coldest pixel | 19.17 | 2,529.9 | 1,232 | 18.163 | -66.571 |
| Wettest pixel | 21.28 | 3,197.4 | 953 | 18.312 | -65.795 |
| Driest pixel | 26.15 | 991.2 | 0 | 17.884 | -66.530 |
| Highest pixel | 19.86 | 2,475.3 | 1,307 | 18.173 | -66.591 |
| Lowest pixel | 26.11 | 1,954.5 | -2 | 18.091 | -65.520 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| San Juan | 18.440 | -66.130 | 4 | 26.25 | 1,642.8 | 31 (Hot & Dry) |
| Mayagüez | 18.201 | -67.140 | 24 | 26.42 | 1,728.1 | 31 (Hot & Dry) |
| Ponce | 18.000 | -66.617 | 10 | 26.20 | 1,122.1 | 31 (Hot & Dry) |
| Arecibo | 18.440 | -66.730 | 80 | 25.66 | 1,911.0 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
