# Saint Helena, Ascension and Tristan da Cunha (SHN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 417 km² (196 grid pixels; `715` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (25.7°S, 10.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saint Helena, Ascension and Tristan da Cunha Thermo-Pluviometric Map](../../outputs_web/shn/map_4x5.jpg)

![Saint Helena, Ascension and Tristan da Cunha Climate-Topography Summary](../../outputs_web/shn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `7.17°C` to `24.63°C` (median `20.79°C`, mean `17.30°C`, tertiles `T1 = 12.75°C`, `T2 = 21.04°C`).
- **Annual Precipitation (BIO12):** `195.4` to `4,246.1 mm/yr` (median `587.6 mm/yr`, mean `1,990.6 mm/yr`, tertiles `P1 = 522.7 mm/yr`, `P2 = 3656.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,716 m` (median `301 m`, mean `367 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `30.10%` (125.6 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-1.10°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.518` for BIO1 vs elevation, `r = 0.427` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 19.16 | 4.59% | 20.86 | 481.6 | 486.1 |
| 31 | Hot & Dry | `#D95F02` | 121.34 | 29.08% | 23.64 | 272.0 | 181.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 12.77 | 3.06% | 11.42 | 3,554.5 | 270.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 104.31 | 25.00% | 18.10 | 1,684.4 | 329.3 |
| 32 | Hot & Moderate | `#994D32` | 19.16 | 4.59% | 21.14 | 554.2 | 91.1 |
| 13 | Cool & Wet | `#1C6BA0` | 125.60 | 30.10% | 10.43 | 3,983.6 | 629.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 14.90 | 3.57% | 13.49 | 3,775.8 | 226.6 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.63 | 214.6 | 18 | -7.901 | -14.398 |
| Coldest pixel | 7.17 | 4,167.8 | 1,716 | -37.106 | -12.287 |
| Wettest pixel | 8.96 | 4,246.1 | 1,198 | -37.119 | -12.271 |
| Driest pixel | 24.55 | 195.4 | 42 | -7.981 | -14.399 |
| Highest pixel | 7.17 | 4,167.8 | 1,716 | -37.106 | -12.287 |
| Lowest pixel | 11.76 | 3,755.5 | 0 | -40.306 | -9.897 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
