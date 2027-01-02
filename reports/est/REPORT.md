# Estonia (EST) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 45,516 km² (1,970,327 grid pixels; `104,657` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (58.7°N, 25.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Estonia Thermo-Pluviometric Map](../../outputs_web/est/map_4x5.jpg)

![Estonia Climate-Topography Summary](../../outputs_web/est/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.85°C` to `7.34°C` (median `5.85°C`, mean `5.87°C`, tertiles `T1 = 5.65°C`, `T2 = 5.95°C`).
- **Annual Precipitation (BIO12):** `575.3` to `857.2 mm/yr` (median `721.7 mm/yr`, mean `724.3 mm/yr`, tertiles `P1 = 706.1 mm/yr`, `P2 = 742.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-10 m` to `309 m` (median `52 m`, mean `56 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.58%` (8,912.8 km²).
- **Empirical Lapse Rate:** `-4.25°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.716` for BIO1 vs elevation, `r = 0.343` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,734.90 | 6.01% | 5.43 | 690.3 | 64.2 |
| 21 | Moderate & Dry | `#F2B980` | 3,524.49 | 7.74% | 5.82 | 694.1 | 58.7 |
| 31 | Hot & Dry | `#D95F02` | 8,912.78 | 19.58% | 6.46 | 661.0 | 24.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 5,196.77 | 11.42% | 5.41 | 723.4 | 86.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,330.22 | 13.91% | 5.78 | 723.0 | 61.8 |
| 32 | Hot & Moderate | `#994D32` | 3,645.13 | 8.01% | 6.19 | 720.4 | 25.7 |
| 13 | Cool & Wet | `#1C6BA0` | 4,722.70 | 10.38% | 5.45 | 767.0 | 102.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 6,553.01 | 14.40% | 5.76 | 781.2 | 61.6 |
| 33 | Hot & Wet | `#2E1E36` | 3,896.49 | 8.56% | 6.05 | 780.2 | 29.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 7.34 | 632.1 | 0 | 57.891 | 22.041 |
| Coldest pixel | 4.85 | 856.7 | 296 | 57.713 | 27.061 |
| Wettest pixel | 4.95 | 857.2 | 272 | 57.697 | 27.070 |
| Driest pixel | 6.85 | 575.3 | 8 | 58.598 | 22.687 |
| Highest pixel | 4.85 | 856.1 | 309 | 57.715 | 27.061 |
| Lowest pixel | 5.65 | 645.8 | -10 | 59.513 | 26.528 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tallinn | 59.434 | 24.728 | 18 | 5.95 | 684.8 | 31 (Hot & Dry) |
| Tartu | 58.384 | 26.710 | 60 | 5.89 | 692.1 | 21 (Moderate & Dry) |
| Narva | 59.378 | 28.160 | 28 | 5.45 | 731.1 | 12 (Cool & Moderate) |
| Kohtla-Järve | 59.400 | 27.283 | 64 | 5.45 | 741.4 | 12 (Cool & Moderate) |
| Pärnu | 58.375 | 24.514 | 4 | 6.35 | 740.2 | 32 (Hot & Moderate) |
| Viljandi | 58.364 | 25.590 | 75 | 5.74 | 784.7 | 23 (Moderate & Wet) |
| Haapsalu | 58.943 | 23.541 | 10 | 6.45 | 724.4 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
