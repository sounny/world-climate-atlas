# Iceland (ISL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 102,239 km² (1,684,827 grid pixels; `286,185` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (65.0°N, 18.6°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Iceland Thermo-Pluviometric Map](../../outputs_web/isl/map_4x5.jpg)

![Iceland Climate-Topography Summary](../../outputs_web/isl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-7.75°C` to `7.04°C` (median `1.32°C`, mean `1.19°C`, tertiles `T1 = 0.51°C`, `T2 = 2.15°C`).
- **Annual Precipitation (BIO12):** `495.2` to `6,543.1 mm/yr` (median `1,471.6 mm/yr`, mean `1,682.7 mm/yr`, tertiles `P1 = 1173.8 mm/yr`, `P2 = 1826.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,061 m` (median `476 m`, mean `506 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `14.37%` (14,692.7 km²).
- **Empirical Lapse Rate:** `-5.49°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.948` for BIO1 vs elevation, `r = 0.356` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 42 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 9,129.23 | 8.93% | -0.51 | 1,009.8 | 777.5 |
| 21 | Moderate & Dry | `#F2B980` | 13,845.22 | 13.54% | 1.30 | 895.9 | 461.0 |
| 31 | Hot & Dry | `#D95F02` | 11,105.29 | 10.86% | 2.96 | 910.2 | 133.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 10,257.80 | 10.03% | -0.73 | 1,470.9 | 807.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 10,005.06 | 9.79% | 1.33 | 1,472.5 | 419.8 |
| 32 | Hot & Moderate | `#994D32` | 13,816.88 | 13.51% | 3.77 | 1,504.9 | 133.8 |
| 13 | Cool & Wet | `#1C6BA0` | 14,692.71 | 14.37% | -2.20 | 2,884.0 | 1,045.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 10,067.26 | 9.85% | 1.29 | 2,457.4 | 536.8 |
| 33 | Hot & Wet | `#2E1E36` | 9,319.77 | 9.12% | 3.91 | 2,423.0 | 185.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 7.04 | 1,501.4 | 10 | 63.097 | -12.055 |
| Coldest pixel | -7.75 | 2,401.6 | 1,946 | 64.628 | -17.559 |
| Wettest pixel | -5.95 | 6,543.1 | 1,836 | 64.004 | -16.609 |
| Driest pixel | 3.60 | 495.2 | 38 | 65.346 | -20.192 |
| Highest pixel | -5.64 | 5,661.8 | 2,061 | 64.014 | -16.684 |
| Lowest pixel | 1.66 | 1,545.4 | -1 | 65.871 | -21.333 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Reykjavík | 64.144 | -21.936 | 18 | 4.93 | 1,297.0 | 32 (Hot & Moderate) |
| Akureyri | 65.667 | -18.100 | 77 | 3.33 | 678.8 | 31 (Hot & Dry) |
| Keflavík | 64.017 | -22.567 | 20 | 5.25 | 1,296.3 | 32 (Hot & Moderate) |
| Selfoss | 63.933 | -20.997 | 19 | 5.20 | 1,791.9 | 32 (Hot & Moderate) |
| Sauðárkrókur | 65.746 | -19.639 | 2 | 3.45 | 657.9 | 31 (Hot & Dry) |
| Ísafjörður | 66.083 | -23.150 | 472 | 0.13 | 1,987.7 | 13 (Cool & Wet) |
| Egilsstaðir | 65.267 | -14.395 | 42 | 3.16 | 1,422.6 | 32 (Hot & Moderate) |
| Borgarnes | 64.570 | -21.862 | 0 | 4.28 | 1,595.8 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
