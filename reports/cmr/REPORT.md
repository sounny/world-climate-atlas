# Cameroon (CMR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 466,054 km² (1,760,830 grid pixels; `551,936` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (5.7°N, 12.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cameroon Thermo-Pluviometric Map](../../outputs_web/cmr/map_4x5.jpg)

![Cameroon Climate-Topography Summary](../../outputs_web/cmr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `6.10°C` to `29.15°C` (median `23.80°C`, mean `24.25°C`, tertiles `T1 = 23.45°C`, `T2 = 24.51°C`).
- **Annual Precipitation (BIO12):** `277.9` to `6,551.3 mm/yr` (median `1,657.3 mm/yr`, mean `1,846.3 mm/yr`, tertiles `P1 = 1530.1 mm/yr`, `P2 = 1835.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `3,963 m` (median `645 m`, mean `647 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `21.73%` (101,288.0 km²).
- **Empirical Lapse Rate:** `-5.83°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.815` for BIO1 vs elevation, `r = 0.161` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 11 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 7,266.22 | 1.56% | 23.16 | 1,486.5 | 813.1 |
| 21 | Moderate & Dry | `#F2B980` | 46,797.27 | 10.04% | 23.97 | 1,449.5 | 633.9 |
| 31 | Hot & Dry | `#D95F02` | 101,287.96 | 21.73% | 27.18 | 1,069.0 | 412.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 68,072.93 | 14.61% | 23.04 | 1,687.6 | 813.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 75,215.01 | 16.14% | 23.78 | 1,648.5 | 676.3 |
| 32 | Hot & Moderate | `#994D32` | 12,063.25 | 2.59% | 25.35 | 1,641.3 | 540.9 |
| 13 | Cool & Wet | `#1C6BA0` | 80,010.46 | 17.17% | 21.68 | 2,624.6 | 1,023.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 33,340.49 | 7.15% | 23.89 | 2,449.5 | 671.2 |
| 33 | Hot & Wet | `#2E1E36` | 42,000.24 | 9.01% | 25.38 | 2,934.2 | 168.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.15 | 330.0 | 280 | 13.073 | 14.088 |
| Coldest pixel | 6.10 | 5,178.8 | 3,963 | 4.215 | 9.172 |
| Wettest pixel | 22.59 | 6,551.3 | 634 | 4.302 | 9.074 |
| Driest pixel | 27.96 | 277.9 | 280 | 13.072 | 14.458 |
| Highest pixel | 6.10 | 5,178.8 | 3,963 | 4.215 | 9.172 |
| Lowest pixel | 26.05 | 3,125.1 | 0 | 4.778 | 8.534 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Yaoundé | 3.869 | 11.515 | 727 | 23.03 | 1,793.3 | 12 (Cool & Moderate) |
| Douala | 4.062 | 9.708 | 18 | 26.03 | 3,174.8 | 33 (Hot & Wet) |
| Bamenda | 5.960 | 10.150 | 1,239 | 20.75 | 2,627.4 | 13 (Cool & Wet) |
| Garoua | 9.300 | 13.390 | 199 | 28.51 | 999.0 | 31 (Hot & Dry) |
| Maroua | 10.596 | 14.325 | 396 | 27.55 | 818.1 | 31 (Hot & Dry) |
| Bafoussam | 5.490 | 10.410 | 1,367 | 20.87 | 1,872.9 | 13 (Cool & Wet) |
| Ngaoundéré | 7.320 | 13.580 | 1,122 | 21.84 | 1,860.4 | 13 (Cool & Wet) |
| Bertoua | 4.580 | 13.680 | 660 | 24.05 | 1,444.8 | 21 (Moderate & Dry) |
| Limbe | 4.030 | 9.190 | 52 | 25.53 | 3,981.5 | 33 (Hot & Wet) |
| Edéa | 3.800 | 10.120 | 24 | 25.87 | 2,715.0 | 33 (Hot & Wet) |
| Kumba | 4.640 | 9.440 | 242 | 24.75 | 3,195.2 | 33 (Hot & Wet) |
| Kumbo | 6.220 | 10.680 | 1,722 | 18.32 | 2,794.1 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
