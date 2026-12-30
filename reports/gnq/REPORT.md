# Equatorial Guinea (GNQ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 26,971 km² (400,404 grid pixels; `32,248` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (1.7°N, 10.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Equatorial Guinea Thermo-Pluviometric Map](../../outputs_web/gnq/map_4x5.jpg)

![Equatorial Guinea Climate-Topography Summary](../../outputs_web/gnq/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `11.48°C` to `26.05°C` (median `23.10°C`, mean `23.34°C`, tertiles `T1 = 22.75°C`, `T2 = 23.56°C`).
- **Annual Precipitation (BIO12):** `1059.5` to `5,778.0 mm/yr` (median `3,039.9 mm/yr`, mean `2,990.2 mm/yr`, tertiles `P1 = 2409.1 mm/yr`, `P2 = 3376.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `2,953 m` (median `571 m`, mean `485 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `24.07%` (6,491.5 km²).
- **Empirical Lapse Rate:** `-4.76°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.963` for BIO1 vs elevation, `r = -0.171` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,504.48 | 5.58% | 22.64 | 2,289.0 | 691.9 |
| 21 | Moderate & Dry | `#F2B980` | 6,491.52 | 24.07% | 23.10 | 2,028.0 | 607.6 |
| 31 | Hot & Dry | `#D95F02` | 994.36 | 3.69% | 23.74 | 1,905.2 | 472.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,129.75 | 15.31% | 22.40 | 2,854.2 | 679.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 974.90 | 3.61% | 23.17 | 2,837.9 | 482.2 |
| 32 | Hot & Moderate | `#994D32` | 3,885.71 | 14.41% | 25.13 | 3,121.0 | 99.6 |
| 13 | Cool & Wet | `#1C6BA0` | 3,134.78 | 11.62% | 21.52 | 4,066.8 | 798.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,745.29 | 6.47% | 23.11 | 4,111.9 | 451.8 |
| 33 | Hot & Wet | `#2E1E36` | 4,110.29 | 15.24% | 24.66 | 3,781.0 | 165.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.05 | 2,706.3 | 10 | 3.788 | 8.715 |
| Coldest pixel | 11.48 | 4,794.3 | 2,618 | 3.579 | 8.762 |
| Wettest pixel | 22.38 | 5,778.0 | 736 | 3.588 | 8.669 |
| Driest pixel | 25.32 | 1,059.5 | 6 | -1.457 | 5.621 |
| Highest pixel | 12.44 | 4,663.1 | 2,953 | 3.588 | 8.762 |
| Lowest pixel | 25.75 | 3,797.2 | 0 | 3.544 | 8.585 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Malabo | 3.750 | 8.783 | 34 | 26.00 | 2,520.6 | 32 (Hot & Moderate) |
| Bata | 1.870 | 9.770 | 13 | 25.75 | 2,879.8 | 32 (Hot & Moderate) |
| Ebebiyín | 2.153 | 11.330 | 567 | 23.61 | 1,531.1 | 31 (Hot & Dry) |
| Luba | 3.450 | 8.550 | 146 | 25.34 | 3,771.0 | 33 (Hot & Wet) |
| Evinayong | 1.450 | 10.567 | 681 | 22.38 | 2,850.5 | 12 (Cool & Moderate) |
| Mongomo | 1.634 | 11.317 | 634 | 23.20 | 1,811.9 | 21 (Moderate & Dry) |
| Calatrava | 1.116 | 9.419 | 15 | 25.60 | 3,336.8 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
