# Kazakhstan (KAZ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 2,730,628 km² (1,882,071 grid pixels; `4,772,522` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 67.3°E, parallels 43°/53°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Kazakhstan Thermo-Pluviometric Map](../../outputs_web/kaz/map_4x5.jpg)

![Kazakhstan Climate-Topography Summary](../../outputs_web/kaz/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-21.84°C` to `15.91°C` (median `6.64°C`, mean `6.69°C`, tertiles `T1 = 4.35°C`, `T2 = 8.45°C`).
- **Annual Precipitation (BIO12):** `86.7` to `2,576.5 mm/yr` (median `247.4 mm/yr`, mean `273.6 mm/yr`, tertiles `P1 = 192.1 mm/yr`, `P2 = 297.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-145 m` to `6,248 m` (median `252 m`, mean `356 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.17%` (632,669.3 km²).
- **Empirical Lapse Rate:** `-4.36°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.512` for BIO1 vs elevation, `r = 0.753` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 6,861.13 | 0.25% | 3.89 | 184.4 | 705.0 |
| 21 | Moderate & Dry | `#F2B980` | 284,441.78 | 10.42% | 7.12 | 161.2 | 280.4 |
| 31 | Hot & Dry | `#D95F02` | 618,906.43 | 22.67% | 10.72 | 156.7 | 138.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 259,880.11 | 9.52% | 3.61 | 268.2 | 435.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 445,059.62 | 16.30% | 6.25 | 240.2 | 270.6 |
| 32 | Hot & Moderate | `#994D32` | 205,269.61 | 7.52% | 10.64 | 228.0 | 239.6 |
| 13 | Cool & Wet | `#1C6BA0` | 632,669.32 | 23.17% | 2.45 | 429.3 | 605.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 190,578.17 | 6.98% | 6.11 | 375.0 | 425.6 |
| 33 | Hot & Wet | `#2E1E36` | 86,961.85 | 3.18% | 11.06 | 419.5 | 646.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.91 | 333.9 | 262 | 40.565 | 68.528 |
| Coldest pixel | -21.84 | 1,071.0 | 5,909 | 42.221 | 80.228 |
| Wettest pixel | -11.40 | 2,576.5 | 4,268 | 43.066 | 77.355 |
| Driest pixel | 10.95 | 86.7 | 41 | 44.710 | 60.985 |
| Highest pixel | -21.44 | 1,032.4 | 6,248 | 42.217 | 80.168 |
| Lowest pixel | 4.63 | 336.4 | -145 | 53.039 | 63.066 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Nur-Sultan | 51.181 | 71.428 | 358 | 3.35 | 333.4 | 13 (Cool & Wet) |
| Almaty | 43.327 | 76.913 | 710 | 9.63 | 828.5 | 33 (Hot & Wet) |
| Shymkent | 42.320 | 69.595 | 510 | 12.50 | 600.8 | 33 (Hot & Wet) |
| Qaraghandy | 49.885 | 73.115 | 538 | 3.55 | 347.3 | 13 (Cool & Wet) |
| Taraz | 42.900 | 71.365 | 629 | 10.54 | 343.7 | 33 (Hot & Wet) |
| Pavlodar | 52.300 | 76.950 | 141 | 3.44 | 308.0 | 13 (Cool & Wet) |
| Oskemen | 49.990 | 82.615 | 300 | 4.04 | 493.1 | 13 (Cool & Wet) |
| Semey | 50.435 | 80.275 | 210 | 4.68 | 286.2 | 22 (Moderate & Moderate) |
| Qyzylorda | 44.800 | 65.465 | 128 | 10.65 | 181.6 | 31 (Hot & Dry) |
| Aqtobe | 50.280 | 57.170 | 216 | 5.35 | 354.0 | 23 (Moderate & Wet) |
| Oostanay | 53.221 | 63.628 | 169 | 3.55 | 351.0 | 13 (Cool & Wet) |
| Petropavlovsk | 54.880 | 69.220 | 136 | 2.35 | 409.5 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
