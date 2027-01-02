# Réunion (REU) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 2,513 km² (3,631,983 grid pixels; `3,296` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (21.1°S, 55.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Réunion Thermo-Pluviometric Map](../../outputs_web/reu/map_4x5.jpg)

![Réunion Climate-Topography Summary](../../outputs_web/reu/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.66°C` to `24.35°C` (median `18.96°C`, mean `18.33°C`, tertiles `T1 = 16.50°C`, `T2 = 21.06°C`).
- **Annual Precipitation (BIO12):** `1145.4` to `6,065.1 mm/yr` (median `2,902.5 mm/yr`, mean `3,076.0 mm/yr`, tertiles `P1 = 2575.6 mm/yr`, `P2 = 3341.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `3,041 m` (median `779 m`, mean `873 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `17.69%` (444.7 km²).
- **Empirical Lapse Rate:** `-6.06°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.985` for BIO1 vs elevation, `r = 0.248` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 136.80 | 5.44% | 13.53 | 2,274.0 | 1,658.6 |
| 21 | Moderate & Dry | `#F2B980` | 256.20 | 10.20% | 19.07 | 2,129.1 | 820.4 |
| 31 | Hot & Dry | `#D95F02` | 444.66 | 17.69% | 23.00 | 1,864.0 | 195.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 307.78 | 12.25% | 13.37 | 2,853.3 | 1,633.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 311.19 | 12.38% | 18.88 | 2,959.4 | 794.5 |
| 32 | Hot & Moderate | `#994D32` | 218.70 | 8.70% | 22.51 | 2,961.8 | 187.8 |
| 13 | Cool & Wet | `#1C6BA0` | 393.09 | 15.64% | 13.34 | 4,245.2 | 1,648.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 270.28 | 10.76% | 18.74 | 4,368.2 | 750.4 |
| 33 | Hot & Wet | `#2E1E36` | 174.30 | 6.94% | 22.16 | 4,293.7 | 160.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.35 | 1,528.9 | 10 | -21.271 | 55.379 |
| Coldest pixel | 4.66 | 2,850.3 | 2,972 | -21.096 | 55.479 |
| Wettest pixel | 16.65 | 6,065.1 | 1,114 | -21.296 | 55.762 |
| Driest pixel | 24.21 | 1,145.4 | 1 | -21.093 | 55.232 |
| Highest pixel | 5.38 | 2,828.3 | 3,041 | -21.099 | 55.480 |
| Lowest pixel | 24.25 | 1,511.0 | -4 | -21.290 | 55.394 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| St.-Denis | -20.879 | 55.448 | 35 | 23.97 | 2,006.9 | 31 (Hot & Dry) |
| St.-Benoit | -21.034 | 55.713 | 10 | 23.20 | 3,431.5 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
