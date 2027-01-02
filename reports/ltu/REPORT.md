# Lithuania (LTU) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 65,019 km² (2,788,528 grid pixels; `133,992` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (55.3°N, 23.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Lithuania Thermo-Pluviometric Map](../../outputs_web/ltu/map_4x5.jpg)

![Lithuania Climate-Topography Summary](../../outputs_web/ltu/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `5.76°C` to `8.05°C` (median `6.85°C`, mean `6.88°C`, tertiles `T1 = 6.68°C`, `T2 = 7.05°C`).
- **Annual Precipitation (BIO12):** `591.3` to `924.7 mm/yr` (median `699.3 mm/yr`, mean `712.1 mm/yr`, tertiles `P1 = 676.8 mm/yr`, `P2 = 723.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `305 m` (median `104 m`, mean `106 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `15.61%` (10,149.0 km²).
- **Empirical Lapse Rate:** `-4.00°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.793` for BIO1 vs elevation, `r = 0.054` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 4,302.22 | 6.62% | 6.52 | 653.9 | 133.8 |
| 21 | Moderate & Dry | `#F2B980` | 7,451.10 | 11.46% | 6.87 | 634.8 | 79.9 |
| 31 | Hot & Dry | `#D95F02` | 9,919.78 | 15.26% | 7.22 | 646.6 | 76.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 7,221.87 | 11.11% | 6.49 | 702.7 | 145.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 7,473.81 | 11.49% | 6.85 | 701.2 | 111.9 |
| 32 | Hot & Moderate | `#994D32` | 6,977.47 | 10.73% | 7.20 | 695.1 | 93.3 |
| 13 | Cool & Wet | `#1C6BA0` | 10,149.01 | 15.61% | 6.47 | 773.8 | 159.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,793.85 | 7.37% | 6.82 | 794.0 | 115.5 |
| 33 | Hot & Wet | `#2E1E36` | 6,730.29 | 10.35% | 7.40 | 819.9 | 39.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 8.05 | 828.0 | 6 | 55.398 | 21.045 |
| Coldest pixel | 5.76 | 777.3 | 284 | 55.287 | 26.280 |
| Wettest pixel | 7.05 | 924.7 | 99 | 55.754 | 21.545 |
| Driest pixel | 6.95 | 591.3 | 54 | 56.028 | 23.897 |
| Highest pixel | 5.97 | 770.8 | 305 | 54.543 | 25.486 |
| Lowest pixel | 7.75 | 841.8 | -1 | 55.398 | 21.388 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Vilnius | 54.683 | 25.317 | 140 | 6.63 | 683.5 | 12 (Cool & Moderate) |
| Kaunas | 54.950 | 23.880 | 87 | 7.24 | 673.0 | 31 (Hot & Dry) |
| Klaipėda | 55.720 | 21.120 | 13 | 7.85 | 830.3 | 33 (Hot & Wet) |
| Šiauliai | 55.939 | 23.325 | 108 | 6.65 | 632.5 | 11 (Cool & Dry) |
| Panevežys | 55.740 | 24.370 | 56 | 7.15 | 637.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
