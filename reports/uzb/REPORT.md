# Uzbekistan (UZB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 447,557 km² (1,302,950 grid pixels; `703,114` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (41.8°N, 63.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Uzbekistan Thermo-Pluviometric Map](../../outputs_web/uzb/map_4x5.jpg)

![Uzbekistan Climate-Topography Summary](../../outputs_web/uzb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-9.41°C` to `19.55°C` (median `13.25°C`, mean `13.11°C`, tertiles `T1 = 12.35°C`, `T2 = 14.48°C`).
- **Annual Precipitation (BIO12):** `87.4` to `2,171.1 mm/yr` (median `136.7 mm/yr`, mean `228.5 mm/yr`, tertiles `P1 = 125.2 mm/yr`, `P2 = 172.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-31 m` to `4,339 m` (median `197 m`, mean `356 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `18.15%` (81,214.6 km²).
- **Empirical Lapse Rate:** `-5.68°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.625` for BIO1 vs elevation, `r = 0.919` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 40,738.86 | 9.10% | 11.30 | 113.6 | 54.9 |
| 21 | Moderate & Dry | `#F2B980` | 81,214.59 | 18.15% | 13.27 | 113.7 | 151.6 |
| 31 | Hot & Dry | `#D95F02` | 27,232.29 | 6.08% | 14.99 | 109.5 | 170.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 66,537.74 | 14.87% | 11.28 | 141.9 | 138.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 38,986.69 | 8.71% | 13.26 | 133.9 | 190.9 |
| 32 | Hot & Moderate | `#994D32` | 43,660.97 | 9.76% | 15.94 | 143.8 | 221.2 |
| 13 | Cool & Wet | `#1C6BA0` | 39,612.19 | 8.85% | 7.20 | 777.5 | 1,595.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 31,281.06 | 6.99% | 13.51 | 402.0 | 674.8 |
| 33 | Hot & Wet | `#2E1E36` | 78,292.48 | 17.49% | 15.95 | 269.4 | 379.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.55 | 193.1 | 292 | 37.420 | 66.799 |
| Coldest pixel | -9.41 | 1,644.8 | 4,166 | 42.213 | 71.250 |
| Wettest pixel | -7.68 | 2,171.1 | 3,857 | 42.260 | 70.949 |
| Driest pixel | 15.25 | 87.4 | -13 | 42.078 | 63.115 |
| Highest pixel | -8.30 | 1,620.3 | 4,339 | 38.894 | 68.180 |
| Lowest pixel | 14.85 | 109.8 | -31 | 41.318 | 56.028 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tashkent | 41.304 | 69.269 | 459 | 13.45 | 471.7 | 23 (Moderate & Wet) |
| Fargona | 40.390 | 71.780 | 571 | 15.56 | 235.2 | 33 (Hot & Wet) |
| Namangan | 41.000 | 71.670 | 444 | 15.84 | 257.3 | 33 (Hot & Wet) |
| Samarkand | 39.670 | 66.945 | 697 | 13.25 | 372.8 | 23 (Moderate & Wet) |
| Andijan | 40.790 | 72.340 | 488 | 15.55 | 288.6 | 33 (Hot & Wet) |
| Shahrisabz | 39.062 | 66.832 | 627 | 14.45 | 626.1 | 23 (Moderate & Wet) |
| Qarshi | 38.870 | 65.800 | 387 | 15.45 | 273.6 | 33 (Hot & Wet) |
| Qoqon | 40.540 | 70.940 | 404 | 16.66 | 151.5 | 32 (Hot & Moderate) |
| Bukhara | 39.780 | 64.430 | 227 | 16.15 | 146.7 | 32 (Hot & Moderate) |
| Kattaqorgon | 39.901 | 66.261 | 490 | 13.65 | 323.8 | 23 (Moderate & Wet) |
| Jizzax | 40.100 | 67.830 | 397 | 14.45 | 391.3 | 23 (Moderate & Wet) |
| Nukus | 42.470 | 59.615 | 76 | 12.34 | 119.6 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
