# Jordan (JOR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 89,189 km² (2,477,365 grid pixels; `122,892` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (31.2°N, 36.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Jordan Thermo-Pluviometric Map](../../outputs_web/jor/map_4x5.jpg)

![Jordan Climate-Topography Summary](../../outputs_web/jor/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.08°C` to `25.55°C` (median `18.89°C`, mean `18.86°C`, tertiles `T1 = 18.40°C`, `T2 = 19.35°C`).
- **Annual Precipitation (BIO12):** `21.4` to `750.7 mm/yr` (median `83.8 mm/yr`, mean `122.8 mm/yr`, tertiles `P1 = 61.2 mm/yr`, `P2 = 109.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-427 m` to `1,782 m` (median `793 m`, mean `767 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `21.08%` (18,797.6 km²).
- **Empirical Lapse Rate:** `-5.13°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.804` for BIO1 vs elevation, `r = -0.329` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,520.25 | 3.95% | 17.60 | 47.3 | 1,103.1 |
| 21 | Moderate & Dry | `#F2B980` | 11,141.96 | 12.49% | 18.93 | 45.3 | 903.7 |
| 31 | Hot & Dry | `#D95F02` | 15,067.34 | 16.89% | 20.12 | 47.9 | 702.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 7,411.64 | 8.31% | 17.74 | 81.6 | 958.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 11,366.40 | 12.74% | 18.92 | 90.1 | 777.0 |
| 32 | Hot & Moderate | `#994D32` | 10,951.44 | 12.28% | 19.67 | 78.6 | 646.4 |
| 13 | Cool & Wet | `#1C6BA0` | 18,797.62 | 21.08% | 17.22 | 232.9 | 859.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 6,351.98 | 7.12% | 18.70 | 176.2 | 731.1 |
| 33 | Hot & Wet | `#2E1E36` | 4,579.95 | 5.14% | 22.26 | 344.6 | 13.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.55 | 235.2 | -395 | 31.187 | 35.473 |
| Coldest pixel | 13.08 | 270.2 | 1,688 | 30.411 | 35.497 |
| Wettest pixel | 16.59 | 750.7 | 839 | 32.330 | 35.678 |
| Driest pixel | 24.35 | 21.4 | 0 | 29.367 | 34.959 |
| Highest pixel | 15.10 | 51.0 | 1,782 | 29.308 | 35.433 |
| Lowest pixel | 23.79 | 425.9 | -427 | 31.759 | 35.561 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Amman | 31.952 | 35.931 | 780 | 16.90 | 351.2 | 13 (Cool & Wet) |
| Az Zarqa | 32.070 | 36.100 | 593 | 18.08 | 198.7 | 13 (Cool & Wet) |
| Irbid | 32.550 | 35.850 | 568 | 17.48 | 424.1 | 13 (Cool & Wet) |
| As Salt | 32.039 | 35.727 | 817 | 16.39 | 707.2 | 13 (Cool & Wet) |
| Al Aqabah | 29.527 | 35.078 | 910 | 18.78 | 40.2 | 21 (Moderate & Dry) |
| Al Karak | 31.185 | 35.705 | 997 | 17.26 | 395.4 | 13 (Cool & Wet) |
| Al Mafraq | 32.283 | 36.233 | 678 | 17.27 | 240.2 | 13 (Cool & Wet) |
| Ma'an | 30.192 | 35.736 | 1,104 | 17.35 | 87.1 | 12 (Cool & Moderate) |
| At Tafilah | 30.833 | 35.600 | 977 | 16.93 | 334.5 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
