# São Tomé and Príncipe (STP) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,002 km² (167,706 grid pixels; `1,354` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (0.4°N, 6.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![São Tomé and Príncipe Thermo-Pluviometric Map](../../outputs_web/stp/map_4x5.jpg)

![São Tomé and Príncipe Climate-Topography Summary](../../outputs_web/stp/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.59°C` to `26.15°C` (median `24.87°C`, mean `24.50°C`, tertiles `T1 = 24.36°C`, `T2 = 25.24°C`).
- **Annual Precipitation (BIO12):** `1121.3` to `1,965.2 mm/yr` (median `1,571.9 mm/yr`, mean `1,527.6 mm/yr`, tertiles `P1 = 1472.7 mm/yr`, `P2 = 1635.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-10 m` to `1,959 m` (median `213 m`, mean `320 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.95%` (190.0 km²).
- **Empirical Lapse Rate:** `-3.31°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.929` for BIO1 vs elevation, `r = 0.381` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 24.44 | 2.44% | 24.00 | 1,425.0 | 513.1 |
| 21 | Moderate & Dry | `#F2B980` | 122.83 | 12.25% | 24.91 | 1,371.6 | 224.4 |
| 31 | Hot & Dry | `#D95F02` | 186.87 | 18.64% | 25.57 | 1,255.9 | 75.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 119.74 | 11.94% | 23.23 | 1,573.1 | 652.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 139.49 | 13.92% | 24.84 | 1,562.1 | 204.8 |
| 32 | Hot & Moderate | `#994D32` | 74.91 | 7.47% | 25.64 | 1,562.7 | 80.2 |
| 13 | Cool & Wet | `#1C6BA0` | 189.96 | 18.95% | 22.83 | 1,687.0 | 669.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 71.82 | 7.16% | 24.77 | 1,720.5 | 240.4 |
| 33 | Hot & Wet | `#2E1E36` | 72.35 | 7.22% | 25.61 | 1,741.4 | 131.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,550.2 | 3 | 1.701 | 7.403 |
| Coldest pixel | 18.59 | 1,753.1 | 1,329 | 0.263 | 6.545 |
| Wettest pixel | 23.76 | 1,965.2 | 336 | 1.571 | 7.404 |
| Driest pixel | 25.95 | 1,121.3 | 26 | 0.409 | 6.717 |
| Highest pixel | 19.64 | 1,734.4 | 1,959 | 0.270 | 6.541 |
| Lowest pixel | 25.71 | 1,854.2 | -10 | 1.546 | 7.400 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| São Tomé | 0.338 | 6.730 | 6 | 25.85 | 1,148.4 | 31 (Hot & Dry) |
| Santo António | 1.645 | 7.412 | 171 | 25.36 | 1,747.4 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
