# Mauritius (MUS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 2,037 km² (9,674 grid pixels; `2,887` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (20.1°S, 57.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mauritius Thermo-Pluviometric Map](../../outputs_web/mus/map_4x5.jpg)

![Mauritius Climate-Topography Summary](../../outputs_web/mus/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.91°C` to `25.95°C` (median `23.07°C`, mean `22.86°C`, tertiles `T1 = 22.47°C`, `T2 = 23.53°C`).
- **Annual Precipitation (BIO12):** `1024.4` to `2,188.8 mm/yr` (median `1,743.4 mm/yr`, mean `1,713.7 mm/yr`, tertiles `P1 = 1604.7 mm/yr`, `P2 = 1860.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `732 m` (median `147 m`, mean `204 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.06%` (510.4 km²).
- **Empirical Lapse Rate:** `-5.32°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.965` for BIO1 vs elevation, `r = 0.641` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 7.58 | 0.37% | 22.28 | 1,535.1 | 360.6 |
| 21 | Moderate & Dry | `#F2B980` | 161.09 | 7.91% | 23.17 | 1,460.7 | 169.5 |
| 31 | Hot & Dry | `#D95F02` | 510.44 | 25.06% | 23.92 | 1,417.9 | 40.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 193.94 | 9.52% | 21.82 | 1,770.1 | 392.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 319.03 | 15.66% | 23.10 | 1,738.3 | 144.4 |
| 32 | Hot & Moderate | `#994D32` | 165.94 | 8.15% | 23.99 | 1,711.2 | 26.3 |
| 13 | Cool & Wet | `#1C6BA0` | 477.59 | 23.44% | 21.46 | 1,993.8 | 433.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 198.79 | 9.76% | 22.91 | 1,917.9 | 153.1 |
| 33 | Hot & Wet | `#2E1E36` | 2.74 | 0.13% | 23.59 | 1,877.7 | 22.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.95 | 1,746.7 | 6 | -10.341 | 56.589 |
| Coldest pixel | 19.91 | 1,983.7 | 718 | -20.435 | 57.473 |
| Wettest pixel | 20.94 | 2,188.8 | 532 | -20.410 | 57.522 |
| Driest pixel | 24.05 | 1,024.4 | 1 | -19.770 | 63.380 |
| Highest pixel | 20.17 | 1,682.5 | 732 | -20.406 | 57.412 |
| Lowest pixel | 23.85 | 1,611.2 | -1 | -20.149 | 57.737 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Port Louis | -20.167 | 57.500 | 12 | 23.98 | 1,462.4 | 31 (Hot & Dry) |
| Curepipe | -20.316 | 57.517 | 549 | 20.83 | 1,983.9 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
