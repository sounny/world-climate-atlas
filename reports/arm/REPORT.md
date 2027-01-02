# Armenia (ARM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 29,691 km² (2,386,164 grid pixels; `46,319` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (40.3°N, 44.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Armenia Thermo-Pluviometric Map](../../outputs_web/arm/map_4x5.jpg)

![Armenia Climate-Topography Summary](../../outputs_web/arm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-6.38°C` to `15.35°C` (median `5.75°C`, mean `5.96°C`, tertiles `T1 = 4.28°C`, `T2 = 7.15°C`).
- **Annual Precipitation (BIO12):** `298.4` to `1,486.0 mm/yr` (median `705.7 mm/yr`, mean `713.4 mm/yr`, tertiles `P1 = 627.4 mm/yr`, `P2 = 788.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `368 m` to `4,031 m` (median `1,900 m`, mean `1,847 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `24.54%` (7,287.4 km²).
- **Empirical Lapse Rate:** `-5.75°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.974` for BIO1 vs elevation, `r = 0.759` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 274.76 | 0.93% | 3.34 | 588.0 | 2,307.7 |
| 21 | Moderate & Dry | `#F2B980` | 2,334.78 | 7.86% | 5.92 | 582.5 | 1,916.1 |
| 31 | Hot & Dry | `#D95F02` | 7,287.35 | 24.54% | 10.84 | 480.2 | 1,137.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,554.14 | 8.60% | 2.95 | 731.0 | 2,367.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,838.43 | 16.30% | 5.74 | 706.5 | 1,865.3 |
| 32 | Hot & Moderate | `#994D32` | 2,504.32 | 8.43% | 8.39 | 682.0 | 1,371.8 |
| 13 | Cool & Wet | `#1C6BA0` | 7,067.99 | 23.81% | 1.60 | 953.2 | 2,524.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,723.59 | 9.17% | 5.42 | 860.9 | 1,820.2 |
| 33 | Hot & Wet | `#2E1E36` | 105.32 | 0.35% | 7.64 | 815.0 | 1,416.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.35 | 349.3 | 369 | 38.879 | 46.545 |
| Coldest pixel | -6.38 | 1,486.0 | 3,893 | 40.521 | 44.195 |
| Wettest pixel | -6.38 | 1,486.0 | 3,893 | 40.521 | 44.195 |
| Driest pixel | 15.01 | 298.4 | 529 | 38.889 | 46.263 |
| Highest pixel | -5.82 | 1,473.8 | 4,031 | 40.523 | 44.195 |
| Lowest pixel | 15.27 | 350.5 | 368 | 38.878 | 46.545 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Yerevan | 40.183 | 44.512 | 1,000 | 12.41 | 446.7 | 31 (Hot & Dry) |
| Gyumri | 40.789 | 43.847 | 1,540 | 7.62 | 696.6 | 32 (Hot & Moderate) |
| Vanadzor | 40.813 | 44.488 | 1,319 | 8.34 | 685.2 | 32 (Hot & Moderate) |
| Kapan | 39.202 | 46.415 | 754 | 12.17 | 518.0 | 31 (Hot & Dry) |
| Gavarr | 40.359 | 45.127 | 1,961 | 5.52 | 673.1 | 22 (Moderate & Moderate) |
| Artashat | 39.954 | 44.551 | 829 | 13.25 | 438.3 | 31 (Hot & Dry) |
| Ashtarak | 40.302 | 44.359 | 1,157 | 11.39 | 447.9 | 31 (Hot & Dry) |
| Ijevan | 40.876 | 45.149 | 734 | 12.45 | 585.0 | 31 (Hot & Dry) |
| Yeghegnadzor | 39.761 | 45.333 | 1,222 | 10.80 | 399.8 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
