# United Kingdom (GBR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 245,863 km² (998,386 grid pixels; `501,096` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (54.2°N, 2.9°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![United Kingdom Thermo-Pluviometric Map](../../outputs_web/gbr/map_4x5.jpg)

![United Kingdom Climate-Topography Summary](../../outputs_web/gbr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `2.06°C` to `12.15°C` (median `9.42°C`, mean `9.12°C`, tertiles `T1 = 8.77°C`, `T2 = 9.85°C`).
- **Annual Precipitation (BIO12):** `538.2` to `5,128.8 mm/yr` (median `1,061.7 mm/yr`, mean `1,211.8 mm/yr`, tertiles `P1 = 855.0 mm/yr`, `P2 = 1332.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-9 m` to `1,258 m` (median `109 m`, mean `159 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `22.25%` (54,693.9 km²).
- **Empirical Lapse Rate:** `-6.20°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.872` for BIO1 vs elevation, `r = 0.575` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,233.02 | 0.50% | 8.46 | 808.3 | 218.0 |
| 21 | Moderate & Dry | `#F2B980` | 26,027.23 | 10.59% | 9.51 | 745.4 | 91.7 |
| 31 | Hot & Dry | `#D95F02` | 54,693.87 | 22.25% | 10.24 | 689.7 | 48.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 29,541.11 | 12.02% | 8.01 | 1,116.6 | 240.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 25,920.60 | 10.54% | 9.32 | 1,063.7 | 110.4 |
| 32 | Hot & Moderate | `#994D32` | 26,492.66 | 10.78% | 10.41 | 1,031.4 | 74.7 |
| 13 | Cool & Wet | `#1C6BA0` | 51,179.99 | 20.82% | 7.48 | 1,974.8 | 356.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 26,371.75 | 10.73% | 9.24 | 1,684.8 | 121.0 |
| 33 | Hot & Wet | `#2E1E36` | 4,402.39 | 1.79% | 10.19 | 1,461.3 | 102.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 12.15 | 886.0 | 2 | 49.897 | -6.377 |
| Coldest pixel | 2.06 | 1,590.7 | 1,258 | 57.072 | -3.665 |
| Wettest pixel | 9.27 | 5,128.8 | 116 | 57.812 | -8.560 |
| Driest pixel | 10.75 | 538.2 | 1 | 51.729 | 0.717 |
| Highest pixel | 2.06 | 1,590.7 | 1,258 | 57.072 | -3.665 |
| Lowest pixel | 10.42 | 609.5 | -9 | 52.566 | -0.166 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| London | 51.502 | -0.119 | 10 | 10.65 | 648.2 | 31 (Hot & Dry) |
| Birmingham | 52.477 | -1.922 | 149 | 9.63 | 769.7 | 21 (Moderate & Dry) |
| Manchester | 53.475 | -2.249 | 36 | 9.61 | 1,233.7 | 22 (Moderate & Moderate) |
| Leeds | 53.790 | -1.551 | 30 | 9.65 | 844.1 | 21 (Moderate & Dry) |
| Sheffield | 53.367 | -1.500 | 130 | 9.20 | 935.3 | 22 (Moderate & Moderate) |
| Glasgow | 55.862 | -4.239 | 36 | 9.35 | 1,385.7 | 23 (Moderate & Wet) |
| Newcastle | 54.990 | -1.612 | 58 | 9.54 | 696.9 | 21 (Moderate & Dry) |
| Cardiff | 51.483 | -3.168 | 12 | 10.72 | 1,075.4 | 32 (Hot & Moderate) |
| Nottingham | 52.941 | -1.166 | 27 | 10.05 | 659.0 | 31 (Hot & Dry) |
| Liverpool | 53.405 | -2.962 | 52 | 10.06 | 869.2 | 32 (Hot & Moderate) |
| Southend-on-Sea | 51.550 | 0.720 | 26 | 10.75 | 616.8 | 31 (Hot & Dry) |
| Bristol | 51.450 | -2.583 | 14 | 10.55 | 875.2 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
