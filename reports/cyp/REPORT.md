# Cyprus (CYP) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 5,720 km² (1,250,037 grid pixels; `8,504` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (34.9°N, 33.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cyprus Thermo-Pluviometric Map](../../outputs_web/cyp/map_4x5.jpg)

![Cyprus Climate-Topography Summary](../../outputs_web/cyp/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `9.57°C` to `21.05°C` (median `18.79°C`, mean `18.36°C`, tertiles `T1 = 17.86°C`, `T2 = 19.52°C`).
- **Annual Precipitation (BIO12):** `341.2` to `993.3 mm/yr` (median `556.4 mm/yr`, mean `581.3 mm/yr`, tertiles `P1 = 472.1 mm/yr`, `P2 = 643.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `1,944 m` (median `326 m`, mean `403 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `26.14%` (1,495.3 km²).
- **Empirical Lapse Rate:** `-5.58°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.973` for BIO1 vs elevation, `r = 0.589` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.54 | 0.01% | 17.82 | 464.8 | 576.6 |
| 21 | Moderate & Dry | `#F2B980` | 410.74 | 7.18% | 19.15 | 443.9 | 329.0 |
| 31 | Hot & Dry | `#D95F02` | 1,495.35 | 26.14% | 20.12 | 402.6 | 134.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 616.56 | 10.78% | 16.87 | 588.6 | 688.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 897.62 | 15.69% | 18.72 | 546.0 | 346.7 |
| 32 | Hot & Moderate | `#994D32` | 392.45 | 6.86% | 19.88 | 536.4 | 94.2 |
| 13 | Cool & Wet | `#1C6BA0` | 1,289.52 | 22.54% | 15.96 | 789.3 | 796.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 598.27 | 10.46% | 18.56 | 745.8 | 282.5 |
| 33 | Hot & Wet | `#2E1E36` | 18.84 | 0.33% | 19.61 | 670.2 | 58.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 21.05 | 345.9 | 6 | 34.971 | 33.654 |
| Coldest pixel | 9.57 | 780.7 | 1,929 | 34.938 | 32.862 |
| Wettest pixel | 16.76 | 993.3 | 581 | 34.938 | 32.421 |
| Driest pixel | 20.98 | 341.2 | 0 | 34.950 | 33.650 |
| Highest pixel | 9.67 | 777.4 | 1,944 | 34.937 | 32.864 |
| Lowest pixel | 20.74 | 456.0 | -3 | 34.639 | 32.984 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Nicosia | 35.167 | 33.367 | 146 | 20.17 | 386.3 | 31 (Hot & Dry) |
| Lemosos | 34.675 | 33.033 | 13 | 20.73 | 448.1 | 31 (Hot & Dry) |
| Larnaka | 34.917 | 33.636 | 7 | 20.85 | 344.9 | 31 (Hot & Dry) |
| Paphos | 34.756 | 32.422 | 20 | 19.93 | 549.7 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
