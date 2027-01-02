# Costa Rica (CRI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 51,193 km² (771,882 grid pixels; `62,398` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (10.0°N, 84.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Costa Rica Thermo-Pluviometric Map](../../outputs_web/cri/map_4x5.jpg)

![Costa Rica Climate-Topography Summary](../../outputs_web/cri/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.86°C` to `27.28°C` (median `24.45°C`, mean `22.82°C`, tertiles `T1 = 22.65°C`, `T2 = 25.05°C`).
- **Annual Precipitation (BIO12):** `1363.4` to `6,549.4 mm/yr` (median `3,774.4 mm/yr`, mean `3,716.1 mm/yr`, tertiles `P1 = 3266.2 mm/yr`, `P2 = 4205.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `3,736 m` (median `254 m`, mean `561 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `21.61%` (11,062.0 km²).
- **Empirical Lapse Rate:** `-5.99°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.982` for BIO1 vs elevation, `r = 0.336` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 1,542 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,851.84 | 3.62% | 20.43 | 3,006.1 | 1,111.9 |
| 21 | Moderate & Dry | `#F2B980` | 4,150.43 | 8.11% | 24.33 | 2,865.6 | 329.9 |
| 31 | Hot & Dry | `#D95F02` | 11,061.97 | 21.61% | 26.11 | 2,254.8 | 103.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 6,454.72 | 12.61% | 18.70 | 3,793.7 | 1,292.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 7,990.67 | 15.61% | 24.22 | 3,732.3 | 206.6 |
| 32 | Hot & Moderate | `#994D32` | 2,618.85 | 5.12% | 25.53 | 3,776.7 | 54.0 |
| 13 | Cool & Wet | `#1C6BA0` | 8,757.68 | 17.11% | 17.63 | 4,951.0 | 1,446.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,664.16 | 9.11% | 24.11 | 4,930.9 | 260.3 |
| 33 | Hot & Wet | `#2E1E36` | 3,642.40 | 7.12% | 25.41 | 4,742.1 | 40.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.28 | 1,831.9 | 6 | 10.248 | -85.849 |
| Coldest pixel | 3.86 | 4,645.8 | 3,708 | 9.471 | -83.505 |
| Wettest pixel | 22.77 | 6,549.4 | 549 | 9.262 | -83.651 |
| Driest pixel | 26.45 | 1,363.4 | 11 | 11.003 | -85.747 |
| Highest pixel | 4.11 | 4,716.0 | 3,736 | 9.474 | -83.498 |
| Lowest pixel | 25.65 | 4,721.4 | 0 | 10.932 | -83.664 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| San José | 9.930 | -84.079 | 1,159 | 20.54 | 2,711.7 | 11 (Cool & Dry) |
| Alajuela | 10.020 | -84.230 | 917 | 21.70 | 2,819.3 | 11 (Cool & Dry) |
| Cartago | 9.870 | -83.930 | 1,449 | 18.77 | 2,946.4 | 11 (Cool & Dry) |
| Limón | 10.000 | -83.033 | 20 | 25.54 | 3,780.2 | 32 (Hot & Moderate) |
| Liberia | 10.634 | -85.433 | 150 | 26.13 | 2,148.9 | 31 (Hot & Dry) |
| Quesada | 10.331 | -84.440 | 610 | 22.29 | 3,752.5 | 12 (Cool & Moderate) |
| Cañas | 10.430 | -85.100 | 83 | 25.99 | 2,007.1 | 31 (Hot & Dry) |
| Golfito | 8.650 | -83.150 | 328 | 23.86 | 5,426.3 | 23 (Moderate & Wet) |
| La Cruz | 11.070 | -85.630 | 235 | 25.36 | 1,773.3 | 31 (Hot & Dry) |
| Ciudad Cortés | 8.960 | -83.530 | 7 | 25.45 | 4,826.8 | 33 (Hot & Wet) |
| Sixaola | 9.520 | -82.620 | 16 | 25.35 | 3,702.3 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
