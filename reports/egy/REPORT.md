# Egypt (EGY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 983,826 km² (4,446,712 grid pixels; `1,289,360` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (26.6°N, 29.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Egypt Thermo-Pluviometric Map](../../outputs_web/egy/map_4x5.jpg)

![Egypt Climate-Topography Summary](../../outputs_web/egy/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.77°C` to `28.15°C` (median `22.11°C`, mean `22.51°C`, tertiles `T1 = 21.46°C`, `T2 = 23.11°C`).
- **Annual Precipitation (BIO12):** `0.4` to `280.8 mm/yr` (median `4.0 mm/yr`, mean `12.3 mm/yr`, tertiles `P1 = 2.3 mm/yr`, `P2 = 7.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-133 m` to `2,505 m` (median `257 m`, mean `300 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `21.68%` (213,257.3 km²).
- **Empirical Lapse Rate:** `-4.75°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.209` for BIO1 vs elevation, `r = -0.236` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 42,788.68 | 4.35% | 20.80 | 1.7 | 566.6 |
| 21 | Moderate & Dry | `#F2B980` | 91,151.48 | 9.27% | 22.20 | 1.5 | 416.8 |
| 31 | Hot & Dry | `#D95F02` | 188,298.11 | 19.14% | 24.81 | 1.2 | 254.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 71,895.83 | 7.31% | 21.10 | 4.2 | 405.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 166,053.40 | 16.88% | 22.12 | 4.2 | 268.2 |
| 32 | Hot & Moderate | `#994D32` | 95,074.64 | 9.66% | 25.40 | 4.4 | 290.9 |
| 13 | Cool & Wet | `#1C6BA0` | 213,257.30 | 21.68% | 20.10 | 40.9 | 279.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 70,736.93 | 7.19% | 22.13 | 15.5 | 98.1 |
| 33 | Hot & Wet | `#2E1E36` | 44,569.28 | 4.53% | 24.75 | 10.3 | 376.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.15 | 3.3 | 247 | 22.377 | 33.708 |
| Coldest pixel | 10.76 | 30.1 | 2,483 | 28.497 | 33.957 |
| Wettest pixel | 20.23 | 280.8 | 1 | 31.245 | 27.862 |
| Driest pixel | 25.06 | 0.4 | 148 | 23.703 | 30.422 |
| Highest pixel | 10.80 | 29.7 | 2,505 | 28.510 | 33.958 |
| Lowest pixel | 23.35 | 12.6 | -133 | 29.391 | 26.733 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Cairo | 30.052 | 31.248 | 24 | 21.90 | 19.9 | 23 (Moderate & Wet) |
| Alexandria | 31.202 | 29.948 | 10 | 20.36 | 192.3 | 13 (Cool & Wet) |
| Giza | 30.010 | 31.190 | 32 | 22.05 | 17.6 | 23 (Moderate & Wet) |
| Ismaïlia | 30.590 | 32.260 | 14 | 21.35 | 31.5 | 13 (Cool & Wet) |
| Bur Said | 31.260 | 32.290 | 5 | 20.66 | 83.2 | 13 (Cool & Wet) |
| Luxor | 25.700 | 32.650 | 85 | 25.35 | 3.1 | 32 (Hot & Moderate) |
| El Mansura | 31.050 | 31.380 | 5 | 21.15 | 53.5 | 13 (Cool & Wet) |
| Sohag | 26.550 | 31.700 | 73 | 24.78 | 2.4 | 32 (Hot & Moderate) |
| Suez | 30.005 | 32.550 | 7 | 22.15 | 19.3 | 23 (Moderate & Wet) |
| Damanhûr | 31.050 | 30.470 | 4 | 20.65 | 90.8 | 13 (Cool & Wet) |
| El Minya | 28.090 | 30.750 | 48 | 23.15 | 4.7 | 32 (Hot & Moderate) |
| Beni Suef | 29.080 | 31.090 | 36 | 22.75 | 7.7 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
