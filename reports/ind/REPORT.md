# India (IND) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 3,113,686 km² (2,236,868 grid pixels; `4,030,946` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (22.3°N, 79.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![India Thermo-Pluviometric Map](../../outputs_web/ind/map_4x5.jpg)

![India Climate-Topography Summary](../../outputs_web/ind/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-20.46°C` to `29.55°C` (median `25.62°C`, mean `24.11°C`, tertiles `T1 = 24.95°C`, `T2 = 26.35°C`).
- **Annual Precipitation (BIO12):** `136.6` to `6,551.1 mm/yr` (median `1,114.7 mm/yr`, mean `1,362.2 mm/yr`, tertiles `P1 = 889.3 mm/yr`, `P2 = 1403.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-68 m` to `7,730 m` (median `290 m`, mean `519 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.73%` (614,370.6 km²).
- **Empirical Lapse Rate:** `-7.02°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.969` for BIO1 vs elevation, `r = 0.208` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 184,804.08 | 5.94% | 17.83 | 665.2 | 1,338.9 |
| 21 | Moderate & Dry | `#F2B980` | 372,781.89 | 11.97% | 25.61 | 640.3 | 346.1 |
| 31 | Hot & Dry | `#D95F02` | 480,309.94 | 15.43% | 27.33 | 587.0 | 230.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 227,902.72 | 7.32% | 21.70 | 1,169.5 | 767.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 429,242.19 | 13.79% | 25.58 | 1,112.1 | 309.9 |
| 32 | Hot & Moderate | `#994D32` | 380,748.22 | 12.23% | 27.38 | 1,114.0 | 203.0 |
| 13 | Cool & Wet | `#1C6BA0` | 614,370.61 | 19.73% | 18.96 | 2,591.4 | 1,098.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 238,350.96 | 7.65% | 25.65 | 1,948.9 | 189.2 |
| 33 | Hot & Wet | `#2E1E36` | 185,175.74 | 5.95% | 26.87 | 2,015.3 | 133.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.55 | 807.6 | 58 | 9.380 | 78.015 |
| Coldest pixel | -20.46 | 1,480.0 | 6,503 | 33.983 | 76.025 |
| Wettest pixel | 24.46 | 6,551.1 | 422 | 13.792 | 74.918 |
| Driest pixel | 27.65 | 136.6 | 94 | 28.028 | 70.462 |
| Highest pixel | -8.36 | 3,964.2 | 7,730 | 27.707 | 88.153 |
| Lowest pixel | 28.46 | 1,216.4 | -68 | 11.530 | 79.500 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| New Delhi | 28.600 | 77.200 | 223 | 24.77 | 648.3 | 11 (Cool & Dry) |
| Mumbai | 19.068 | 72.876 | 7 | 26.55 | 2,712.8 | 33 (Hot & Wet) |
| Delhi | 28.672 | 77.228 | 221 | 24.74 | 641.7 | 11 (Cool & Dry) |
| Kolkata | 22.570 | 88.369 | 11 | 26.05 | 1,822.7 | 23 (Moderate & Wet) |
| Chennai | 13.092 | 80.278 | 9 | 27.95 | 1,373.6 | 32 (Hot & Moderate) |
| Bengaluru | 12.972 | 77.558 | 885 | 23.41 | 903.4 | 12 (Cool & Moderate) |
| Hyderabad | 17.402 | 78.478 | 511 | 26.54 | 857.0 | 31 (Hot & Dry) |
| Amaravati | 16.534 | 80.524 | 22 | 28.55 | 990.1 | 32 (Hot & Moderate) |
| Ahmedabad | 23.032 | 72.578 | 53 | 27.11 | 875.9 | 31 (Hot & Dry) |
| Haora | 22.585 | 88.319 | 10 | 26.05 | 1,801.7 | 23 (Moderate & Wet) |
| Pune | 18.516 | 73.852 | 563 | 24.58 | 1,014.2 | 12 (Cool & Moderate) |
| Surat | 21.202 | 72.838 | 17 | 27.00 | 1,413.3 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
