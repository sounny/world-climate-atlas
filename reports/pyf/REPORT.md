# French Polynesia (PYF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 4,022 km² (4,970 grid pixels; `10,203` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.7°S, 145.3°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![French Polynesia Thermo-Pluviometric Map](../../outputs_web/pyf/map_4x5.jpg)

![French Polynesia Climate-Topography Summary](../../outputs_web/pyf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.54°C` to `26.45°C` (median `25.14°C`, mean `24.67°C`, tertiles `T1 = 24.34°C`, `T2 = 25.66°C`).
- **Annual Precipitation (BIO12):** `1271.6` to `5,369.3 mm/yr` (median `2,342.4 mm/yr`, mean `2,598.3 mm/yr`, tertiles `P1 = 1959.7 mm/yr`, `P2 = 2953.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `1,515 m` (median `104 m`, mean `217 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.72%` (793.1 km²).
- **Empirical Lapse Rate:** `-5.12°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.804` for BIO1 vs elevation, `r = 0.471` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 140.00 | 3.48% | 23.49 | 1,843.8 | 386.5 |
| 21 | Moderate & Dry | `#F2B980` | 407.86 | 10.14% | 25.18 | 1,682.9 | 134.8 |
| 31 | Hot & Dry | `#D95F02` | 793.07 | 19.72% | 26.08 | 1,749.5 | 23.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 415.15 | 10.32% | 23.35 | 2,381.9 | 372.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 496.88 | 12.35% | 25.02 | 2,408.4 | 166.7 |
| 32 | Hot & Moderate | `#994D32` | 428.09 | 10.64% | 26.04 | 2,258.6 | 26.5 |
| 13 | Cool & Wet | `#1C6BA0` | 785.78 | 19.54% | 22.56 | 3,831.0 | 549.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 435.38 | 10.82% | 25.03 | 3,575.2 | 140.5 |
| 33 | Hot & Wet | `#2E1E36` | 119.77 | 2.98% | 25.81 | 3,332.6 | 33.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.45 | 1,522.2 | 0 | -8.946 | -139.512 |
| Coldest pixel | 18.54 | 3,711.6 | 1,428 | -17.698 | -149.526 |
| Wettest pixel | 22.58 | 5,369.3 | 267 | -22.458 | -151.360 |
| Driest pixel | 26.24 | 1,271.6 | 57 | -8.930 | -140.224 |
| Highest pixel | 20.07 | 3,834.2 | 1,515 | -17.601 | -149.498 |
| Lowest pixel | 23.65 | 2,119.9 | -0 | -23.063 | -134.904 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Papeete | -17.533 | -149.567 | 10 | 25.55 | 2,674.1 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
