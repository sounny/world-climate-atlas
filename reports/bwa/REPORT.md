# Botswana (BWA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 577,875 km² (3,387,957 grid pixels; `731,894` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (22.2°S, 23.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Botswana Thermo-Pluviometric Map](../../outputs_web/bwa/map_4x5.jpg)

![Botswana Climate-Topography Summary](../../outputs_web/bwa/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `17.86°C` to `23.95°C` (median `21.86°C`, mean `21.97°C`, tertiles `T1 = 21.55°C`, `T2 = 22.55°C`).
- **Annual Precipitation (BIO12):** `191.8` to `631.9 mm/yr` (median `396.9 mm/yr`, mean `400.7 mm/yr`, tertiles `P1 = 374.5 mm/yr`, `P2 = 430.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `511 m` to `1,485 m` (median `1,019 m`, mean `1,031 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `19.25%` (111,262.1 km²).
- **Empirical Lapse Rate:** `-4.81°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.675` for BIO1 vs elevation, `r = -0.050` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 71,098.09 | 12.30% | 21.26 | 312.4 | 1,099.4 |
| 21 | Moderate & Dry | `#F2B980` | 95,228.76 | 16.48% | 21.88 | 324.6 | 1,035.7 |
| 31 | Hot & Dry | `#D95F02` | 26,297.90 | 4.55% | 22.86 | 354.1 | 895.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 66,854.71 | 11.57% | 21.02 | 398.8 | 1,102.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 67,198.75 | 11.63% | 21.97 | 395.5 | 1,008.3 |
| 32 | Hot & Moderate | `#994D32` | 58,571.62 | 10.14% | 22.98 | 404.5 | 959.0 |
| 13 | Cool & Wet | `#1C6BA0` | 54,672.11 | 9.46% | 20.40 | 463.4 | 1,126.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 26,690.71 | 4.62% | 22.06 | 489.1 | 1,059.9 |
| 33 | Hot & Wet | `#2E1E36` | 111,262.08 | 19.25% | 23.08 | 483.5 | 968.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 23.95 | 326.1 | 528 | -22.132 | 29.288 |
| Coldest pixel | 17.86 | 533.7 | 1,473 | -24.846 | 25.660 |
| Wettest pixel | 22.57 | 631.9 | 1,033 | -17.929 | 25.239 |
| Driest pixel | 21.35 | 191.8 | 853 | -26.828 | 20.646 |
| Highest pixel | 18.15 | 531.1 | 1,485 | -24.842 | 25.664 |
| Lowest pixel | 23.95 | 327.8 | 511 | -22.193 | 29.351 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Gaborone | -24.646 | 25.912 | 998 | 20.76 | 477.6 | 13 (Cool & Wet) |
| Francistown | -21.170 | 27.500 | 986 | 21.65 | 442.9 | 23 (Moderate & Wet) |
| Lobatse | -25.220 | 25.680 | 1,194 | 19.36 | 524.7 | 13 (Cool & Wet) |
| Molepolole | -24.400 | 25.510 | 1,134 | 20.20 | 462.0 | 13 (Cool & Wet) |
| Mahalapye | -23.100 | 26.820 | 1,018 | 21.42 | 479.0 | 13 (Cool & Wet) |
| Maun | -19.990 | 23.420 | 944 | 23.25 | 413.5 | 32 (Hot & Moderate) |
| Serowe | -22.390 | 26.710 | 1,135 | 20.30 | 480.6 | 13 (Cool & Wet) |
| Kanye | -24.970 | 25.340 | 1,395 | 18.30 | 524.4 | 13 (Cool & Wet) |
| Mochudi | -24.377 | 26.152 | 948 | 21.25 | 467.9 | 13 (Cool & Wet) |
| Palapye | -22.560 | 27.130 | 916 | 21.71 | 395.6 | 22 (Moderate & Moderate) |
| Tshabong | -26.009 | 22.400 | 963 | 21.45 | 298.7 | 11 (Cool & Dry) |
| Kasane | -17.810 | 25.150 | 961 | 23.11 | 566.1 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
