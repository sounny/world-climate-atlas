# Heard Island and McDonald Islands (HMD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Antarctica  
**Mapped Area:** 363 km² (291,730 grid pixels; `844` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (53.1°S, 73.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Heard Island and McDonald Islands Thermo-Pluviometric Map](../../outputs_web/hmd/map_4x5.jpg)

![Heard Island and McDonald Islands Climate-Topography Summary](../../outputs_web/hmd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-11.44°C` to `1.79°C` (median `-0.38°C`, mean `-1.26°C`, tertiles `T1 = -1.78°C`, `T2 = 0.65°C`).
- **Annual Precipitation (BIO12):** `827.9` to `3,284.5 mm/yr` (median `1,794.9 mm/yr`, mean `1,843.2 mm/yr`, tertiles `P1 = 1578.0 mm/yr`, `P2 = 2019.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-10 m` to `2,737 m` (median `415 m`, mean `577 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `28.90%` (104.9 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-4.86°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.997` for BIO1 vs elevation, `r = 0.934` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 18.46 | 5.09% | 0.28 | 1,488.4 | 270.2 |
| 31 | Hot & Dry | `#D95F02` | 102.49 | 28.25% | 1.33 | 1,299.1 | 63.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 16.08 | 4.43% | -2.32 | 1,949.4 | 773.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 86.41 | 23.82% | -0.46 | 1,793.9 | 421.6 |
| 32 | Hot & Moderate | `#994D32` | 18.46 | 5.09% | 1.07 | 1,673.5 | 115.1 |
| 13 | Cool & Wet | `#1C6BA0` | 104.87 | 28.90% | -4.99 | 2,450.9 | 1,313.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 16.08 | 4.43% | -1.16 | 2,109.1 | 579.1 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 1.79 | 849.0 | 2 | -53.040 | 72.609 |
| Coldest pixel | -11.44 | 3,278.6 | 2,673 | -53.105 | 73.520 |
| Wettest pixel | -10.23 | 3,284.5 | 2,332 | -53.088 | 73.504 |
| Driest pixel | 1.74 | 827.9 | 0 | -53.052 | 72.603 |
| Highest pixel | -11.23 | 3,253.1 | 2,737 | -53.104 | 73.518 |
| Lowest pixel | 1.67 | 991.3 | -10 | -53.133 | 73.726 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
