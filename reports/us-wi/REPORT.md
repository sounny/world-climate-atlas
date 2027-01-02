# Wisconsin (US-WI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 145,276 km² (3,064,274 grid pixels; `239,172` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (44.6°N, 89.7°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![Wisconsin Thermo-Pluviometric Map](../../outputs_web/us-wi/map_4x5.jpg)

![Wisconsin Climate-Topography Summary](../../outputs_web/us-wi/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.55°C` to `9.54°C` (median `7.31°C`, mean `7.12°C`, tertiles `T1 = 6.45°C`, `T2 = 7.89°C`).
- **Annual Precipitation (BIO12):** `729.0` to `1,069.3 mm/yr` (median `860.6 mm/yr`, mean `869.4 mm/yr`, tertiles `P1 = 840.5 mm/yr`, `P2 = 884.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `151 m` to `592 m` (median `316 m`, mean `333 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `22.29%` (32,382.1 km²).
- **Empirical Lapse Rate:** `-5.52°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.749` for BIO1 vs elevation, `r = -0.056` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 21,162.18 | 14.57% | 5.65 | 815.7 | 401.4 |
| 21 | Moderate & Dry | `#F2B980` | 21,414.31 | 14.74% | 7.24 | 819.3 | 279.8 |
| 31 | Hot & Dry | `#D95F02` | 5,848.74 | 4.03% | 8.11 | 813.3 | 248.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 19,349.90 | 13.32% | 5.62 | 860.4 | 428.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 18,881.07 | 13.00% | 7.12 | 859.9 | 318.3 |
| 32 | Hot & Moderate | `#994D32` | 10,194.49 | 7.02% | 8.27 | 864.1 | 267.6 |
| 13 | Cool & Wet | `#1C6BA0` | 7,066.21 | 4.86% | 5.40 | 907.0 | 441.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 8,977.01 | 6.18% | 7.48 | 922.1 | 326.4 |
| 33 | Hot & Wet | `#2E1E36` | 32,382.14 | 22.29% | 8.62 | 937.3 | 287.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 9.54 | 873.2 | 180 | 42.547 | -90.637 |
| Coldest pixel | 4.55 | 860.4 | 562 | 46.115 | -89.035 |
| Wettest pixel | 9.25 | 1,069.3 | 203 | 42.513 | -87.844 |
| Driest pixel | 5.74 | 729.0 | 334 | 45.846 | -88.161 |
| Highest pixel | 5.30 | 885.2 | 592 | 45.421 | -89.508 |
| Lowest pixel | 9.05 | 974.8 | 151 | 42.773 | -87.799 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Milwaukee | 43.030 | -87.917 | 178 | 8.95 | 885.3 | 33 (Hot & Wet) |
| Madison | 43.073 | -89.401 | 274 | 8.70 | 908.9 | 33 (Hot & Wet) |
| Waukesha | 43.012 | -88.231 | 252 | 8.85 | 948.6 | 33 (Hot & Wet) |
| Appleton | 44.269 | -88.400 | 238 | 7.81 | 822.7 | 21 (Moderate & Dry) |
| Green Bay | 44.530 | -88.000 | 178 | 7.85 | 779.9 | 21 (Moderate & Dry) |
| Racine | 42.728 | -87.812 | 187 | 9.05 | 959.7 | 33 (Hot & Wet) |
| La Crosse | 43.801 | -91.239 | 205 | 8.55 | 794.4 | 31 (Hot & Dry) |
| Eau Claire | 44.811 | -91.498 | 244 | 7.50 | 803.9 | 21 (Moderate & Dry) |
| Wausau | 44.959 | -89.630 | 365 | 6.55 | 822.1 | 21 (Moderate & Dry) |
| Oshkosh | 44.025 | -88.543 | 237 | 8.05 | 779.6 | 31 (Hot & Dry) |
| Janesville | 42.683 | -89.022 | 237 | 9.12 | 910.2 | 33 (Hot & Wet) |
| Fond du Lac | 43.773 | -88.447 | 233 | 8.15 | 774.1 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
