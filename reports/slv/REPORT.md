# El Salvador (SLV) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 20,426 km² (1,760,101 grid pixels; `25,277` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.7°N, 88.9°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![El Salvador Thermo-Pluviometric Map](../../outputs_web/slv/map_4x5.jpg)

![El Salvador Climate-Topography Summary](../../outputs_web/slv/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.48°C` to `28.95°C` (median `26.18°C`, mean `25.70°C`, tertiles `T1 = 25.12°C`, `T2 = 27.09°C`).
- **Annual Precipitation (BIO12):** `829.7` to `2,901.5 mm/yr` (median `1,581.2 mm/yr`, mean `1,608.6 mm/yr`, tertiles `P1 = 1414.4 mm/yr`, `P2 = 1736.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `2,390 m` (median `384 m`, mean `433 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `16.98%` (3,468.5 km²).
- **Empirical Lapse Rate:** `-6.39°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.964` for BIO1 vs elevation, `r = 0.234` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,632.24 | 7.99% | 23.80 | 1,249.2 | 773.2 |
| 21 | Moderate & Dry | `#F2B980` | 2,770.67 | 13.56% | 26.13 | 1,109.9 | 444.9 |
| 31 | Hot & Dry | `#D95F02` | 2,405.63 | 11.78% | 27.84 | 1,165.5 | 196.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,742.57 | 8.53% | 23.54 | 1,567.2 | 787.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,597.53 | 7.82% | 26.14 | 1,564.3 | 387.3 |
| 32 | Hot & Moderate | `#994D32` | 3,468.46 | 16.98% | 27.70 | 1,592.8 | 82.0 |
| 13 | Cool & Wet | `#1C6BA0` | 3,433.74 | 16.81% | 22.82 | 2,219.1 | 835.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,440.34 | 11.95% | 26.20 | 1,994.2 | 268.3 |
| 33 | Hot & Wet | `#2E1E36` | 934.47 | 4.57% | 27.39 | 1,816.3 | 72.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.95 | 1,148.7 | 61 | 13.804 | -88.513 |
| Coldest pixel | 13.48 | 2,645.3 | 2,324 | 13.855 | -89.637 |
| Wettest pixel | 19.56 | 2,901.5 | 1,331 | 13.855 | -89.862 |
| Driest pixel | 27.55 | 829.7 | 267 | 14.072 | -89.254 |
| Highest pixel | 13.73 | 1,659.3 | 2,390 | 14.416 | -89.367 |
| Lowest pixel | 27.55 | 1,688.3 | -0 | 13.309 | -88.871 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| San Salvador | 13.703 | -89.216 | 710 | 23.78 | 1,969.8 | 13 (Cool & Wet) |
| Santa Ana | 13.995 | -89.560 | 646 | 24.46 | 1,449.9 | 12 (Cool & Moderate) |
| San Miguel | 13.483 | -88.183 | 129 | 28.02 | 1,528.8 | 32 (Hot & Moderate) |
| Sonsonate | 13.720 | -89.730 | 222 | 26.04 | 2,286.9 | 23 (Moderate & Wet) |
| Nueva San Salvador | 13.674 | -89.290 | 927 | 22.28 | 2,015.3 | 13 (Cool & Wet) |
| Usulután | 13.346 | -88.432 | 93 | 27.52 | 1,745.6 | 33 (Hot & Wet) |
| Cojutepeque | 13.717 | -88.933 | 874 | 22.93 | 1,640.8 | 12 (Cool & Moderate) |
| Zacatecoluca | 13.508 | -88.868 | 204 | 26.45 | 1,964.3 | 23 (Moderate & Wet) |
| San Vicente | 13.641 | -88.785 | 386 | 25.81 | 1,858.1 | 23 (Moderate & Wet) |
| Ahuachapán | 13.919 | -89.845 | 803 | 22.85 | 2,360.8 | 13 (Cool & Wet) |
| Chalatenango | 14.009 | -88.907 | 526 | 25.70 | 1,025.0 | 21 (Moderate & Dry) |
| Sensuntepeque | 13.880 | -88.630 | 778 | 24.29 | 1,414.9 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
