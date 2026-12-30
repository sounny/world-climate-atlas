# Guinea (GIN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 244,880 km² (2,216,324 grid pixels; `294,281` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (10.4°N, 10.9°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Guinea Thermo-Pluviometric Map](../../outputs_web/gin/map_4x5.jpg)

![Guinea Climate-Topography Summary](../../outputs_web/gin/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.37°C` to `28.95°C` (median `26.11°C`, mean `25.82°C`, tertiles `T1 = 25.35°C`, `T2 = 26.48°C`).
- **Annual Precipitation (BIO12):** `894.0` to `3,918.3 mm/yr` (median `1,672.5 mm/yr`, mean `1,789.6 mm/yr`, tertiles `P1 = 1490.4 mm/yr`, `P2 = 1922.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `1,653 m` (median `432 m`, mean `441 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `22.00%` (53,885.4 km²).
- **Empirical Lapse Rate:** `-5.04°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.780` for BIO1 vs elevation, `r = -0.073` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 7,529.50 | 3.07% | 24.83 | 1,395.8 | 679.2 |
| 21 | Moderate & Dry | `#F2B980` | 20,211.65 | 8.25% | 26.10 | 1,397.4 | 486.9 |
| 31 | Hot & Dry | `#D95F02` | 53,885.39 | 22.00% | 27.20 | 1,268.3 | 350.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 30,646.79 | 12.52% | 24.47 | 1,704.2 | 660.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 33,417.85 | 13.65% | 26.00 | 1,677.0 | 459.1 |
| 32 | Hot & Moderate | `#994D32` | 17,561.79 | 7.17% | 27.04 | 1,660.9 | 255.5 |
| 13 | Cool & Wet | `#1C6BA0` | 43,404.62 | 17.72% | 24.07 | 2,329.8 | 634.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 28,042.45 | 11.45% | 26.03 | 2,515.7 | 199.0 |
| 33 | Hot & Wet | `#2E1E36` | 10,179.47 | 4.16% | 26.80 | 2,164.1 | 90.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.95 | 1,174.9 | 172 | 12.237 | -12.095 |
| Coldest pixel | 18.37 | 2,191.7 | 1,609 | 7.662 | -8.379 |
| Wettest pixel | 23.79 | 3,918.3 | 522 | 9.702 | -13.188 |
| Driest pixel | 28.07 | 894.0 | 317 | 12.205 | -9.330 |
| Highest pixel | 18.67 | 2,246.2 | 1,653 | 7.618 | -8.413 |
| Lowest pixel | 26.35 | 3,223.7 | -1 | 9.487 | -13.368 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Conakry | 9.534 | -13.682 | 12 | 26.21 | 3,519.6 | 23 (Moderate & Wet) |
| Gueckedou | 8.554 | -10.151 | 431 | 24.81 | 2,390.3 | 13 (Cool & Wet) |
| Nzérékoré | 7.760 | -8.830 | 470 | 24.55 | 1,838.4 | 12 (Cool & Moderate) |
| Labé | 11.320 | -12.300 | 1,031 | 22.89 | 1,670.0 | 12 (Cool & Moderate) |
| Kindia | 10.060 | -12.870 | 431 | 25.17 | 2,361.2 | 13 (Cool & Wet) |
| Boké | 10.940 | -14.300 | 6 | 26.95 | 2,277.0 | 33 (Hot & Wet) |
| Kankan | 10.390 | -9.310 | 378 | 26.34 | 1,472.3 | 21 (Moderate & Dry) |
| Mamou | 10.380 | -12.100 | 783 | 23.96 | 2,054.6 | 13 (Cool & Wet) |
| Kissidougou | 9.191 | -10.120 | 518 | 25.05 | 1,999.8 | 13 (Cool & Wet) |
| Siguiri | 11.417 | -9.167 | 354 | 27.36 | 1,149.6 | 31 (Hot & Dry) |
| Macenta | 8.550 | -9.480 | 620 | 23.85 | 2,545.4 | 13 (Cool & Wet) |
| Kamsar | 10.685 | -14.605 | 4 | 26.46 | 2,313.5 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
