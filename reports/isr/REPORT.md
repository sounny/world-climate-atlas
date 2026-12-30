# Israel (ISR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 22,158 km² (724,738 grid pixels; `31,160` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (31.5°N, 35.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Israel Thermo-Pluviometric Map](../../outputs_web/isr/map_4x5.jpg)

![Israel Climate-Topography Summary](../../outputs_web/isr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `6.26°C` to `25.50°C` (median `19.75°C`, mean `19.71°C`, tertiles `T1 = 19.27°C`, `T2 = 20.17°C`).
- **Annual Precipitation (BIO12):** `17.2` to `1,263.4 mm/yr` (median `247.8 mm/yr`, mean `348.4 mm/yr`, tertiles `P1 = 140.8 mm/yr`, `P2 = 499.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-427 m` to `2,355 m` (median `260 m`, mean `284 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `14.23%` (3,152.1 km²).
- **Empirical Lapse Rate:** `-6.72°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.854` for BIO1 vs elevation, `r = -0.079` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,900.19 | 13.09% | 18.30 | 88.7 | 612.1 |
| 21 | Moderate & Dry | `#F2B980` | 1,873.87 | 8.46% | 19.69 | 69.2 | 414.8 |
| 31 | Hot & Dry | `#D95F02` | 2,611.82 | 11.79% | 21.57 | 77.1 | 177.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,333.64 | 6.02% | 18.88 | 252.6 | 489.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 3,117.81 | 14.07% | 19.74 | 272.9 | 250.3 |
| 32 | Hot & Moderate | `#994D32` | 2,934.43 | 13.24% | 21.79 | 311.6 | -34.2 |
| 13 | Cool & Wet | `#1C6BA0` | 3,152.05 | 14.23% | 17.38 | 760.7 | 510.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,394.20 | 10.81% | 19.77 | 636.8 | 119.5 |
| 33 | Hot & Wet | `#2E1E36` | 1,839.66 | 8.30% | 20.41 | 601.2 | 29.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.50 | 208.3 | -399 | 31.137 | 35.458 |
| Coldest pixel | 6.26 | 968.4 | 2,354 | 33.353 | 35.805 |
| Wettest pixel | 17.89 | 1,263.4 | 442 | 33.098 | 35.212 |
| Driest pixel | 23.47 | 17.3 | 130 | 29.500 | 34.908 |
| Highest pixel | 6.26 | 968.4 | 2,354 | 33.353 | 35.805 |
| Lowest pixel | 25.35 | 246.0 | -427 | 31.330 | 35.423 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Jerusalem | 31.778 | 35.207 | 780 | 16.75 | 643.1 | 13 (Cool & Wet) |
| Tel Aviv | 32.082 | 34.768 | 17 | 20.58 | 645.6 | 33 (Hot & Wet) |
| Haifa | 32.822 | 34.978 | 119 | 19.63 | 732.7 | 23 (Moderate & Wet) |
| Beer Sheva | 31.250 | 34.830 | 292 | 19.61 | 272.6 | 22 (Moderate & Moderate) |
| Nazareth | 32.704 | 35.295 | 371 | 18.30 | 691.5 | 13 (Cool & Wet) |
| Ramla | 31.917 | 34.867 | 75 | 20.15 | 651.9 | 23 (Moderate & Wet) |
| Al Qunaytirah | 33.126 | 35.824 | 940 | 14.69 | 801.3 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
