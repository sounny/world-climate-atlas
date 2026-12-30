# New Caledonia (NCL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 18,916 km² (39,366 grid pixels; `25,798` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (21.3°S, 165.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![New Caledonia Thermo-Pluviometric Map](../../outputs_web/ncl/map_4x5.jpg)

![New Caledonia Climate-Topography Summary](../../outputs_web/ncl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `14.31°C` to `25.15°C` (median `22.42°C`, mean `22.06°C`, tertiles `T1 = 21.61°C`, `T2 = 23.05°C`).
- **Annual Precipitation (BIO12):** `889.6` to `3,332.9 mm/yr` (median `1,759.9 mm/yr`, mean `1,819.0 mm/yr`, tertiles `P1 = 1537.1 mm/yr`, `P2 = 1964.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `1,507 m` (median `169 m`, mean `247 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.35%` (3,848.9 km²).
- **Empirical Lapse Rate:** `-5.54°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.939` for BIO1 vs elevation, `r = 0.425` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 567.97 | 3.00% | 20.41 | 1,399.6 | 482.9 |
| 21 | Moderate & Dry | `#F2B980` | 1,888.41 | 9.98% | 22.55 | 1,291.8 | 139.8 |
| 31 | Hot & Dry | `#D95F02` | 3,848.91 | 20.35% | 23.62 | 1,254.2 | 44.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,082.54 | 11.01% | 20.14 | 1,773.0 | 528.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,994.61 | 10.54% | 22.42 | 1,745.5 | 181.9 |
| 32 | Hot & Moderate | `#994D32` | 2,228.14 | 11.78% | 23.51 | 1,740.3 | 62.3 |
| 13 | Cool & Wet | `#1C6BA0` | 3,654.78 | 19.32% | 20.22 | 2,436.9 | 520.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,386.71 | 12.62% | 22.23 | 2,403.4 | 187.2 |
| 33 | Hot & Wet | `#2E1E36` | 263.80 | 1.39% | 23.36 | 2,471.7 | 59.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.15 | 1,651.1 | 1 | -18.044 | 162.958 |
| Coldest pixel | 14.31 | 2,229.8 | 1,403 | -21.883 | 166.420 |
| Wettest pixel | 19.97 | 3,332.9 | 546 | -22.093 | 166.891 |
| Driest pixel | 23.25 | 889.6 | 1 | -22.215 | 166.200 |
| Highest pixel | 15.50 | 2,847.9 | 1,508 | -20.586 | 164.771 |
| Lowest pixel | 24.25 | 1,217.8 | -0 | -20.029 | 163.959 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Nouméa | -22.262 | 166.444 | 19 | 22.74 | 1,204.1 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
