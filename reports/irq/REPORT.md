# Iraq (IRQ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 436,473 km² (3,063,484 grid pixels; `609,817` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (33.0°N, 43.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Iraq Thermo-Pluviometric Map](../../outputs_web/irq/map_4x5.jpg)

![Iraq Climate-Topography Summary](../../outputs_web/irq/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-0.84°C` to `26.95°C` (median `23.05°C`, mean `22.57°C`, tertiles `T1 = 21.49°C`, `T2 = 24.25°C`).
- **Annual Precipitation (BIO12):** `59.5` to `1,591.0 mm/yr` (median `129.1 mm/yr`, mean `230.1 mm/yr`, tertiles `P1 = 114.1 mm/yr`, `P2 = 169.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `3,513 m` (median `236 m`, mean `299 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `18.82%` (82,150.3 km²).
- **Empirical Lapse Rate:** `-7.71°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.925` for BIO1 vs elevation, `r = 0.636` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 32,085.71 | 7.35% | 20.17 | 100.5 | 614.2 |
| 21 | Moderate & Dry | `#F2B980` | 82,150.31 | 18.82% | 23.09 | 90.9 | 275.7 |
| 31 | Hot & Dry | `#D95F02` | 31,254.79 | 7.16% | 25.23 | 106.8 | 82.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 40,443.35 | 9.27% | 19.95 | 131.4 | 494.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 25,964.80 | 5.95% | 22.80 | 134.6 | 150.1 |
| 32 | Hot & Moderate | `#994D32` | 79,082.80 | 18.12% | 25.81 | 134.0 | 76.2 |
| 13 | Cool & Wet | `#1C6BA0` | 72,961.76 | 16.72% | 18.17 | 647.4 | 654.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 36,063.21 | 8.26% | 22.81 | 304.4 | 182.6 |
| 33 | Hot & Wet | `#2E1E36` | 36,465.85 | 8.35% | 25.50 | 241.5 | 33.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.95 | 141.9 | 1 | 30.893 | 47.346 |
| Coldest pixel | -0.84 | 1,422.6 | 3,502 | 36.739 | 44.862 |
| Wettest pixel | 11.11 | 1,591.0 | 1,839 | 35.620 | 45.705 |
| Driest pixel | 22.25 | 59.5 | 421 | 31.379 | 41.455 |
| Highest pixel | -0.76 | 1,422.0 | 3,513 | 36.743 | 44.862 |
| Lowest pixel | 26.85 | 142.2 | -3 | 30.976 | 47.298 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Baghdad | 33.341 | 44.392 | 44 | 25.15 | 159.4 | 32 (Hot & Moderate) |
| Mosul | 36.347 | 43.143 | 218 | 21.05 | 428.7 | 13 (Cool & Wet) |
| Duhok | 36.867 | 43.000 | 572 | 17.65 | 764.4 | 13 (Cool & Wet) |
| Irbil | 36.181 | 44.007 | 408 | 20.21 | 619.8 | 13 (Cool & Wet) |
| Basra | 30.515 | 47.812 | 4 | 26.85 | 152.1 | 32 (Hot & Moderate) |
| As Sulaymaniyah | 35.561 | 45.431 | 836 | 17.45 | 895.6 | 13 (Cool & Wet) |
| Najaf | 32.000 | 44.335 | 52 | 24.75 | 107.1 | 31 (Hot & Dry) |
| Kirkuk | 35.472 | 44.392 | 353 | 21.75 | 494.9 | 23 (Moderate & Wet) |
| Al Hillah | 32.472 | 44.422 | 30 | 25.47 | 116.8 | 32 (Hot & Moderate) |
| Karbala | 32.615 | 44.025 | 30 | 24.75 | 108.3 | 31 (Hot & Dry) |
| An Nasiriyah | 31.043 | 46.268 | 7 | 26.65 | 118.9 | 32 (Hot & Moderate) |
| Ad Diwaniyah | 31.989 | 44.924 | 25 | 26.15 | 113.9 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
