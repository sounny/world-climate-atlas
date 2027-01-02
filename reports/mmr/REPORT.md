# Myanmar (MMR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 670,659 km² (849,820 grid pixels; `852,063` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (21.1°N, 96.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Myanmar Thermo-Pluviometric Map](../../outputs_web/mmr/map_4x5.jpg)

![Myanmar Climate-Topography Summary](../../outputs_web/mmr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-7.44°C` to `28.15°C` (median `24.28°C`, mean `23.33°C`, tertiles `T1 = 22.62°C`, `T2 = 25.67°C`).
- **Annual Precipitation (BIO12):** `666.5` to `6,551.6 mm/yr` (median `2,140.1 mm/yr`, mean `2,432.9 mm/yr`, tertiles `P1 = 1739.0 mm/yr`, `P2 = 2754.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `5,506 m` (median `358 m`, mean `581 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `13.89%` (93,157.7 km²).
- **Empirical Lapse Rate:** `-6.58°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.967` for BIO1 vs elevation, `r = -0.053` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 414 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 62,586.51 | 9.33% | 20.91 | 1,515.4 | 1,109.1 |
| 21 | Moderate & Dry | `#F2B980` | 67,809.28 | 10.11% | 24.19 | 1,409.8 | 563.7 |
| 31 | Hot & Dry | `#D95F02` | 93,157.67 | 13.89% | 26.66 | 1,164.6 | 164.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 91,324.41 | 13.62% | 18.88 | 2,137.4 | 1,312.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 88,462.85 | 13.19% | 24.31 | 2,156.5 | 348.1 |
| 32 | Hot & Moderate | `#994D32` | 43,765.41 | 6.53% | 26.76 | 2,340.8 | 70.1 |
| 13 | Cool & Wet | `#1C6BA0` | 69,641.75 | 10.38% | 17.66 | 3,630.3 | 1,284.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 67,280.54 | 10.03% | 24.19 | 3,861.4 | 299.0 |
| 33 | Hot & Wet | `#2E1E36` | 86,630.38 | 12.92% | 26.70 | 3,828.9 | 42.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.15 | 734.1 | 58 | 21.559 | 95.343 |
| Coldest pixel | -7.44 | 2,126.5 | 5,506 | 28.368 | 97.486 |
| Wettest pixel | 25.44 | 6,551.6 | 228 | 13.844 | 98.125 |
| Driest pixel | 28.05 | 666.5 | 63 | 21.358 | 95.259 |
| Highest pixel | -7.44 | 2,126.5 | 5,506 | 28.368 | 97.486 |
| Lowest pixel | 25.45 | 4,226.7 | -0 | 21.021 | 92.279 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Naypyidaw | 19.768 | 96.117 | 134 | 26.28 | 1,326.0 | 31 (Hot & Dry) |
| Yangon | 16.785 | 96.165 | 12 | 27.35 | 2,790.8 | 33 (Hot & Wet) |
| Mandalay | 21.972 | 96.083 | 80 | 27.35 | 1,000.4 | 31 (Hot & Dry) |
| Mawlamyine | 16.500 | 97.670 | 10 | 27.25 | 4,203.9 | 33 (Hot & Wet) |
| Bago | 17.320 | 96.515 | 7 | 27.15 | 3,084.8 | 33 (Hot & Wet) |
| Myeik | 12.454 | 98.612 | 25 | 27.17 | 4,113.4 | 33 (Hot & Wet) |
| Pathein | 16.770 | 94.750 | 5 | 26.65 | 2,922.2 | 33 (Hot & Wet) |
| Monywa | 22.105 | 95.150 | 75 | 27.66 | 827.9 | 31 (Hot & Dry) |
| Hinthada | 17.648 | 95.468 | 14 | 27.11 | 2,194.0 | 32 (Hot & Moderate) |
| Sittwe | 20.140 | 92.880 | 8 | 26.05 | 4,758.7 | 33 (Hot & Wet) |
| Letpadan | 17.782 | 95.742 | 17 | 27.25 | 2,288.6 | 32 (Hot & Moderate) |
| Myingyan | 21.462 | 95.391 | 78 | 27.96 | 733.6 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
