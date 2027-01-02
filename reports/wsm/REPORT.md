# Samoa (WSM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 2,853 km² (743,289 grid pixels; `3,744` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.7°S, 172.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Samoa Thermo-Pluviometric Map](../../outputs_web/wsm/map_4x5.jpg)

![Samoa Climate-Topography Summary](../../outputs_web/wsm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `16.55°C` to `26.94°C` (median `25.08°C`, mean `24.35°C`, tertiles `T1 = 24.19°C`, `T2 = 25.71°C`).
- **Annual Precipitation (BIO12):** `2470.1` to `5,717.6 mm/yr` (median `4,058.7 mm/yr`, mean `4,076.4 mm/yr`, tertiles `P1 = 3715.6 mm/yr`, `P2 = 4386.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,845 m` (median `243 m`, mean `379 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.11%` (716.5 km²).
- **Empirical Lapse Rate:** `-5.38°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.994` for BIO1 vs elevation, `r = 0.470` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 29.66 | 1.04% | 23.68 | 3,601.7 | 531.2 |
| 21 | Moderate & Dry | `#F2B980` | 204.98 | 7.18% | 25.27 | 3,477.0 | 223.8 |
| 31 | Hot & Dry | `#D95F02` | 716.52 | 25.11% | 26.14 | 3,285.6 | 50.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 342.18 | 11.99% | 21.86 | 4,168.6 | 841.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 441.44 | 15.47% | 25.02 | 4,002.6 | 241.9 |
| 32 | Hot & Moderate | `#994D32` | 167.55 | 5.87% | 26.01 | 3,967.3 | 60.6 |
| 13 | Cool & Wet | `#1C6BA0` | 579.32 | 20.30% | 21.83 | 4,743.2 | 845.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 304.75 | 10.68% | 24.93 | 4,997.2 | 275.5 |
| 33 | Hot & Wet | `#2E1E36` | 67.09 | 2.35% | 25.97 | 4,912.2 | 57.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.94 | 2,470.1 | 1 | -13.516 | -172.804 |
| Coldest pixel | 16.55 | 4,546.5 | 1,780 | -13.630 | -172.471 |
| Wettest pixel | 24.85 | 5,717.6 | 327 | -14.013 | -171.463 |
| Driest pixel | 26.94 | 2,470.1 | 1 | -13.516 | -172.804 |
| Highest pixel | 16.63 | 4,501.4 | 1,845 | -13.618 | -172.486 |
| Lowest pixel | 26.32 | 3,384.7 | 0 | -13.442 | -172.358 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Apia | -13.836 | -171.769 | 4 | 26.33 | 4,111.8 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
