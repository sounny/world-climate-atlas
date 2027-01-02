# Russia (RUS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 16,958,878 km² (1,628,157 grid pixels; `42,220,527` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 96.7°E, parallels 48°/75°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Russia Thermo-Pluviometric Map](../../outputs_web/rus/map_4x5.jpg)

![Russia Climate-Topography Summary](../../outputs_web/rus/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-21.13°C` to `15.10°C` (median `-4.02°C`, mean `-4.04°C`, tertiles `T1 = -7.56°C`, `T2 = -0.57°C`).
- **Annual Precipitation (BIO12):** `116.3` to `3,964.7 mm/yr` (median `576.6 mm/yr`, mean `609.0 mm/yr`, tertiles `P1 = 492.5 mm/yr`, `P2 = 670.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-28 m` to `5,125 m` (median `218 m`, mean `374 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `19.22%` (3,259,873.6 km²).
- **Empirical Lapse Rate:** `-1.27°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.256` for BIO1 vs elevation, `r = 0.304` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,259,873.63 | 19.22% | -11.81 | 385.4 | 290.8 |
| 21 | Moderate & Dry | `#F2B980` | 1,042,182.96 | 6.15% | -4.44 | 421.2 | 535.3 |
| 31 | Hot & Dry | `#D95F02` | 1,350,902.68 | 7.97% | 3.92 | 401.0 | 200.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,408,346.90 | 8.30% | -11.06 | 564.7 | 560.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,982,549.55 | 11.69% | -3.68 | 589.6 | 369.3 |
| 32 | Hot & Moderate | `#994D32` | 2,262,052.40 | 13.34% | 3.34 | 579.3 | 172.4 |
| 13 | Cool & Wet | `#1C6BA0` | 984,686.66 | 5.81% | -9.86 | 874.1 | 837.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,628,268.43 | 15.50% | -4.12 | 877.9 | 505.3 |
| 33 | Hot & Wet | `#2E1E36` | 2,040,014.60 | 12.03% | 2.57 | 808.1 | 248.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.10 | 2,292.6 | 4 | 43.401 | 39.996 |
| Coldest pixel | -21.13 | 273.4 | 90 | 79.377 | 97.768 |
| Wettest pixel | -3.83 | 3,964.7 | 1,274 | 54.359 | 88.378 |
| Driest pixel | -0.62 | 116.3 | 1,652 | 50.241 | 90.706 |
| Highest pixel | -13.03 | 2,603.9 | 5,125 | 43.355 | 42.443 |
| Lowest pixel | 11.64 | 229.5 | -28 | 45.364 | 47.493 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Moscow | 55.754 | 37.614 | 130 | 5.32 | 689.4 | 33 (Hot & Wet) |
| St. Petersburg | 59.941 | 30.314 | 12 | 4.75 | 689.6 | 33 (Hot & Wet) |
| Novosibirsk | 55.032 | 82.958 | 182 | 1.46 | 492.5 | 31 (Hot & Dry) |
| Yekaterinburg | 56.852 | 60.598 | 247 | 2.36 | 545.6 | 32 (Hot & Moderate) |
| Nizhny Novgorod | 56.335 | 43.998 | 80 | 4.77 | 685.7 | 33 (Hot & Wet) |
| Samara | 53.197 | 50.149 | 71 | 5.42 | 502.3 | 32 (Hot & Moderate) |
| Omsk | 54.992 | 73.398 | 115 | 1.93 | 404.5 | 31 (Hot & Dry) |
| Kazan | 55.752 | 49.124 | 55 | 4.34 | 537.6 | 32 (Hot & Moderate) |
| Chelyabinsk | 55.157 | 61.437 | 233 | 2.98 | 461.3 | 31 (Hot & Dry) |
| Rostov | 47.237 | 39.711 | 78 | 9.91 | 619.6 | 32 (Hot & Moderate) |
| Ufa | 54.792 | 56.038 | 149 | 4.15 | 669.3 | 32 (Hot & Moderate) |
| Perm | 58.002 | 56.248 | 171 | 2.50 | 704.9 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
