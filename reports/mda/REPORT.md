# Moldova (MDA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 33,907 km² (1,803,225 grid pixels; `59,316` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (47.2°N, 28.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Moldova Thermo-Pluviometric Map](../../outputs_web/mda/map_4x5.jpg)

![Moldova Climate-Topography Summary](../../outputs_web/mda/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.45°C` to `11.65°C` (median `9.87°C`, mean `9.88°C`, tertiles `T1 = 9.61°C`, `T2 = 10.12°C`).
- **Annual Precipitation (BIO12):** `430.7` to `689.9 mm/yr` (median `558.7 mm/yr`, mean `558.8 mm/yr`, tertiles `P1 = 535.9 mm/yr`, `P2 = 579.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `431 m` (median `147 m`, mean `146 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.96%` (8,802.1 km²).
- **Empirical Lapse Rate:** `-3.50°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.793` for BIO1 vs elevation, `r = 0.723` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 305.58 | 0.90% | 9.42 | 526.5 | 159.4 |
| 21 | Moderate & Dry | `#F2B980` | 2,194.67 | 6.47% | 9.94 | 521.1 | 129.2 |
| 31 | Hot & Dry | `#D95F02` | 8,802.07 | 25.96% | 10.56 | 501.0 | 80.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,506.98 | 7.39% | 9.39 | 562.8 | 183.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,436.06 | 18.98% | 9.88 | 558.6 | 139.7 |
| 32 | Hot & Moderate | `#994D32` | 2,359.32 | 6.96% | 10.33 | 553.2 | 110.3 |
| 13 | Cool & Wet | `#1C6BA0` | 8,489.78 | 25.04% | 9.21 | 618.3 | 218.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,671.61 | 7.88% | 9.79 | 595.1 | 154.2 |
| 33 | Hot & Wet | `#2E1E36` | 140.95 | 0.42% | 10.23 | 589.3 | 104.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.65 | 459.1 | 4 | 45.596 | 28.113 |
| Coldest pixel | 8.45 | 637.2 | 349 | 48.122 | 28.071 |
| Wettest pixel | 8.65 | 689.9 | 288 | 48.451 | 27.351 |
| Driest pixel | 11.15 | 430.7 | 10 | 46.197 | 28.154 |
| Highest pixel | 8.63 | 638.1 | 431 | 47.327 | 28.011 |
| Lowest pixel | 10.85 | 482.8 | -1 | 46.421 | 30.078 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Chișinău | 47.005 | 28.858 | 60 | 10.29 | 531.0 | 31 (Hot & Dry) |
| Tiraspol | 46.853 | 29.640 | 43 | 10.38 | 518.7 | 31 (Hot & Dry) |
| Bălți | 47.759 | 27.905 | 125 | 9.90 | 565.7 | 22 (Moderate & Moderate) |
| Cahul | 45.908 | 28.194 | 51 | 11.16 | 467.4 | 31 (Hot & Dry) |
| Dubăsari | 47.263 | 29.161 | 33 | 10.25 | 505.9 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
