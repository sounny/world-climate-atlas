# Cabo Verde (CPV) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 4,092 km² (295,620 grid pixels; `5,678` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.9°N, 24.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cabo Verde Thermo-Pluviometric Map](../../outputs_web/cpv/map_4x5.jpg)

![Cabo Verde Climate-Topography Summary](../../outputs_web/cpv/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `21.45°C` to `23.85°C` (median `23.15°C`, mean `22.93°C`, tertiles `T1 = 22.89°C`, `T2 = 23.25°C`).
- **Annual Precipitation (BIO12):** `78.3` to `484.7 mm/yr` (median `203.5 mm/yr`, mean `204.0 mm/yr`, tertiles `P1 = 162.5 mm/yr`, `P2 = 234.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `2,756 m` (median `171 m`, mean `340 m`).
- **Dominant Bivariate Class:** **Cool & Moderate (Class 12)** covers `16.39%` (670.9 km²).
- **Empirical Lapse Rate:** `-0.64°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.612` for BIO1 vs elevation, `r = 0.592` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 212.66 | 5.20% | 22.40 | 151.9 | 103.8 |
| 21 | Moderate & Dry | `#F2B980` | 483.58 | 11.82% | 23.09 | 119.5 | 112.5 |
| 31 | Hot & Dry | `#D95F02` | 667.81 | 16.32% | 23.66 | 88.9 | 55.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 670.88 | 16.39% | 21.86 | 201.8 | 566.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 143.91 | 3.52% | 23.12 | 183.2 | 341.4 |
| 32 | Hot & Moderate | `#994D32` | 549.26 | 13.42% | 23.52 | 205.2 | 81.3 |
| 13 | Cool & Wet | `#1C6BA0` | 480.50 | 11.74% | 22.22 | 357.8 | 1,063.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 571.44 | 13.96% | 23.14 | 276.8 | 394.1 |
| 33 | Hot & Wet | `#2E1E36` | 312.11 | 7.63% | 23.34 | 259.5 | 212.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 23.85 | 257.1 | 18 | 14.839 | -24.748 |
| Coldest pixel | 21.45 | 228.4 | 857 | 17.037 | -25.220 |
| Wettest pixel | 22.35 | 484.7 | 933 | 14.979 | -24.438 |
| Driest pixel | 23.65 | 78.3 | 13 | 16.146 | -22.896 |
| Highest pixel | 21.87 | 377.3 | 2,756 | 14.950 | -24.342 |
| Lowest pixel | 23.66 | 173.1 | -2 | 15.314 | -23.168 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Praia | 14.917 | -23.517 | 19 | 23.55 | 203.2 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
