# Vanuatu (VUT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 12,322 km² (117,240 grid pixels; `17,063` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.2°S, 167.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Vanuatu Thermo-Pluviometric Map](../../outputs_web/vut/map_4x5.jpg)

![Vanuatu Climate-Topography Summary](../../outputs_web/vut/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `16.42°C` to `26.65°C` (median `24.35°C`, mean `24.09°C`, tertiles `T1 = 23.77°C`, `T2 = 24.85°C`).
- **Annual Precipitation (BIO12):** `1504.5` to `5,436.1 mm/yr` (median `2,526.1 mm/yr`, mean `2,683.1 mm/yr`, tertiles `P1 = 2291.8 mm/yr`, `P2 = 2891.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,778 m` (median `214 m`, mean `282 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `15.01%` (1,850.0 km²).
- **Empirical Lapse Rate:** `-4.80°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.898` for BIO1 vs elevation, `r = 0.241` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 826.80 | 6.71% | 23.19 | 2,066.6 | 353.0 |
| 21 | Moderate & Dry | `#F2B980` | 1,430.37 | 11.61% | 24.37 | 2,073.2 | 193.6 |
| 31 | Hot & Dry | `#D95F02` | 1,850.03 | 15.01% | 25.27 | 2,025.1 | 71.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,565.74 | 12.71% | 22.54 | 2,566.8 | 525.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,408.41 | 11.43% | 24.31 | 2,521.2 | 224.1 |
| 32 | Hot & Moderate | `#994D32` | 1,133.05 | 9.20% | 25.28 | 2,566.7 | 82.3 |
| 13 | Cool & Wet | `#1C6BA0` | 1,714.66 | 13.92% | 22.27 | 3,226.9 | 623.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,268.42 | 10.29% | 24.33 | 3,497.2 | 275.1 |
| 33 | Hot & Wet | `#2E1E36` | 1,124.12 | 9.12% | 25.59 | 3,729.8 | 115.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.65 | 3,596.4 | 3 | -13.252 | 166.588 |
| Coldest pixel | 16.42 | 3,117.2 | 1,778 | -15.363 | 166.755 |
| Wettest pixel | 23.68 | 5,436.1 | 576 | -13.788 | 167.481 |
| Driest pixel | 25.89 | 1,504.5 | 6 | -16.141 | 167.193 |
| Highest pixel | 16.42 | 3,117.2 | 1,778 | -15.363 | 166.755 |
| Lowest pixel | 26.42 | 4,681.9 | 0 | -13.548 | 167.367 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Port Vila | -17.733 | 168.317 | 55 | 25.13 | 1,914.3 | 31 (Hot & Dry) |
| Luganville | -15.513 | 167.177 | 6 | 25.46 | 2,602.4 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
