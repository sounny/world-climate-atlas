# Czechia (CZE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 78,844 km² (2,007,000 grid pixels; `143,320` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (49.7°N, 15.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Czechia Thermo-Pluviometric Map](../../outputs_web/cze/map_4x5.jpg)

![Czechia Climate-Topography Summary](../../outputs_web/cze/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.58°C` to `10.55°C` (median `8.17°C`, mean `8.07°C`, tertiles `T1 = 7.72°C`, `T2 = 8.57°C`).
- **Annual Precipitation (BIO12):** `471.3` to `1,721.4 mm/yr` (median `681.6 mm/yr`, mean `718.7 mm/yr`, tertiles `P1 = 627.2 mm/yr`, `P2 = 742.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `49 m` to `1,574 m` (median `442 m`, mean `453 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `24.17%` (19,054.8 km²).
- **Empirical Lapse Rate:** `-5.47°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.935` for BIO1 vs elevation, `r = 0.715` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 920.08 | 1.17% | 7.53 | 599.5 | 544.9 |
| 21 | Moderate & Dry | `#F2B980` | 7,479.95 | 9.49% | 8.24 | 582.1 | 435.7 |
| 31 | Hot & Dry | `#D95F02` | 17,881.25 | 22.68% | 9.31 | 568.7 | 267.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 6,306.45 | 8.00% | 7.36 | 694.6 | 570.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 12,895.66 | 16.36% | 8.16 | 682.0 | 451.7 |
| 32 | Hot & Moderate | `#994D32` | 7,079.13 | 8.98% | 8.90 | 670.6 | 307.9 |
| 13 | Cool & Wet | `#1C6BA0` | 19,054.75 | 24.17% | 6.70 | 933.3 | 667.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 5,905.67 | 7.49% | 8.08 | 819.3 | 419.6 |
| 33 | Hot & Wet | `#2E1E36` | 1,320.90 | 1.68% | 8.83 | 793.1 | 286.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 10.55 | 524.9 | 159 | 48.779 | 16.848 |
| Coldest pixel | 1.58 | 1,548.3 | 1,499 | 50.729 | 15.686 |
| Wettest pixel | 3.95 | 1,721.4 | 1,228 | 48.980 | 13.420 |
| Driest pixel | 8.66 | 471.3 | 345 | 50.112 | 13.661 |
| Highest pixel | 1.97 | 1,433.5 | 1,574 | 50.736 | 15.740 |
| Lowest pixel | 9.10 | 611.2 | 49 | 50.563 | 13.718 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Prague | 50.087 | 14.423 | 209 | 9.63 | 524.1 | 31 (Hot & Dry) |
| Ostrava | 49.830 | 18.250 | 229 | 9.16 | 730.0 | 32 (Hot & Moderate) |
| Brno | 49.200 | 16.610 | 216 | 9.69 | 496.5 | 31 (Hot & Dry) |
| Pizen | 49.740 | 13.360 | 333 | 8.77 | 519.6 | 31 (Hot & Dry) |
| Zlín | 49.230 | 17.650 | 273 | 9.46 | 689.7 | 32 (Hot & Moderate) |
| Pardubice | 50.040 | 15.760 | 220 | 9.35 | 595.1 | 31 (Hot & Dry) |
| Liberec | 50.800 | 15.080 | 458 | 7.00 | 1,081.1 | 13 (Cool & Wet) |
| Olomouc | 49.587 | 17.257 | 215 | 9.15 | 610.5 | 31 (Hot & Dry) |
| České Budějovice | 48.980 | 14.460 | 386 | 9.05 | 604.4 | 31 (Hot & Dry) |
| Hradec Králové | 50.206 | 15.812 | 233 | 9.15 | 620.1 | 31 (Hot & Dry) |
| Usti Nad Labem | 50.663 | 14.081 | 137 | 9.05 | 597.1 | 31 (Hot & Dry) |
| Jihlava | 49.400 | 15.583 | 519 | 7.75 | 657.0 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
