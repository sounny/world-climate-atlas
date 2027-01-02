# Benin (BEN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 115,290 km² (1,483,535 grid pixels; `138,218` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (9.7°N, 2.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Benin Thermo-Pluviometric Map](../../outputs_web/ben/map_4x5.jpg)

![Benin Climate-Topography Summary](../../outputs_web/ben/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.75°C` to `29.64°C` (median `27.05°C`, mean `27.38°C`, tertiles `T1 = 26.80°C`, `T2 = 27.64°C`).
- **Annual Precipitation (BIO12):** `653.6` to `1,483.5 mm/yr` (median `1,103.9 mm/yr`, mean `1,084.9 mm/yr`, tertiles `P1 = 1050.6 mm/yr`, `P2 = 1148.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `668 m` (median `282 m`, mean `266 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `27.16%` (31,312.8 km²).
- **Empirical Lapse Rate:** `-3.49°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.259` for BIO1 vs elevation, `r = 0.264` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,087.21 | 0.94% | 26.62 | 1,025.5 | 253.1 |
| 21 | Moderate & Dry | `#F2B980` | 6,030.17 | 5.23% | 27.18 | 1,018.6 | 164.5 |
| 31 | Hot & Dry | `#D95F02` | 31,312.80 | 27.16% | 28.72 | 924.5 | 243.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 10,722.65 | 9.30% | 26.59 | 1,113.7 | 298.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 20,961.85 | 18.18% | 27.12 | 1,102.4 | 229.3 |
| 32 | Hot & Moderate | `#994D32` | 6,745.60 | 5.85% | 27.97 | 1,085.0 | 309.1 |
| 13 | Cool & Wet | `#1C6BA0` | 26,620.32 | 23.09% | 26.43 | 1,221.3 | 325.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 11,438.08 | 9.92% | 26.98 | 1,185.7 | 250.6 |
| 33 | Hot & Wet | `#2E1E36` | 371.78 | 0.32% | 27.82 | 1,169.7 | 345.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.64 | 850.1 | 163 | 11.447 | 1.487 |
| Coldest pixel | 24.75 | 1,304.5 | 665 | 10.288 | 1.531 |
| Wettest pixel | 26.35 | 1,483.5 | 33 | 6.712 | 2.784 |
| Driest pixel | 29.54 | 653.6 | 162 | 12.171 | 3.096 |
| Highest pixel | 24.75 | 1,308.8 | 668 | 10.288 | 1.544 |
| Lowest pixel | 26.65 | 1,196.7 | 0 | 6.495 | 2.436 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Cotonou | 6.363 | 2.404 | 7 | 26.55 | 1,222.1 | 13 (Cool & Wet) |
| Porto-Novo | 6.483 | 2.617 | 20 | 26.49 | 1,293.6 | 13 (Cool & Wet) |
| Djougou | 9.700 | 1.680 | 435 | 26.15 | 1,229.5 | 13 (Cool & Wet) |
| Parakou | 9.340 | 2.620 | 363 | 26.44 | 1,232.9 | 13 (Cool & Wet) |
| Kandi | 11.130 | 2.940 | 297 | 28.32 | 1,003.0 | 31 (Hot & Dry) |
| Lokossa | 6.615 | 1.715 | 30 | 26.83 | 986.8 | 21 (Moderate & Dry) |
| Ouidah | 6.360 | 2.090 | 14 | 26.81 | 1,101.1 | 22 (Moderate & Moderate) |
| Abomey | 7.190 | 1.990 | 231 | 26.32 | 1,235.7 | 13 (Cool & Wet) |
| Natitingou | 10.320 | 1.390 | 437 | 26.02 | 1,155.7 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
