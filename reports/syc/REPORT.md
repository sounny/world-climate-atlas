# Seychelles (SYC) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 489 km² (2,382 grid pixels; `1,093` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (6.8°S, 51.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Seychelles Thermo-Pluviometric Map](../../outputs_web/syc/map_4x5.jpg)

![Seychelles Climate-Topography Summary](../../outputs_web/syc/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.00°C` to `26.55°C` (median `25.87°C`, mean `25.78°C`, tertiles `T1 = 25.85°C`, `T2 = 25.95°C`).
- **Annual Precipitation (BIO12):** `1030.9` to `2,945.0 mm/yr` (median `2,383.1 mm/yr`, mean `1,944.1 mm/yr`, tertiles `P1 = 1050.8 mm/yr`, `P2 = 2507.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `826 m` (median `7 m`, mean `76 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `26.07%` (127.4 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry).
- **Empirical Lapse Rate:** `-4.11°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.841` for BIO1 vs elevation, `r = 0.556` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 127.36 | 26.07% | 25.87 | 1,038.6 | 3.6 |
| 31 | Hot & Dry | `#D95F02` | 35.48 | 7.26% | 25.95 | 1,046.9 | 3.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 39.99 | 8.19% | 25.65 | 2,042.1 | 83.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 26.25 | 5.37% | 25.87 | 1,511.0 | 26.1 |
| 32 | Hot & Moderate | `#994D32` | 96.60 | 19.77% | 26.19 | 2,266.4 | 30.8 |
| 13 | Cool & Wet | `#1C6BA0` | 100.29 | 20.53% | 25.03 | 2,726.0 | 272.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 8.82 | 1.81% | 25.90 | 2,653.1 | 80.3 |
| 33 | Hot & Wet | `#2E1E36` | 53.73 | 11.00% | 26.18 | 2,666.8 | 31.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.55 | 2,142.3 | 2 | -3.716 | 55.205 |
| Coldest pixel | 23.00 | 2,898.7 | 826 | -4.644 | 55.438 |
| Wettest pixel | 25.17 | 2,945.0 | 230 | -4.644 | 55.455 |
| Driest pixel | 25.85 | 1,030.9 | 2 | -9.452 | 46.446 |
| Highest pixel | 23.00 | 2,898.7 | 826 | -4.644 | 55.438 |
| Lowest pixel | 26.32 | 2,285.7 | 0 | -4.387 | 55.241 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Victoria | -4.617 | 55.450 | 95 | 25.81 | 2,781.1 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
