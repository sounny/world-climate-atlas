# Senegal (SEN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 196,894 km² (2,638,503 grid pixels; `239,819` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (14.4°N, 14.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Senegal Thermo-Pluviometric Map](../../outputs_web/sen/map_4x5.jpg)

![Senegal Climate-Topography Summary](../../outputs_web/sen/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.88°C` to `31.05°C` (median `28.85°C`, mean `28.62°C`, tertiles `T1 = 28.25°C`, `T2 = 29.35°C`).
- **Annual Precipitation (BIO12):** `207.0` to `1,512.6 mm/yr` (median `607.5 mm/yr`, mean `648.9 mm/yr`, tertiles `P1 = 487.6 mm/yr`, `P2 = 736.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-5 m` to `616 m` (median `45 m`, mean `50 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `15.76%` (31,036.6 km²).
- **Empirical Lapse Rate:** `-0.93°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = 0.314` for BIO1 vs elevation, `r = 0.396` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 24,117.62 | 12.25% | 26.85 | 384.9 | 31.1 |
| 21 | Moderate & Dry | `#F2B980` | 20,009.98 | 10.16% | 28.81 | 359.7 | 36.7 |
| 31 | Hot & Dry | `#D95F02` | 21,503.79 | 10.92% | 30.00 | 340.2 | 41.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 21,548.41 | 10.94% | 27.18 | 592.6 | 22.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 13,046.41 | 6.63% | 28.80 | 593.6 | 44.1 |
| 32 | Hot & Moderate | `#994D32` | 31,036.56 | 15.76% | 29.89 | 625.4 | 61.4 |
| 13 | Cool & Wet | `#1C6BA0` | 19,456.49 | 9.88% | 27.39 | 1,080.1 | 34.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 29,513.87 | 14.99% | 28.80 | 996.2 | 91.9 |
| 33 | Hot & Wet | `#2E1E36` | 16,661.02 | 8.46% | 29.63 | 817.6 | 71.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 31.05 | 289.0 | 6 | 16.045 | -13.377 |
| Coldest pixel | 23.88 | 375.4 | 48 | 14.720 | -17.497 |
| Wettest pixel | 26.64 | 1,512.6 | 460 | 12.309 | -12.355 |
| Driest pixel | 26.48 | 207.0 | 1 | 16.522 | -16.269 |
| Highest pixel | 26.47 | 1,387.5 | 616 | 12.377 | -12.543 |
| Lowest pixel | 24.79 | 393.0 | -5 | 14.842 | -17.240 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dakar | 14.718 | -17.475 | 33 | 23.95 | 386.5 | 11 (Cool & Dry) |
| Thiès | 14.810 | -16.930 | 63 | 25.77 | 498.8 | 12 (Cool & Moderate) |
| Kaolack | 14.150 | -16.100 | 1 | 27.35 | 578.9 | 12 (Cool & Moderate) |
| Saint-Louis | 16.020 | -16.510 | 1 | 24.40 | 256.5 | 11 (Cool & Dry) |
| Ziguinchor | 12.590 | -16.290 | 0 | 27.55 | 1,261.1 | 13 (Cool & Wet) |
| Diourbel | 14.660 | -16.240 | 9 | 27.05 | 482.3 | 11 (Cool & Dry) |
| Tambacounda | 13.780 | -13.680 | 44 | 29.75 | 741.6 | 33 (Hot & Wet) |
| Louga | 15.610 | -16.250 | 35 | 26.85 | 354.5 | 11 (Cool & Dry) |
| Kolda | 12.910 | -14.950 | 37 | 28.08 | 1,040.1 | 13 (Cool & Wet) |
| Fatick | 14.344 | -16.416 | 4 | 27.12 | 556.8 | 12 (Cool & Moderate) |
| Kédougou | 12.560 | -12.180 | 119 | 28.75 | 1,140.4 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
