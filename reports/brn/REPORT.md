# Brunei (BRN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 5,777 km² (1,812,628 grid pixels; `7,249` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (4.5°N, 114.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Brunei Thermo-Pluviometric Map](../../outputs_web/brn/map_4x5.jpg)

![Brunei Climate-Topography Summary](../../outputs_web/brn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `17.96°C` to `27.24°C` (median `26.43°C`, mean `26.14°C`, tertiles `T1 = 26.22°C`, `T2 = 26.61°C`).
- **Annual Precipitation (BIO12):** `3050.7` to `6,221.8 mm/yr` (median `3,750.7 mm/yr`, mean `3,904.9 mm/yr`, tertiles `P1 = 3612.9 mm/yr`, `P2 = 3923.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `1,612 m` (median `47 m`, mean `98 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.74%` (1,486.8 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry).
- **Empirical Lapse Rate:** `-5.50°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.974` for BIO1 vs elevation, `r = 0.781` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 453.09 | 7.84% | 26.53 | 3,527.2 | 39.4 |
| 31 | Hot & Dry | `#D95F02` | 1,472.57 | 25.49% | 26.77 | 3,424.9 | 21.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 438.91 | 7.60% | 26.10 | 3,807.8 | 72.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,201.63 | 20.80% | 26.39 | 3,742.4 | 44.3 |
| 32 | Hot & Moderate | `#994D32` | 285.11 | 4.94% | 26.75 | 3,740.2 | 26.2 |
| 13 | Cool & Wet | `#1C6BA0` | 1,486.75 | 25.74% | 25.00 | 4,610.0 | 273.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 270.89 | 4.69% | 26.34 | 4,173.6 | 51.1 |
| 33 | Hot & Wet | `#2E1E36` | 168.03 | 2.91% | 26.71 | 4,154.6 | 15.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.24 | 3,244.7 | 10 | 5.021 | 114.988 |
| Coldest pixel | 17.96 | 5,429.2 | 1,548 | 4.321 | 115.354 |
| Wettest pixel | 23.66 | 6,221.8 | 547 | 4.620 | 115.296 |
| Driest pixel | 26.84 | 3,050.7 | 12 | 4.587 | 114.129 |
| Highest pixel | 18.29 | 5,430.4 | 1,612 | 4.318 | 115.353 |
| Lowest pixel | 26.84 | 3,286.7 | -4 | 4.774 | 114.613 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bandar Seri Begawan | 4.883 | 114.933 | 6 | 27.00 | 3,549.6 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
