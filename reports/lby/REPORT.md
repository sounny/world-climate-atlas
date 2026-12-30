# Libya (LBY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,616,061 km² (3,839,860 grid pixels; `2,123,842` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (27.0°N, 18.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Libya Thermo-Pluviometric Map](../../outputs_web/lby/map_4x5.jpg)

![Libya Climate-Topography Summary](../../outputs_web/lby/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `15.03°C` to `25.15°C` (median `22.15°C`, mean `22.03°C`, tertiles `T1 = 21.65°C`, `T2 = 22.65°C`).
- **Annual Precipitation (BIO12):** `0.8` to `797.7 mm/yr` (median `9.4 mm/yr`, mean `30.3 mm/yr`, tertiles `P1 = 4.8 mm/yr`, `P2 = 20.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-53 m` to `2,203 m` (median `458 m`, mean `415 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `26.23%` (423,839.3 km²).
- **Empirical Lapse Rate:** `-2.72°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = 0.206` for BIO1 vs elevation, `r = -0.227` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 11,633.54 | 0.72% | 21.45 | 4.0 | 576.3 |
| 21 | Moderate & Dry | `#F2B980` | 190,953.00 | 11.82% | 22.25 | 3.2 | 492.6 |
| 31 | Hot & Dry | `#D95F02` | 336,100.78 | 20.80% | 23.18 | 2.9 | 492.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 101,697.72 | 6.29% | 21.29 | 11.2 | 428.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 240,260.23 | 14.87% | 22.16 | 10.5 | 366.5 |
| 32 | Hot & Moderate | `#994D32` | 196,728.95 | 12.17% | 23.19 | 9.8 | 485.6 |
| 13 | Cool & Wet | `#1C6BA0` | 423,839.27 | 26.23% | 20.60 | 89.8 | 323.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 102,042.41 | 6.31% | 21.93 | 32.2 | 346.3 |
| 33 | Hot & Wet | `#2E1E36` | 12,805.23 | 0.79% | 22.99 | 28.9 | 443.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.15 | 19.2 | 598 | 26.208 | 9.418 |
| Coldest pixel | 15.03 | 10.4 | 2,164 | 22.089 | 19.238 |
| Wettest pixel | 16.77 | 797.7 | 500 | 32.743 | 21.614 |
| Driest pixel | 22.85 | 0.8 | 478 | 23.054 | 23.686 |
| Highest pixel | 15.44 | 11.2 | 2,203 | 21.985 | 19.143 |
| Lowest pixel | 22.35 | 20.4 | -52 | 29.225 | 20.067 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tripoli | 32.892 | 13.180 | 9 | 20.34 | 299.3 | 13 (Cool & Wet) |
| Banghazi | 32.119 | 20.065 | 7 | 20.35 | 339.3 | 13 (Cool & Wet) |
| Misrata | 32.380 | 15.100 | 6 | 20.25 | 240.3 | 13 (Cool & Wet) |
| Tubruq | 32.080 | 23.960 | 8 | 20.13 | 159.1 | 13 (Cool & Wet) |
| Az Zawiyah | 32.760 | 12.720 | 16 | 20.75 | 295.0 | 13 (Cool & Wet) |
| Zuwara | 32.934 | 12.079 | 5 | 20.65 | 217.9 | 13 (Cool & Wet) |
| Al Marj | 32.501 | 20.830 | 328 | 18.15 | 419.0 | 13 (Cool & Wet) |
| Gharyan | 32.170 | 13.020 | 704 | 18.32 | 309.6 | 13 (Cool & Wet) |
| Ajdabiya | 30.770 | 20.220 | 2 | 21.45 | 160.9 | 13 (Cool & Wet) |
| Surt | 31.210 | 16.590 | 7 | 20.65 | 222.8 | 13 (Cool & Wet) |
| Darnah | 32.765 | 22.639 | 16 | 20.21 | 299.6 | 13 (Cool & Wet) |
| Sabha | 27.033 | 14.433 | 424 | 22.95 | 9.3 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
