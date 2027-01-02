# Eritrea (ERI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 120,468 km² (1,379,890 grid pixels; `149,468` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.4°N, 38.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Eritrea Thermo-Pluviometric Map](../../outputs_web/eri/map_4x5.jpg)

![Eritrea Climate-Topography Summary](../../outputs_web/eri/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.12°C` to `32.65°C` (median `28.02°C`, mean `26.63°C`, tertiles `T1 = 26.46°C`, `T2 = 28.85°C`).
- **Annual Precipitation (BIO12):** `42.5` to `1,025.6 mm/yr` (median `272.3 mm/yr`, mean `316.0 mm/yr`, tertiles `P1 = 182.0 mm/yr`, `P2 = 377.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-119 m` to `2,969 m` (median `653 m`, mean `759 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.31%` (30,486.7 km²).
- **Empirical Lapse Rate:** `-6.32°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.966` for BIO1 vs elevation, `r = 0.765` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 313.50 | 0.26% | 25.83 | 160.0 | 1,013.7 |
| 21 | Moderate & Dry | `#F2B980` | 9,355.79 | 7.77% | 28.32 | 131.8 | 470.9 |
| 31 | Hot & Dry | `#D95F02` | 30,486.71 | 25.31% | 29.71 | 111.3 | 158.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 10,689.08 | 8.87% | 23.78 | 302.0 | 1,220.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 21,240.31 | 17.63% | 27.89 | 272.5 | 640.4 |
| 32 | Hot & Moderate | `#994D32` | 8,226.62 | 6.83% | 29.36 | 243.0 | 375.0 |
| 13 | Cool & Wet | `#1C6BA0` | 29,153.51 | 24.20% | 21.81 | 572.6 | 1,517.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 9,559.82 | 7.94% | 27.55 | 519.0 | 734.3 |
| 33 | Hot & Wet | `#2E1E36` | 1,442.76 | 1.20% | 29.09 | 502.1 | 597.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 32.65 | 117.8 | -104 | 14.520 | 40.130 |
| Coldest pixel | 13.12 | 752.0 | 2,886 | 14.753 | 39.522 |
| Wettest pixel | 16.80 | 1,025.6 | 2,285 | 14.681 | 39.355 |
| Driest pixel | 28.75 | 42.5 | 2 | 16.549 | 40.179 |
| Highest pixel | 13.24 | 739.8 | 2,969 | 14.761 | 39.531 |
| Lowest pixel | 32.65 | 83.4 | -119 | 14.458 | 40.261 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Asmara | 15.333 | 38.933 | 2,333 | 15.86 | 696.2 | 13 (Cool & Wet) |
| Mendefera | 14.886 | 38.816 | 1,984 | 18.75 | 478.1 | 13 (Cool & Wet) |
| Keren | 15.781 | 38.454 | 1,390 | 22.19 | 520.0 | 13 (Cool & Wet) |
| Massawa | 15.610 | 39.450 | 6 | 29.22 | 214.5 | 32 (Hot & Moderate) |
| Assab | 13.010 | 42.730 | 22 | 28.99 | 59.3 | 31 (Hot & Dry) |
| Agordat | 15.549 | 37.887 | 612 | 28.32 | 312.7 | 22 (Moderate & Moderate) |
| Tessenei | 15.110 | 36.657 | 593 | 29.15 | 324.6 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
