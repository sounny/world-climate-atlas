# Jamaica (JAM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 11,002 km² (1,023,472 grid pixels; `14,039` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.2°N, 77.3°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Jamaica Thermo-Pluviometric Map](../../outputs_web/jam/map_4x5.jpg)

![Jamaica Climate-Topography Summary](../../outputs_web/jam/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `14.97°C` to `27.15°C` (median `25.10°C`, mean `24.86°C`, tertiles `T1 = 24.28°C`, `T2 = 25.80°C`).
- **Annual Precipitation (BIO12):** `795.8` to `3,190.8 mm/yr` (median `1,705.2 mm/yr`, mean `1,669.7 mm/yr`, tertiles `P1 = 1475.8 mm/yr`, `P2 = 1847.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,239 m` (median `268 m`, mean `322 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `24.71%` (2,718.9 km²).
- **Empirical Lapse Rate:** `-5.31°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.982` for BIO1 vs elevation, `r = 0.608` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 296.53 | 2.70% | 23.35 | 1,315.8 | 645.7 |
| 21 | Moderate & Dry | `#F2B980` | 651.83 | 5.92% | 25.25 | 1,294.8 | 284.3 |
| 31 | Hot & Dry | `#D95F02` | 2,718.88 | 24.71% | 26.56 | 1,123.5 | 56.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 964.00 | 8.76% | 23.43 | 1,709.0 | 593.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,949.71 | 17.72% | 25.10 | 1,698.1 | 269.4 |
| 32 | Hot & Moderate | `#994D32` | 753.52 | 6.85% | 26.12 | 1,650.8 | 74.0 |
| 13 | Cool & Wet | `#1C6BA0` | 2,406.71 | 21.88% | 22.90 | 2,177.8 | 648.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,065.70 | 9.69% | 24.93 | 2,099.3 | 269.7 |
| 33 | Hot & Wet | `#2E1E36` | 194.84 | 1.77% | 26.05 | 2,052.5 | 44.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.15 | 1,103.3 | 3 | 18.104 | -77.695 |
| Coldest pixel | 14.97 | 3,024.8 | 2,194 | 18.046 | -76.579 |
| Wettest pixel | 20.67 | 3,190.8 | 948 | 18.062 | -76.504 |
| Driest pixel | 26.94 | 795.8 | 2 | 17.862 | -77.685 |
| Highest pixel | 15.19 | 3,016.4 | 2,239 | 18.047 | -76.578 |
| Lowest pixel | 26.85 | 1,158.1 | -1 | 17.831 | -77.139 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kingston | 17.977 | -76.767 | 29 | 26.49 | 1,392.5 | 31 (Hot & Dry) |
| Spanish Town | 17.983 | -76.950 | 23 | 26.41 | 1,108.1 | 31 (Hot & Dry) |
| May Pen | 17.967 | -77.233 | 72 | 26.48 | 1,131.4 | 31 (Hot & Dry) |
| Montego Bay | 18.467 | -77.917 | 16 | 26.45 | 1,531.1 | 32 (Hot & Moderate) |
| Half Way Tree | 18.033 | -76.800 | 99 | 26.05 | 1,493.0 | 32 (Hot & Moderate) |
| Mandeville | 18.033 | -77.500 | 632 | 23.51 | 1,687.5 | 12 (Cool & Moderate) |
| Savanna-la-Mar | 18.164 | -77.948 | 398 | 24.51 | 1,586.2 | 22 (Moderate & Moderate) |
| Port Antonio | 18.159 | -76.380 | 103 | 25.75 | 2,299.7 | 23 (Moderate & Wet) |
| Saint Ann's Bay | 18.433 | -77.200 | 38 | 26.32 | 1,696.0 | 32 (Hot & Moderate) |
| Port Morant | 17.891 | -76.329 | 18 | 26.28 | 1,808.7 | 32 (Hot & Moderate) |
| Port Maria | 18.377 | -76.900 | 61 | 26.14 | 1,579.3 | 32 (Hot & Moderate) |
| Falmouth | 18.480 | -77.656 | 1 | 26.55 | 1,552.3 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
