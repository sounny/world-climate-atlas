# Azerbaijan (AZE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 86,234 km² (2,092,685 grid pixels; `133,864` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (40.3°N, 47.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Azerbaijan Thermo-Pluviometric Map](../../outputs_web/aze/map_4x5.jpg)

![Azerbaijan Climate-Topography Summary](../../outputs_web/aze/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-10.14°C` to `16.55°C` (median `13.74°C`, mean `11.99°C`, tertiles `T1 = 11.67°C`, `T2 = 14.94°C`).
- **Annual Precipitation (BIO12):** `174.2` to `1,798.1 mm/yr` (median `452.7 mm/yr`, mean `531.6 mm/yr`, tertiles `P1 = 367.9 mm/yr`, `P2 = 600.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-31 m` to `4,307 m` (median `334 m`, mean `648 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.08%` (21,625.5 km²).
- **Empirical Lapse Rate:** `-5.96°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.971` for BIO1 vs elevation, `r = 0.659` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 61.98 | 0.07% | 11.15 | 345.8 | 1,104.3 |
| 21 | Moderate & Dry | `#F2B980` | 8,720.54 | 10.11% | 13.92 | 305.3 | 335.0 |
| 31 | Hot & Dry | `#D95F02` | 19,962.28 | 23.15% | 15.87 | 306.4 | 35.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 7,057.32 | 8.18% | 9.68 | 513.8 | 1,057.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 14,052.01 | 16.30% | 13.56 | 461.5 | 387.5 |
| 32 | Hot & Moderate | `#994D32` | 7,635.42 | 8.85% | 15.45 | 419.6 | 48.9 |
| 13 | Cool & Wet | `#1C6BA0` | 21,625.50 | 25.08% | 5.58 | 824.4 | 1,696.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 5,972.20 | 6.93% | 13.26 | 817.4 | 377.2 |
| 33 | Hot & Wet | `#2E1E36` | 1,147.09 | 1.33% | 15.71 | 884.5 | -0.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 16.55 | 313.6 | -4 | 40.112 | 47.581 |
| Coldest pixel | -10.14 | 952.7 | 4,234 | 41.270 | 48.006 |
| Wettest pixel | -4.32 | 1,798.1 | 3,319 | 41.859 | 46.754 |
| Driest pixel | 15.25 | 174.2 | -28 | 40.313 | 50.605 |
| Highest pixel | -9.41 | 1,096.5 | 4,307 | 41.218 | 47.870 |
| Lowest pixel | 16.05 | 336.9 | -31 | 39.298 | 49.200 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Baku | 40.397 | 49.860 | 21 | 14.84 | 230.7 | 21 (Moderate & Dry) |
| Ganca | 40.685 | 46.350 | 421 | 13.68 | 451.7 | 22 (Moderate & Moderate) |
| Sumqayt | 40.580 | 49.630 | -8 | 14.75 | 236.5 | 21 (Moderate & Dry) |
| Naxcivan | 39.209 | 45.412 | 885 | 14.39 | 317.0 | 21 (Moderate & Dry) |
| Şirvan | 39.932 | 48.920 | -6 | 15.85 | 255.1 | 31 (Hot & Dry) |
| Saki | 41.192 | 47.170 | 550 | 13.00 | 883.4 | 23 (Moderate & Wet) |
| Lankaran | 38.754 | 48.851 | -17 | 16.06 | 1,011.7 | 33 (Hot & Wet) |
| Stepanakert | 39.816 | 46.752 | 859 | 10.60 | 745.4 | 13 (Cool & Wet) |
| Yevlax | 40.617 | 47.150 | 15 | 15.85 | 367.0 | 31 (Hot & Dry) |
| Goycay | 40.653 | 47.741 | 118 | 14.23 | 574.6 | 22 (Moderate & Moderate) |
| Tovuz | 40.992 | 45.629 | 419 | 13.51 | 426.8 | 22 (Moderate & Moderate) |
| Qabala | 40.981 | 47.846 | 785 | 10.57 | 801.0 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
