# Saudi Arabia (SAU) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 1,923,422 km² (2,543,797 grid pixels; `2,472,145` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (24.1°N, 44.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saudi Arabia Thermo-Pluviometric Map](../../outputs_web/sau/map_4x5.jpg)

![Saudi Arabia Climate-Topography Summary](../../outputs_web/sau/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.24°C` to `30.95°C` (median `26.03°C`, mean `25.48°C`, tertiles `T1 = 25.05°C`, `T2 = 26.85°C`).
- **Annual Precipitation (BIO12):** `7.9` to `1,592.0 mm/yr` (median `73.5 mm/yr`, mean `89.6 mm/yr`, tertiles `P1 = 51.7 mm/yr`, `P2 = 101.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-16 m` to `2,925 m` (median `650 m`, mean `638 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `23.63%` (454,425.1 km²).
- **Empirical Lapse Rate:** `-4.49°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.625` for BIO1 vs elevation, `r = 0.299` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 103,885.18 | 5.40% | 21.03 | 43.3 | 878.3 |
| 21 | Moderate & Dry | `#F2B980` | 82,827.17 | 4.31% | 26.13 | 42.9 | 702.8 |
| 31 | Hot & Dry | `#D95F02` | 454,425.09 | 23.63% | 28.15 | 43.1 | 304.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 295,999.28 | 15.39% | 21.77 | 72.7 | 884.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 216,699.42 | 11.27% | 26.19 | 80.2 | 730.9 |
| 32 | Hot & Moderate | `#994D32` | 128,445.56 | 6.68% | 27.49 | 67.9 | 398.8 |
| 13 | Cool & Wet | `#1C6BA0` | 237,303.76 | 12.34% | 23.57 | 162.1 | 922.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 331,186.20 | 17.22% | 25.77 | 134.0 | 671.9 |
| 33 | Hot & Wet | `#2E1E36` | 72,650.52 | 3.78% | 28.86 | 197.2 | 372.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.95 | 184.5 | 62 | 17.032 | 42.790 |
| Coldest pixel | 12.24 | 50.8 | 2,264 | 28.655 | 35.328 |
| Wettest pixel | 22.32 | 1,592.0 | 1,349 | 17.021 | 43.247 |
| Driest pixel | 25.80 | 7.9 | 49 | 27.944 | 34.508 |
| Highest pixel | 13.18 | 383.0 | 2,925 | 18.270 | 42.374 |
| Lowest pixel | 27.45 | 61.2 | -16 | 23.846 | 51.499 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Riyadh | 24.634 | 46.721 | 586 | 26.42 | 98.9 | 22 (Moderate & Moderate) |
| Jeddah | 21.519 | 39.217 | 20 | 28.24 | 75.0 | 32 (Hot & Moderate) |
| Makkah | 21.432 | 39.818 | 310 | 29.36 | 127.9 | 33 (Hot & Wet) |
| Medina | 24.502 | 39.578 | 600 | 27.85 | 62.9 | 32 (Hot & Moderate) |
| At Taif | 21.262 | 40.382 | 1,727 | 21.43 | 264.8 | 13 (Cool & Wet) |
| Hofuf | 25.349 | 49.586 | 156 | 26.51 | 88.8 | 22 (Moderate & Moderate) |
| Al Hillah | 23.489 | 46.756 | 732 | 26.05 | 107.9 | 23 (Moderate & Wet) |
| Tabuk | 28.384 | 36.555 | 761 | 21.58 | 25.7 | 11 (Cool & Dry) |
| Buraydah | 26.366 | 43.963 | 622 | 25.25 | 153.9 | 23 (Moderate & Wet) |
| Hail | 27.524 | 41.700 | 990 | 22.75 | 115.1 | 13 (Cool & Wet) |
| Najran | 17.506 | 44.132 | 1,306 | 24.82 | 80.0 | 12 (Cool & Moderate) |
| Al-Qatif | 26.520 | 50.011 | 5 | 26.05 | 91.5 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
