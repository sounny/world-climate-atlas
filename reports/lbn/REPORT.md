# Lebanon (LBN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 10,239 km² (1,871,002 grid pixels; `14,897` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (33.9°N, 35.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Lebanon Thermo-Pluviometric Map](../../outputs_web/lbn/map_4x5.jpg)

![Lebanon Climate-Topography Summary](../../outputs_web/lbn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.77°C` to `20.45°C` (median `14.95°C`, mean `14.43°C`, tertiles `T1 = 13.21°C`, `T2 = 16.38°C`).
- **Annual Precipitation (BIO12):** `331.0` to `1,606.2 mm/yr` (median `923.8 mm/yr`, mean `917.7 mm/yr`, tertiles `P1 = 743.7 mm/yr`, `P2 = 1071.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `3,080 m` (median `960 m`, mean `1,002 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `17.81%` (1,823.3 km²).
- **Empirical Lapse Rate:** `-5.98°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.985` for BIO1 vs elevation, `r = -0.263` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,236.28 | 12.07% | 10.92 | 607.7 | 1,706.0 |
| 21 | Moderate & Dry | `#F2B980` | 1,643.59 | 16.05% | 14.82 | 624.4 | 1,033.9 |
| 31 | Hot & Dry | `#D95F02` | 533.24 | 5.21% | 17.30 | 522.8 | 627.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,333.86 | 13.03% | 10.14 | 911.5 | 1,688.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,022.65 | 9.99% | 14.87 | 907.8 | 873.2 |
| 32 | Hot & Moderate | `#994D32` | 1,056.61 | 10.32% | 18.41 | 942.2 | 277.2 |
| 13 | Cool & Wet | `#1C6BA0` | 842.96 | 8.23% | 9.64 | 1,254.5 | 1,737.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 746.89 | 7.29% | 14.89 | 1,236.0 | 872.8 |
| 33 | Hot & Wet | `#2E1E36` | 1,823.27 | 17.81% | 18.24 | 1,217.6 | 306.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 20.45 | 909.4 | 0 | 34.538 | 35.987 |
| Coldest pixel | 1.77 | 1,161.0 | 3,048 | 34.297 | 36.112 |
| Wettest pixel | 16.96 | 1,606.2 | 520 | 34.213 | 35.720 |
| Driest pixel | 8.90 | 331.0 | 2,187 | 34.137 | 36.566 |
| Highest pixel | 1.87 | 1,161.2 | 3,080 | 34.301 | 36.115 |
| Lowest pixel | 19.64 | 1,008.5 | -0 | 33.550 | 35.363 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Beirut | 33.874 | 35.508 | 51 | 19.83 | 1,027.4 | 32 (Hot & Moderate) |
| Ṭarābulus | 34.438 | 35.832 | 13 | 20.32 | 1,070.6 | 32 (Hot & Moderate) |
| Saida | 33.563 | 35.369 | 11 | 19.58 | 1,013.3 | 32 (Hot & Moderate) |
| Nabatiye et Tahta | 33.383 | 35.450 | 414 | 17.17 | 1,094.8 | 33 (Hot & Wet) |
| Zahlé | 33.850 | 35.904 | 1,042 | 14.21 | 719.4 | 21 (Moderate & Dry) |
| B'abda | 33.833 | 35.533 | 117 | 19.35 | 1,071.3 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
