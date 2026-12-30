# Bolivia (BOL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 1,084,387 km² (3,034,988 grid pixels; `1,329,375` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.7°S, 64.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bolivia Thermo-Pluviometric Map](../../outputs_web/bol/map_4x5.jpg)

![Bolivia Climate-Topography Summary](../../outputs_web/bol/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-4.67°C` to `26.51°C` (median `24.26°C`, mean `19.99°C`, tertiles `T1 = 20.15°C`, `T2 = 24.94°C`).
- **Annual Precipitation (BIO12):** `171.0` to `4,907.9 mm/yr` (median `1,360.7 mm/yr`, mean `1,396.5 mm/yr`, tertiles `P1 = 1083.8 mm/yr`, `P2 = 1758.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `79 m` to `6,335 m` (median `321 m`, mean `1,268 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `23.45%` (254,309.6 km²).
- **Empirical Lapse Rate:** `-4.79°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.994` for BIO1 vs elevation, `r = -0.533` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 254,309.58 | 23.45% | 9.73 | 662.0 | 3,496.6 |
| 21 | Moderate & Dry | `#F2B980` | 73,849.73 | 6.81% | 23.49 | 933.6 | 497.8 |
| 31 | Hot & Dry | `#D95F02` | 33,303.14 | 3.07% | 25.49 | 1,016.1 | 197.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 60,920.64 | 5.62% | 12.74 | 1,330.2 | 2,704.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 166,438.16 | 15.35% | 23.98 | 1,392.8 | 371.3 |
| 32 | Hot & Moderate | `#994D32` | 134,103.29 | 12.37% | 25.59 | 1,449.3 | 177.6 |
| 13 | Cool & Wet | `#1C6BA0` | 46,232.23 | 4.26% | 12.67 | 2,484.8 | 2,628.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 121,174.20 | 11.17% | 24.02 | 2,069.0 | 312.3 |
| 33 | Hot & Wet | `#2E1E36` | 194,056.02 | 17.90% | 25.37 | 1,908.9 | 171.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.51 | 1,180.4 | 97 | -16.587 | -58.502 |
| Coldest pixel | -4.67 | 380.4 | 5,744 | -22.557 | -67.848 |
| Wettest pixel | 15.69 | 4,907.9 | 1,903 | -17.065 | -65.565 |
| Driest pixel | 7.45 | 171.0 | 3,654 | -20.207 | -68.155 |
| Highest pixel | -2.72 | 1,121.7 | 6,335 | -18.109 | -68.881 |
| Lowest pixel | 25.45 | 1,041.9 | 79 | -20.160 | -58.165 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| La Paz | -16.496 | -68.152 | 3,764 | 8.25 | 1,063.3 | 11 (Cool & Dry) |
| Sucre | -19.041 | -65.260 | 2,800 | 13.79 | 661.0 | 11 (Cool & Dry) |
| Santa Cruz | -17.752 | -63.228 | 422 | 23.35 | 1,477.2 | 22 (Moderate & Moderate) |
| Cochabamba | -17.410 | -66.170 | 2,549 | 15.05 | 1,100.5 | 12 (Cool & Moderate) |
| Oruro | -17.980 | -67.130 | 3,712 | 9.74 | 749.0 | 11 (Cool & Dry) |
| Santa Ana | -13.760 | -65.580 | 145 | 25.85 | 1,739.1 | 32 (Hot & Moderate) |
| Quillacollo | -17.400 | -66.280 | 2,540 | 15.11 | 765.7 | 11 (Cool & Dry) |
| Potosí | -19.570 | -65.750 | 3,901 | 8.22 | 573.0 | 11 (Cool & Dry) |
| Tarija | -21.517 | -64.750 | 1,900 | 16.21 | 549.3 | 11 (Cool & Dry) |
| Montero | -17.350 | -63.260 | 294 | 23.75 | 1,835.5 | 23 (Moderate & Wet) |
| Trinidad | -14.833 | -64.900 | 156 | 25.35 | 1,938.1 | 33 (Hot & Wet) |
| Riberalta | -10.983 | -66.100 | 120 | 25.75 | 1,841.3 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
