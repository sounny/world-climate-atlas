# Burkina Faso (BFA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 272,947 km² (2,193,685 grid pixels; `329,004` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.3°N, 1.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Burkina Faso Thermo-Pluviometric Map](../../outputs_web/bfa/map_4x5.jpg)

![Burkina Faso Climate-Topography Summary](../../outputs_web/bfa/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `25.17°C` to `30.35°C` (median `28.47°C`, mean `28.45°C`, tertiles `T1 = 28.25°C`, `T2 = 28.75°C`).
- **Annual Precipitation (BIO12):** `288.0` to `1,341.1 mm/yr` (median `785.6 mm/yr`, mean `773.6 mm/yr`, tertiles `P1 = 695.6 mm/yr`, `P2 = 876.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `140 m` to `733 m` (median `294 m`, mean `298 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.60%` (69,877.7 km²).
- **Empirical Lapse Rate:** `-6.57°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.718` for BIO1 vs elevation, `r = 0.287` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,484.12 | 0.91% | 28.16 | 667.7 | 339.7 |
| 21 | Moderate & Dry | `#F2B980` | 35,732.69 | 13.09% | 28.50 | 608.3 | 310.4 |
| 31 | Hot & Dry | `#D95F02` | 52,765.45 | 19.33% | 29.20 | 491.8 | 281.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 14,361.76 | 5.26% | 28.07 | 807.2 | 324.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 44,093.73 | 16.15% | 28.48 | 785.2 | 290.3 |
| 32 | Hot & Moderate | `#994D32` | 32,526.78 | 11.92% | 29.08 | 782.8 | 247.2 |
| 13 | Cool & Wet | `#1C6BA0` | 69,877.73 | 25.60% | 27.60 | 1,013.3 | 336.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 14,616.83 | 5.36% | 28.41 | 915.9 | 272.6 |
| 33 | Hot & Wet | `#2E1E36` | 6,487.84 | 2.38% | 29.07 | 913.3 | 230.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.35 | 298.4 | 248 | 15.037 | -0.211 |
| Coldest pixel | 25.17 | 1,328.0 | 730 | 10.760 | -5.420 |
| Wettest pixel | 25.36 | 1,341.1 | 667 | 10.748 | -5.410 |
| Driest pixel | 30.35 | 288.0 | 246 | 15.011 | -0.179 |
| Highest pixel | 25.17 | 1,331.5 | 733 | 10.757 | -5.420 |
| Lowest pixel | 29.35 | 862.5 | 140 | 11.036 | 0.946 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Ouagadougou | 12.372 | -1.527 | 298 | 28.30 | 720.8 | 22 (Moderate & Moderate) |
| Bobo Dioulasso | 11.180 | -4.290 | 408 | 27.16 | 1,079.6 | 13 (Cool & Wet) |
| Koudougou | 12.251 | -2.370 | 296 | 28.09 | 833.4 | 12 (Cool & Moderate) |
| Ouahigouya | 13.570 | -2.420 | 335 | 28.35 | 621.4 | 21 (Moderate & Dry) |
| Banfora | 10.630 | -4.760 | 298 | 27.63 | 960.9 | 13 (Cool & Wet) |
| Dédougou | 12.455 | -3.464 | 304 | 28.55 | 829.3 | 22 (Moderate & Moderate) |
| Kaya | 13.090 | -1.090 | 336 | 28.45 | 646.9 | 21 (Moderate & Dry) |
| Tenkodogo | 11.780 | -0.370 | 296 | 28.45 | 836.8 | 22 (Moderate & Moderate) |
| Dori | 14.034 | -0.028 | 279 | 29.55 | 435.4 | 31 (Hot & Dry) |
| Réo | 12.334 | -2.467 | 300 | 27.92 | 814.9 | 12 (Cool & Moderate) |
| Fada Ngourma | 12.055 | 0.361 | 299 | 28.65 | 792.1 | 22 (Moderate & Moderate) |
| Koupéla | 12.177 | -0.356 | 300 | 28.49 | 751.1 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
