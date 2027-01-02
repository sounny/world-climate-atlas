# Australia (AUS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 7,697,206 km² (1,659,168 grid pixels; `10,054,779` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 134.5°E, parallels -47°/-17°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Australia Thermo-Pluviometric Map](../../outputs_web/aus/map_4x5.jpg)

![Australia Climate-Topography Summary](../../outputs_web/aus/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.44°C` to `29.38°C` (median `22.43°C`, mean `22.02°C`, tertiles `T1 = 20.40°C`, `T2 = 24.45°C`).
- **Annual Precipitation (BIO12):** `135.2` to `4,468.7 mm/yr` (median `377.3 mm/yr`, mean `503.7 mm/yr`, tertiles `P1 = 299.3 mm/yr`, `P2 = 523.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-16 m` to `2,069 m` (median `243 m`, mean `274 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `19.06%` (1,467,252.5 km²).
- **Empirical Lapse Rate:** `-10.59°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.194` for BIO1 vs elevation, `r = -0.043` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 894,910.20 | 11.63% | 18.88 | 243.7 | 213.1 |
| 21 | Moderate & Dry | `#F2B980` | 1,467,252.46 | 19.06% | 22.35 | 231.7 | 269.4 |
| 31 | Hot & Dry | `#D95F02` | 203,572.56 | 2.64% | 25.20 | 267.4 | 250.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 822,278.95 | 10.68% | 17.44 | 383.6 | 229.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 681,715.95 | 8.86% | 22.62 | 367.9 | 397.0 |
| 32 | Hot & Moderate | `#994D32` | 1,061,740.33 | 13.79% | 25.99 | 403.2 | 306.0 |
| 13 | Cool & Wet | `#1C6BA0` | 848,546.08 | 11.02% | 15.61 | 830.6 | 397.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 416,766.82 | 5.41% | 22.26 | 797.7 | 310.5 |
| 33 | Hot & Wet | `#2E1E36` | 1,300,422.33 | 16.89% | 26.73 | 948.0 | 172.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.38 | 810.2 | 6 | -15.695 | 127.847 |
| Coldest pixel | 3.44 | 1,332.6 | 292 | -54.741 | 158.825 |
| Wettest pixel | 21.53 | 4,468.7 | 378 | -17.398 | 145.868 |
| Driest pixel | 23.06 | 135.2 | 157 | -25.350 | 135.435 |
| Highest pixel | 3.50 | 1,722.5 | 2,069 | -36.491 | 148.261 |
| Lowest pixel | 21.64 | 152.2 | -16 | -27.878 | 137.042 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Canberra | -35.283 | 149.129 | 562 | 13.10 | 673.1 | 13 (Cool & Wet) |
| Sydney | -33.871 | 151.213 | 28 | 17.80 | 1,100.1 | 13 (Cool & Wet) |
| Melbourne | -37.818 | 144.973 | 21 | 14.49 | 638.2 | 13 (Cool & Wet) |
| Brisbane | -27.453 | 153.033 | 28 | 20.05 | 1,051.1 | 13 (Cool & Wet) |
| Perth | -31.953 | 115.838 | 24 | 18.54 | 779.3 | 13 (Cool & Wet) |
| Adelaide | -34.933 | 138.598 | 44 | 16.21 | 709.2 | 13 (Cool & Wet) |
| Newcastle | -32.929 | 151.770 | 18 | 18.38 | 1,232.5 | 13 (Cool & Wet) |
| Cranbourne | -38.100 | 145.283 | 44 | 14.33 | 768.4 | 13 (Cool & Wet) |
| Wollongong | -34.415 | 150.890 | 16 | 17.37 | 1,166.1 | 13 (Cool & Wet) |
| Geelong | -38.167 | 144.396 | 5 | 14.42 | 550.5 | 13 (Cool & Wet) |
| Cairns | -16.888 | 145.763 | 5 | 24.12 | 1,961.9 | 23 (Moderate & Wet) |
| Townsville | -19.250 | 146.770 | 5 | 24.43 | 1,080.9 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
