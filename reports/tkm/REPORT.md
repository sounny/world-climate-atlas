# Turkmenistan (TKM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 489,620 km² (1,981,780 grid pixels; `739,303` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (39.2°N, 59.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Turkmenistan Thermo-Pluviometric Map](../../outputs_web/tkm/map_4x5.jpg)

![Turkmenistan Climate-Topography Summary](../../outputs_web/tkm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.02°C` to `19.45°C` (median `16.55°C`, mean `16.27°C`, tertiles `T1 = 15.45°C`, `T2 = 17.35°C`).
- **Annual Precipitation (BIO12):** `93.1` to `779.3 mm/yr` (median `139.0 mm/yr`, mean `160.9 mm/yr`, tertiles `P1 = 127.9 mm/yr`, `P2 = 159.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-74 m` to `2,966 m` (median `152 m`, mean `198 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.55%` (90,808.7 km²).
- **Empirical Lapse Rate:** `-5.50°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.219` for BIO1 vs elevation, `r = 0.789` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 74,870.79 | 15.29% | 14.32 | 114.3 | 103.0 |
| 21 | Moderate & Dry | `#F2B980` | 66,369.18 | 13.56% | 16.42 | 115.1 | 131.5 |
| 31 | Hot & Dry | `#D95F02` | 21,966.67 | 4.49% | 17.65 | 120.6 | 119.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 59,121.90 | 12.08% | 14.67 | 139.7 | 105.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 50,132.10 | 10.24% | 16.41 | 139.7 | 75.9 |
| 32 | Hot & Moderate | `#994D32` | 53,952.65 | 11.02% | 17.87 | 142.0 | 129.3 |
| 13 | Cool & Wet | `#1C6BA0` | 25,817.86 | 5.27% | 13.73 | 289.3 | 759.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 46,580.35 | 9.51% | 16.44 | 257.8 | 450.8 |
| 33 | Hot & Wet | `#2E1E36` | 90,808.68 | 18.55% | 18.05 | 193.3 | 224.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.45 | 191.2 | 306 | 37.434 | 66.617 |
| Coldest pixel | 1.02 | 596.6 | 2,931 | 37.795 | 58.090 |
| Wettest pixel | 2.33 | 779.3 | 2,910 | 37.853 | 66.591 |
| Driest pixel | 16.37 | 93.1 | 98 | 39.602 | 59.840 |
| Highest pixel | 2.19 | 745.9 | 2,966 | 37.832 | 66.572 |
| Lowest pixel | 15.50 | 114.1 | -74 | 41.099 | 58.192 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Ashgabat | 37.950 | 58.383 | 224 | 17.35 | 275.7 | 33 (Hot & Wet) |
| Türkmenabat | 39.110 | 63.580 | 191 | 16.05 | 134.7 | 22 (Moderate & Moderate) |
| Daşoguz | 41.840 | 59.965 | 87 | 13.14 | 109.9 | 11 (Cool & Dry) |
| Mary | 37.600 | 61.833 | 224 | 16.55 | 147.9 | 22 (Moderate & Moderate) |
| Balkanabat | 39.512 | 54.365 | 9 | 17.64 | 191.6 | 33 (Hot & Wet) |
| Türkmenbaşy | 40.023 | 52.970 | 25 | 16.03 | 132.8 | 22 (Moderate & Moderate) |
| Tejen | 37.379 | 60.496 | 188 | 18.05 | 155.7 | 32 (Hot & Moderate) |
| Serdar | 38.975 | 56.278 | 105 | 17.12 | 195.5 | 23 (Moderate & Wet) |
| Buzmeyin | 38.052 | 58.210 | 226 | 17.54 | 262.6 | 33 (Hot & Wet) |
| Kaka | 37.350 | 59.600 | 291 | 17.55 | 275.3 | 33 (Hot & Wet) |
| Atamyrat | 37.825 | 65.200 | 243 | 18.65 | 166.7 | 33 (Hot & Wet) |
| Koneurgench | 42.317 | 59.167 | 73 | 12.35 | 115.4 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
