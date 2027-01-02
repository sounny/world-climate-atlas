# Austria (AUT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 83,950 km² (1,534,241 grid pixels; `146,632` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (47.6°N, 14.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Austria Thermo-Pluviometric Map](../../outputs_web/aut/map_4x5.jpg)

![Austria Climate-Topography Summary](../../outputs_web/aut/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-9.22°C` to `11.15°C` (median `7.34°C`, mean `6.21°C`, tertiles `T1 = 5.29°C`, `T2 = 8.70°C`).
- **Annual Precipitation (BIO12):** `491.9` to `3,162.6 mm/yr` (median `1,121.9 mm/yr`, mean `1,199.1 mm/yr`, tertiles `P1 = 938.9 mm/yr`, `P2 = 1363.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `112 m` to `3,688 m` (median `764 m`, mean `954 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `24.16%` (20,281.5 km²).
- **Empirical Lapse Rate:** `-5.68°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.993` for BIO1 vs elevation, `r = 0.732` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 375.47 | 0.45% | 4.11 | 881.6 | 1,389.2 |
| 21 | Moderate & Dry | `#F2B980` | 8,521.66 | 10.15% | 7.66 | 807.1 | 687.6 |
| 31 | Hot & Dry | `#D95F02` | 19,086.38 | 22.74% | 9.92 | 710.8 | 289.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 7,326.57 | 8.73% | 3.14 | 1,195.5 | 1,515.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 12,531.83 | 14.93% | 7.14 | 1,127.9 | 808.7 |
| 32 | Hot & Moderate | `#994D32` | 8,125.06 | 9.68% | 9.38 | 1,078.0 | 441.6 |
| 13 | Cool & Wet | `#1C6BA0` | 20,281.47 | 24.16% | 1.07 | 1,776.1 | 1,828.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 6,929.97 | 8.25% | 6.81 | 1,595.8 | 850.2 |
| 33 | Hot & Wet | `#2E1E36` | 772.07 | 0.92% | 9.28 | 1,502.6 | 490.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.15 | 590.8 | 117 | 47.788 | 17.053 |
| Coldest pixel | -9.22 | 1,655.6 | 3,537 | 46.888 | 10.871 |
| Wettest pixel | -3.11 | 3,162.6 | 2,440 | 47.487 | 13.645 |
| Driest pixel | 9.95 | 491.9 | 242 | 48.731 | 15.996 |
| Highest pixel | -9.19 | 1,649.7 | 3,688 | 46.888 | 10.868 |
| Lowest pixel | 11.05 | 585.7 | 112 | 47.928 | 16.829 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Vienna | 48.202 | 16.365 | 191 | 10.45 | 628.2 | 31 (Hot & Dry) |
| Linz | 48.319 | 14.289 | 263 | 10.05 | 810.6 | 31 (Hot & Dry) |
| Graz | 47.078 | 15.410 | 369 | 9.64 | 869.6 | 31 (Hot & Dry) |
| Salzburg | 47.810 | 13.040 | 421 | 8.93 | 1,449.0 | 33 (Hot & Wet) |
| Innsbruck | 47.280 | 11.410 | 570 | 9.25 | 984.7 | 32 (Hot & Moderate) |
| Klagenfurt | 46.620 | 14.310 | 446 | 10.05 | 1,079.5 | 32 (Hot & Moderate) |
| Wiener Neustadt | 47.816 | 16.250 | 266 | 10.15 | 741.3 | 31 (Hot & Dry) |
| Bregenz | 47.517 | 9.767 | 752 | 8.00 | 1,799.7 | 23 (Moderate & Wet) |
| Eisenstadt | 47.833 | 16.533 | 151 | 10.82 | 655.7 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
