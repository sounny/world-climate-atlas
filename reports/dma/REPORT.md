# Dominica (DMA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 755 km² (1,970,124 grid pixels; `1,011` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.4°N, 61.4°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Dominica Thermo-Pluviometric Map](../../outputs_web/dma/map_4x5.jpg)

![Dominica Climate-Topography Summary](../../outputs_web/dma/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.76°C` to `26.15°C` (median `24.44°C`, mean `24.30°C`, tertiles `T1 = 23.94°C`, `T2 = 24.91°C`).
- **Annual Precipitation (BIO12):** `1765.0` to `3,102.9 mm/yr` (median `2,594.7 mm/yr`, mean `2,532.7 mm/yr`, tertiles `P1 = 2384.0 mm/yr`, `P2 = 2758.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `1,422 m` (median `317 m`, mean `354 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `15.54%` (117.2 km²).
- **Empirical Lapse Rate:** `-4.05°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.960` for BIO1 vs elevation, `r = 0.339` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 41.83 | 5.54% | 23.51 | 2,262.1 | 531.6 |
| 21 | Moderate & Dry | `#F2B980` | 97.59 | 12.93% | 24.45 | 2,179.2 | 336.2 |
| 31 | Hot & Dry | `#D95F02` | 112.09 | 14.86% | 25.49 | 2,048.4 | 124.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 92.44 | 12.25% | 23.00 | 2,590.8 | 627.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 60.60 | 8.03% | 24.42 | 2,595.6 | 323.4 |
| 32 | Hot & Moderate | `#994D32` | 98.46 | 13.05% | 25.45 | 2,580.2 | 114.3 |
| 13 | Cool & Wet | `#1C6BA0` | 117.23 | 15.54% | 22.91 | 2,892.7 | 642.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 93.32 | 12.37% | 24.41 | 2,867.1 | 306.7 |
| 33 | Hot & Wet | `#2E1E36` | 40.96 | 5.43% | 25.25 | 2,845.4 | 125.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,962.4 | 0 | 15.639 | -61.457 |
| Coldest pixel | 19.76 | 2,757.5 | 1,336 | 15.504 | -61.396 |
| Wettest pixel | 22.75 | 3,102.9 | 581 | 15.321 | -61.279 |
| Driest pixel | 26.04 | 1,765.0 | 0 | 15.213 | -61.374 |
| Highest pixel | 19.79 | 2,735.0 | 1,422 | 15.504 | -61.398 |
| Lowest pixel | 25.62 | 2,715.1 | -0 | 15.393 | -61.243 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Roseau | 15.301 | -61.387 | 10 | 25.93 | 1,905.8 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
