# South Georgia and the South Sandwich Islands (SGS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Antarctica  
**Mapped Area:** 4,115 km² (27,056 grid pixels; `9,437` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (54.7°S, 35.9°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![South Georgia and the South Sandwich Islands Thermo-Pluviometric Map](../../outputs_web/sgs/map_4x5.jpg)

![South Georgia and the South Sandwich Islands Climate-Topography Summary](../../outputs_web/sgs/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-12.18°C` to `2.15°C` (median `-1.41°C`, mean `-1.80°C`, tertiles `T1 = -2.40°C`, `T2 = -0.61°C`).
- **Annual Precipitation (BIO12):** `921.0` to `6,367.7 mm/yr` (median `3,139.5 mm/yr`, mean `3,240.2 mm/yr`, tertiles `P1 = 2735.2 mm/yr`, `P2 = 3597.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `2,775 m` (median `363 m`, mean `459 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.68%` (974.3 km²).
- **Empirical Lapse Rate:** `-4.46°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.864` for BIO1 vs elevation, `r = 0.818` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 12 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 187.38 | 4.55% | -3.47 | 1,809.3 | 215.7 |
| 21 | Moderate & Dry | `#F2B980` | 281.69 | 6.85% | -1.25 | 2,371.2 | 230.9 |
| 31 | Hot & Dry | `#D95F02` | 902.70 | 21.94% | 0.32 | 2,325.8 | 81.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 210.05 | 5.10% | -3.56 | 3,266.6 | 705.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 696.15 | 16.92% | -1.37 | 3,172.8 | 365.0 |
| 32 | Hot & Moderate | `#994D32` | 465.42 | 11.31% | -0.09 | 3,050.7 | 216.3 |
| 13 | Cool & Wet | `#1C6BA0` | 974.34 | 23.68% | -4.40 | 4,452.4 | 1,023.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 393.78 | 9.57% | -1.71 | 3,964.5 | 533.6 |
| 33 | Hot & Wet | `#2E1E36` | 3.65 | 0.09% | -0.51 | 3,629.0 | 345.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 2.15 | 1,102.6 | 0 | -53.651 | -41.810 |
| Coldest pixel | -12.18 | 5,506.9 | 2,750 | -54.444 | -36.553 |
| Wettest pixel | -11.91 | 6,367.7 | 2,647 | -54.448 | -36.553 |
| Driest pixel | 0.75 | 921.0 | 4 | -55.017 | -34.629 |
| Highest pixel | -12.01 | 6,181.5 | 2,775 | -54.441 | -36.559 |
| Lowest pixel | 1.65 | 958.6 | 0 | -53.945 | -38.958 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Grytviken | -54.281 | -36.508 | 26 | -0.10 | 2,615.2 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
