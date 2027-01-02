# San Marino (SMR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 61 km² (2,947,753 grid pixels; `128` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (43.9°N, 12.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![San Marino Thermo-Pluviometric Map](../../outputs_web/smr/map_4x5.jpg)

![San Marino Climate-Topography Summary](../../outputs_web/smr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `11.85°C` to `14.95°C` (median `13.53°C`, mean `13.50°C`, tertiles `T1 = 13.13°C`, `T2 = 13.88°C`).
- **Annual Precipitation (BIO12):** `769.7` to `1,004.2 mm/yr` (median `870.4 mm/yr`, mean `872.6 mm/yr`, tertiles `P1 = 839.8 mm/yr`, `P2 = 900.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `48 m` to `714 m` (median `287 m`, mean `294 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `29.78%` (18.2 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-3.94°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.971` for BIO1 vs elevation, `r = 0.883` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 2.18 | 3.55% | 13.67 | 829.6 | 249.3 |
| 31 | Hot & Dry | `#D95F02` | 18.23 | 29.78% | 14.36 | 809.3 | 152.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 3.64 | 5.94% | 12.94 | 882.3 | 383.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 14.60 | 23.84% | 13.55 | 870.1 | 284.4 |
| 32 | Hot & Moderate | `#994D32` | 2.18 | 3.55% | 13.99 | 849.7 | 216.0 |
| 13 | Cool & Wet | `#1C6BA0` | 16.77 | 27.39% | 12.60 | 941.7 | 447.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 3.64 | 5.94% | 13.33 | 912.2 | 315.4 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 14.95 | 774.1 | 72 | 43.987 | 12.496 |
| Coldest pixel | 11.85 | 931.5 | 665 | 43.937 | 12.446 |
| Wettest pixel | 11.89 | 1,004.2 | 580 | 43.895 | 12.461 |
| Driest pixel | 14.85 | 769.7 | 94 | 43.995 | 12.512 |
| Highest pixel | 12.07 | 937.1 | 714 | 43.932 | 12.452 |
| Lowest pixel | 14.88 | 770.5 | 48 | 43.992 | 12.511 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| San Marino | 43.936 | 12.442 | 531 | 12.19 | 918.5 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
