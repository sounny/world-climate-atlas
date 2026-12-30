# Saint Pierre and Miquelon (SPM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 227 km² (705,882 grid pixels; `528` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.9°N, 56.3°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saint Pierre and Miquelon Thermo-Pluviometric Map](../../outputs_web/spm/map_4x5.jpg)

![Saint Pierre and Miquelon Climate-Topography Summary](../../outputs_web/spm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.95°C` to `5.65°C` (median `5.40°C`, mean `5.38°C`, tertiles `T1 = 5.27°C`, `T2 = 5.49°C`).
- **Annual Precipitation (BIO12):** `1361.9` to `1,780.5 mm/yr` (median `1,552.4 mm/yr`, mean `1,560.2 mm/yr`, tertiles `P1 = 1505.6 mm/yr`, `P2 = 1603.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `229 m` (median `69 m`, mean `72 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.81%` (58.7 km²).
- **Empirical Lapse Rate:** `-1.61°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.868` for BIO1 vs elevation, `r = 0.692` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.39 | 0.17% | 5.25 | 1,498.3 | 103.3 |
| 21 | Moderate & Dry | `#F2B980` | 21.16 | 9.31% | 5.42 | 1,474.5 | 58.2 |
| 31 | Hot & Dry | `#D95F02` | 54.25 | 23.86% | 5.58 | 1,439.2 | 21.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 16.73 | 7.36% | 5.20 | 1,565.3 | 122.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 39.14 | 17.21% | 5.39 | 1,549.4 | 62.8 |
| 32 | Hot & Moderate | `#994D32` | 19.93 | 8.76% | 5.54 | 1,550.3 | 18.4 |
| 13 | Cool & Wet | `#1C6BA0` | 58.68 | 25.81% | 5.15 | 1,689.3 | 134.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 15.50 | 6.82% | 5.36 | 1,641.5 | 71.1 |
| 33 | Hot & Wet | `#2E1E36` | 1.62 | 0.71% | 5.54 | 1,618.7 | 70.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 5.65 | 1,392.2 | 2 | 46.962 | -56.321 |
| Coldest pixel | 4.95 | 1,692.5 | 181 | 47.038 | -56.329 |
| Wettest pixel | 4.95 | 1,780.5 | 204 | 47.046 | -56.304 |
| Driest pixel | 5.65 | 1,361.9 | 0 | 46.749 | -56.221 |
| Highest pixel | 4.97 | 1,772.4 | 230 | 47.044 | -56.303 |
| Lowest pixel | 5.55 | 1,465.5 | -3 | 47.103 | -56.392 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
