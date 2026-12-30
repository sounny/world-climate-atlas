# Fiji (FJI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 19,001 km² (118,015 grid pixels; `100,000` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 161.9°E, parallels -20°/-14°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Fiji Thermo-Pluviometric Map](../../outputs_web/fji/map_4x5.jpg)

![Fiji Climate-Topography Summary](../../outputs_web/fji/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.85°C` to `26.85°C` (median `24.39°C`, mean `24.13°C`, tertiles `T1 = 23.83°C`, `T2 = 24.82°C`).
- **Annual Precipitation (BIO12):** `1619.6` to `3,738.4 mm/yr` (median `2,532.1 mm/yr`, mean `2,613.7 mm/yr`, tertiles `P1 = 2385.3 mm/yr`, `P2 = 2762.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `1,249 m` (median `142 m`, mean `209 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `17.52%` (3,328.2 km²).
- **Empirical Lapse Rate:** `-3.63°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.654` for BIO1 vs elevation, `r = 0.210` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,576.58 | 8.30% | 23.25 | 2,251.7 | 304.6 |
| 21 | Moderate & Dry | `#F2B980` | 2,273.10 | 11.96% | 24.39 | 2,096.0 | 131.8 |
| 31 | Hot & Dry | `#D95F02` | 2,484.02 | 13.07% | 25.28 | 2,068.1 | 72.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,471.93 | 7.75% | 22.61 | 2,565.8 | 413.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,533.60 | 8.07% | 24.51 | 2,603.4 | 167.4 |
| 32 | Hot & Moderate | `#994D32` | 3,328.18 | 17.52% | 25.23 | 2,517.0 | 131.8 |
| 13 | Cool & Wet | `#1C6BA0` | 3,285.20 | 17.29% | 22.60 | 3,222.9 | 379.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,527.01 | 13.30% | 24.29 | 3,128.1 | 168.4 |
| 33 | Hot & Wet | `#2E1E36` | 521.66 | 2.75% | 25.16 | 3,014.3 | 74.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.85 | 3,723.0 | 8 | -12.480 | 177.077 |
| Coldest pixel | 20.85 | 2,954.8 | 1,018 | -17.763 | 177.967 |
| Wettest pixel | 26.75 | 3,738.4 | 60 | -12.498 | 177.093 |
| Driest pixel | 24.05 | 1,619.6 | 2 | -21.009 | -178.752 |
| Highest pixel | 21.38 | 2,905.6 | 1,249 | -17.617 | 178.019 |
| Lowest pixel | 25.04 | 1,718.5 | -1 | -18.869 | -178.906 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Suva | -18.133 | 178.442 | 43 | 24.76 | 2,986.5 | 23 (Moderate & Wet) |
| Lautoka | -17.616 | 177.467 | 18 | 25.01 | 2,008.9 | 31 (Hot & Dry) |
| Nandi | -17.800 | 177.417 | 8 | 24.96 | 1,854.6 | 31 (Hot & Dry) |
| Labasa | -16.417 | 179.383 | 6 | 25.23 | 2,371.8 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
