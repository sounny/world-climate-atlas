# Indonesia (IDN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 1,895,670 km² (437,855 grid pixels; `2,274,804` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 117.3°E, parallels -8°/3°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Indonesia Thermo-Pluviometric Map](../../outputs_web/idn/map_4x5.jpg)

![Indonesia Climate-Topography Summary](../../outputs_web/idn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.49°C` to `27.85°C` (median `25.93°C`, mean `24.78°C`, tertiles `T1 = 25.06°C`, `T2 = 26.29°C`).
- **Annual Precipitation (BIO12):** `815.3` to `6,531.2 mm/yr` (median `3,043.6 mm/yr`, mean `3,232.7 mm/yr`, tertiles `P1 = 2724.1 mm/yr`, `P2 = 3433.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-17 m` to `4,454 m` (median `100 m`, mean `338 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.50%` (350,633.2 km²).
- **Empirical Lapse Rate:** `-4.98°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.989` for BIO1 vs elevation, `r = 0.428` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 56,804 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 126,108.11 | 6.65% | 22.87 | 2,214.0 | 704.0 |
| 21 | Moderate & Dry | `#F2B980` | 214,788.16 | 11.33% | 25.87 | 2,253.1 | 126.9 |
| 31 | Hot & Dry | `#D95F02` | 290,995.08 | 15.35% | 26.68 | 2,272.5 | 33.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 155,150.04 | 8.18% | 22.69 | 3,086.0 | 723.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 201,133.09 | 10.61% | 25.87 | 3,087.4 | 106.9 |
| 32 | Hot & Moderate | `#994D32` | 275,603.90 | 14.54% | 26.63 | 3,022.6 | 28.1 |
| 13 | Cool & Wet | `#1C6BA0` | 350,633.20 | 18.50% | 21.10 | 4,631.3 | 996.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 215,965.77 | 11.39% | 25.81 | 4,139.1 | 104.1 |
| 33 | Hot & Wet | `#2E1E36` | 65,292.38 | 3.44% | 26.53 | 3,876.2 | 35.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.85 | 1,057.3 | 10 | -8.277 | 123.783 |
| Coldest pixel | 4.49 | 6,507.3 | 4,412 | -4.074 | 137.168 |
| Wettest pixel | 24.35 | 6,531.2 | 353 | -5.329 | 140.711 |
| Driest pixel | 26.78 | 815.3 | 29 | -8.622 | 122.330 |
| Highest pixel | 4.73 | 6,507.3 | 4,454 | -4.056 | 137.167 |
| Lowest pixel | 26.15 | 2,232.8 | -17 | 0.555 | 117.530 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Jakarta | -6.173 | 106.828 | 8 | 26.95 | 2,313.5 | 31 (Hot & Dry) |
| Surabaya | -7.247 | 112.749 | 6 | 27.84 | 1,843.8 | 31 (Hot & Dry) |
| Bandung | -6.948 | 107.568 | 685 | 23.55 | 2,430.5 | 11 (Cool & Dry) |
| Bekasi | -6.217 | 106.972 | 18 | 26.83 | 2,561.5 | 31 (Hot & Dry) |
| Medan | 3.582 | 98.648 | 28 | 26.46 | 2,877.4 | 32 (Hot & Moderate) |
| Palembang | -2.978 | 104.748 | 8 | 26.65 | 2,970.5 | 32 (Hot & Moderate) |
| Semarang | -6.965 | 110.418 | 4 | 27.29 | 2,424.1 | 31 (Hot & Dry) |
| Makassar | -5.138 | 119.430 | 6 | 26.85 | 3,328.0 | 32 (Hot & Moderate) |
| Cilacap | -7.719 | 109.015 | 5 | 26.16 | 3,322.6 | 22 (Moderate & Moderate) |
| Bogor | -6.568 | 106.748 | 183 | 25.83 | 3,569.5 | 23 (Moderate & Wet) |
| Bandar Lampung | -5.428 | 105.268 | 89 | 26.12 | 2,380.8 | 21 (Moderate & Dry) |
| Padang | -0.958 | 100.358 | 7 | 26.74 | 5,063.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
