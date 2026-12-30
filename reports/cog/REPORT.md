# Republic of the Congo (COG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 341,743 km² (2,204,625 grid pixels; `403,240` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (0.8°S, 15.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Republic of the Congo Thermo-Pluviometric Map](../../outputs_web/cog/map_4x5.jpg)

![Republic of the Congo Climate-Topography Summary](../../outputs_web/cog/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `21.45°C` to `26.35°C` (median `24.57°C`, mean `24.45°C`, tertiles `T1 = 24.18°C`, `T2 = 24.92°C`).
- **Annual Precipitation (BIO12):** `1060.0` to `2,704.9 mm/yr` (median `1,717.6 mm/yr`, mean `1,714.6 mm/yr`, tertiles `P1 = 1661.4 mm/yr`, `P2 = 1763.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `977 m` (median `400 m`, mean `419 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `20.34%` (69,519.5 km²).
- **Empirical Lapse Rate:** `-3.50°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.777` for BIO1 vs elevation, `r = 0.596` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 24,172.53 | 7.07% | 23.90 | 1,560.5 | 473.8 |
| 21 | Moderate & Dry | `#F2B980` | 54,020.18 | 15.81% | 24.58 | 1,526.0 | 364.0 |
| 31 | Hot & Dry | `#D95F02` | 35,721.52 | 10.45% | 25.19 | 1,482.3 | 296.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 20,222.21 | 5.92% | 23.77 | 1,713.3 | 499.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 31,394.99 | 9.19% | 24.56 | 1,712.6 | 395.4 |
| 32 | Hot & Moderate | `#994D32` | 62,296.88 | 18.23% | 25.23 | 1,718.6 | 326.5 |
| 13 | Cool & Wet | `#1C6BA0` | 69,519.49 | 20.34% | 23.40 | 1,963.2 | 593.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 28,499.06 | 8.34% | 24.53 | 1,841.0 | 417.1 |
| 33 | Hot & Wet | `#2E1E36` | 15,895.83 | 4.65% | 25.20 | 1,787.9 | 334.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.35 | 1,769.8 | 286 | -1.906 | 16.446 |
| Coldest pixel | 21.45 | 2,564.4 | 889 | -1.905 | 12.483 |
| Wettest pixel | 23.27 | 2,704.9 | 654 | -2.437 | 15.455 |
| Driest pixel | 25.07 | 1,060.0 | 200 | -4.356 | 13.187 |
| Highest pixel | 21.94 | 1,837.8 | 977 | 1.844 | 13.991 |
| Lowest pixel | 24.64 | 1,194.8 | 0 | -4.942 | 11.947 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Brazzaville | -4.257 | 15.283 | 286 | 25.55 | 1,563.6 | 31 (Hot & Dry) |
| Pointe-Noire | -4.770 | 11.880 | 11 | 24.75 | 1,413.8 | 21 (Moderate & Dry) |
| Loubomo | -4.180 | 12.670 | 362 | 23.75 | 1,345.5 | 11 (Cool & Dry) |
| Kayes | -4.180 | 13.280 | 178 | 25.27 | 1,092.9 | 31 (Hot & Dry) |
| Owando | -0.480 | 15.920 | 314 | 25.25 | 1,672.7 | 32 (Hot & Moderate) |
| Mossendjo | -2.940 | 12.720 | 469 | 23.58 | 1,769.1 | 13 (Cool & Wet) |
| Ouésso | 1.610 | 16.050 | 347 | 25.05 | 1,578.8 | 31 (Hot & Dry) |
| Sibiti | -3.690 | 13.350 | 507 | 23.28 | 1,709.8 | 12 (Cool & Moderate) |
| Madingou | -4.164 | 13.554 | 210 | 25.18 | 1,128.1 | 31 (Hot & Dry) |
| Gamboma | -1.879 | 15.850 | 340 | 25.30 | 1,665.6 | 32 (Hot & Moderate) |
| Impfondo | 1.640 | 18.040 | 331 | 25.57 | 1,575.3 | 31 (Hot & Dry) |
| Kinkala | -4.356 | 14.762 | 443 | 24.24 | 1,662.7 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
