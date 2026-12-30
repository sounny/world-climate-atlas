# Tunisia (TUN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 154,881 km² (1,412,241 grid pixels; `220,437` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (34.1°N, 9.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Tunisia Thermo-Pluviometric Map](../../outputs_web/tun/map_4x5.jpg)

![Tunisia Climate-Topography Summary](../../outputs_web/tun/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.65°C` to `23.05°C` (median `20.35°C`, mean `19.98°C`, tertiles `T1 = 19.51°C`, `T2 = 21.05°C`).
- **Annual Precipitation (BIO12):** `31.0` to `1,395.1 mm/yr` (median `164.2 mm/yr`, mean `237.0 mm/yr`, tertiles `P1 = 108.0 mm/yr`, `P2 = 270.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-22 m` to `1,507 m` (median `205 m`, mean `254 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `27.62%` (42,774.8 km²).
- **Empty Matrix Cells (`0.00%`):** 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-6.70°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.685` for BIO1 vs elevation, `r = 0.245` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 90.04 | 0.06% | 19.41 | 98.5 | 545.9 |
| 21 | Moderate & Dry | `#F2B980` | 8,768.92 | 5.66% | 20.51 | 90.3 | 353.0 |
| 31 | Hot & Dry | `#D95F02` | 42,768.08 | 27.61% | 21.77 | 71.7 | 194.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 8,762.23 | 5.66% | 18.77 | 212.9 | 495.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 32,426.16 | 20.94% | 20.38 | 171.8 | 151.4 |
| 32 | Hot & Moderate | `#994D32` | 10,438.65 | 6.74% | 21.65 | 129.5 | 66.1 |
| 13 | Cool & Wet | `#1C6BA0` | 42,774.77 | 27.62% | 17.64 | 497.1 | 404.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 8,852.27 | 5.72% | 19.79 | 314.7 | 74.5 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 23.05 | 31.3 | 294 | 30.261 | 9.554 |
| Coldest pixel | 12.65 | 415.3 | 1,446 | 35.203 | 8.680 |
| Wettest pixel | 16.84 | 1,395.1 | 317 | 36.904 | 8.646 |
| Driest pixel | 22.99 | 31.0 | 302 | 30.239 | 9.561 |
| Highest pixel | 12.83 | 411.8 | 1,507 | 35.206 | 8.684 |
| Lowest pixel | 22.71 | 101.6 | -22 | 34.091 | 7.748 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tunis | 36.803 | 10.180 | 12 | 18.95 | 486.3 | 13 (Cool & Wet) |
| Sfax | 34.750 | 10.720 | 17 | 20.10 | 237.2 | 22 (Moderate & Moderate) |
| Sousse | 35.830 | 10.625 | 29 | 19.65 | 357.4 | 23 (Moderate & Wet) |
| Gabès | 33.900 | 10.100 | 6 | 20.37 | 188.8 | 22 (Moderate & Moderate) |
| Zarzis | 33.510 | 11.100 | 16 | 20.08 | 244.1 | 22 (Moderate & Moderate) |
| Qairouan | 35.680 | 10.100 | 65 | 19.95 | 312.7 | 23 (Moderate & Wet) |
| Bizerte | 37.290 | 9.855 | 38 | 18.35 | 769.6 | 13 (Cool & Wet) |
| Gafsa | 34.420 | 8.780 | 294 | 20.06 | 158.4 | 22 (Moderate & Moderate) |
| Nabeul | 36.460 | 10.730 | 18 | 18.65 | 441.3 | 13 (Cool & Wet) |
| L'Ariana | 36.867 | 10.200 | 7 | 18.75 | 528.1 | 13 (Cool & Wet) |
| Qasserine | 35.180 | 8.830 | 648 | 17.26 | 280.2 | 13 (Cool & Wet) |
| Kasserine | 35.217 | 8.717 | 1,322 | 13.48 | 391.5 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
