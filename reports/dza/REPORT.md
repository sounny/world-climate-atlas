# Algeria (DZA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 2,308,000 km² (3,240,112 grid pixels; `3,067,656` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (28.2°N, 2.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Algeria Thermo-Pluviometric Map](../../outputs_web/dza/map_4x5.jpg)

![Algeria Climate-Topography Summary](../../outputs_web/dza/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `7.43°C` to `28.45°C` (median `23.76°C`, mean `23.34°C`, tertiles `T1 = 22.85°C`, `T2 = 24.95°C`).
- **Annual Precipitation (BIO12):** `5.2` to `1,380.3 mm/yr` (median `27.7 mm/yr`, mean `74.6 mm/yr`, tertiles `P1 = 22.5 mm/yr`, `P2 = 38.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-30 m` to `2,650 m` (median `478 m`, mean `557 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `28.06%` (647,635.8 km²).
- **Empirical Lapse Rate:** `-3.26°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.500` for BIO1 vs elevation, `r = 0.246` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 31,379.88 | 1.36% | 22.13 | 13.9 | 1,065.4 |
| 21 | Moderate & Dry | `#F2B980` | 206,546.74 | 8.95% | 24.09 | 17.1 | 581.1 |
| 31 | Hot & Dry | `#D95F02` | 530,514.61 | 22.99% | 26.55 | 18.1 | 401.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 90,317.32 | 3.91% | 22.30 | 32.3 | 745.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 452,082.36 | 19.59% | 23.75 | 29.3 | 472.5 |
| 32 | Hot & Moderate | `#994D32` | 227,825.90 | 9.87% | 26.20 | 26.0 | 489.6 |
| 13 | Cool & Wet | `#1C6BA0` | 647,635.85 | 28.06% | 19.29 | 201.1 | 705.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 108,316.25 | 4.69% | 23.56 | 52.2 | 571.7 |
| 33 | Hot & Wet | `#2E1E36` | 13,380.95 | 0.58% | 26.61 | 48.8 | 617.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.45 | 14.1 | 142 | 26.108 | 1.836 |
| Coldest pixel | 7.43 | 960.8 | 2,034 | 36.445 | 4.229 |
| Wettest pixel | 16.47 | 1,380.3 | 396 | 36.915 | 8.644 |
| Driest pixel | 24.85 | 5.2 | 639 | 22.269 | 9.598 |
| Highest pixel | 14.93 | 153.4 | 2,650 | 23.291 | 5.533 |
| Lowest pixel | 23.05 | 95.7 | -30 | 33.966 | 6.064 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Algiers | 36.765 | 3.049 | 100 | 18.13 | 762.7 | 13 (Cool & Wet) |
| Oran | 35.712 | -0.622 | 36 | 18.87 | 310.2 | 13 (Cool & Wet) |
| Constantine | 36.360 | 6.600 | 583 | 16.57 | 526.6 | 13 (Cool & Wet) |
| Blida | 36.420 | 2.830 | 805 | 14.64 | 912.5 | 13 (Cool & Wet) |
| Annaba | 36.920 | 7.760 | 15 | 19.14 | 706.8 | 13 (Cool & Wet) |
| Chlef | 36.170 | 1.320 | 96 | 19.23 | 345.7 | 13 (Cool & Wet) |
| Arak | 25.280 | 3.750 | 710 | 25.82 | 28.6 | 32 (Hot & Moderate) |
| Béjaïa | 36.760 | 5.070 | 163 | 17.64 | 766.2 | 13 (Cool & Wet) |
| Batna | 35.570 | 6.170 | 1,028 | 15.14 | 351.3 | 13 (Cool & Wet) |
| Sétif | 36.180 | 5.400 | 1,060 | 14.20 | 513.2 | 13 (Cool & Wet) |
| Tlimcen | 34.890 | -1.320 | 764 | 15.95 | 408.6 | 13 (Cool & Wet) |
| Skikda | 36.880 | 6.900 | 85 | 18.26 | 751.9 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
