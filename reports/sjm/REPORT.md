# Svalbard and Jan Mayen (SJM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 60,408 km² (208,894 grid pixels; `377,762` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 18.5°E, parallels 73°/81°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Svalbard and Jan Mayen Thermo-Pluviometric Map](../../outputs_web/sjm/map_4x5.jpg)

![Svalbard and Jan Mayen Climate-Topography Summary](../../outputs_web/sjm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-15.10°C` to `0.25°C` (median `-9.01°C`, mean `-8.93°C`, tertiles `T1 = -9.75°C`, `T2 = -8.26°C`).
- **Annual Precipitation (BIO12):** `203.1` to `2,100.3 mm/yr` (median `605.2 mm/yr`, mean `637.6 mm/yr`, tertiles `P1 = 557.7 mm/yr`, `P2 = 665.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,079 m` (median `342 m`, mean `370 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.88%` (11,403.0 km²).
- **Empirical Lapse Rate:** `-4.25°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.639` for BIO1 vs elevation, `r = 0.212` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 7,751.81 | 12.83% | -10.78 | 501.8 | 440.7 |
| 21 | Moderate & Dry | `#F2B980` | 7,843.77 | 12.98% | -9.03 | 490.6 | 209.9 |
| 31 | Hot & Dry | `#D95F02` | 4,540.45 | 7.52% | -7.62 | 485.6 | 111.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 9,053.42 | 14.99% | -11.02 | 607.3 | 653.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,889.76 | 11.41% | -9.06 | 606.3 | 318.0 |
| 32 | Hot & Moderate | `#994D32` | 4,192.85 | 6.94% | -7.28 | 610.5 | 132.2 |
| 13 | Cool & Wet | `#1C6BA0` | 3,330.80 | 5.51% | -10.79 | 764.5 | 752.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 5,402.50 | 8.94% | -8.87 | 781.0 | 493.1 |
| 33 | Hot & Wet | `#2E1E36` | 11,403.03 | 18.88% | -6.46 | 839.6 | 258.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 0.25 | 962.0 | 6 | 70.872 | -9.068 |
| Coldest pixel | -15.10 | 612.3 | 1,588 | 79.004 | 17.511 |
| Wettest pixel | -7.72 | 2,100.3 | 2,002 | 71.082 | -8.135 |
| Driest pixel | -11.15 | 203.1 | 3 | 82.537 | 17.220 |
| Highest pixel | -7.22 | 1,986.3 | 2,079 | 71.080 | -8.181 |
| Lowest pixel | -6.89 | 513.1 | -1 | 77.520 | 21.757 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Longyearbyen | 78.221 | 15.621 | 85 | -6.59 | 384.6 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
