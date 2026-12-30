# Tanzania (TZA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 940,594 km² (3,768,834 grid pixels; `1,112,346` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (6.3°S, 34.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Tanzania Thermo-Pluviometric Map](../../outputs_web/tza/map_4x5.jpg)

![Tanzania Climate-Topography Summary](../../outputs_web/tza/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-6.59°C` to `28.65°C` (median `22.92°C`, mean `22.52°C`, tertiles `T1 = 22.02°C`, `T2 = 23.45°C`).
- **Annual Precipitation (BIO12):** `324.7` to `6,219.9 mm/yr` (median `932.9 mm/yr`, mean `988.2 mm/yr`, tertiles `P1 = 828.6 mm/yr`, `P2 = 1041.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `5,789 m` (median `1,132 m`, mean `1,017 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `14.53%` (136,643.0 km²).
- **Empirical Lapse Rate:** `-5.99°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.851` for BIO1 vs elevation, `r = 0.128` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 102,759.91 | 10.92% | 20.75 | 693.8 | 1,381.1 |
| 21 | Moderate & Dry | `#F2B980` | 90,931.71 | 9.67% | 22.77 | 691.6 | 1,134.9 |
| 31 | Hot & Dry | `#D95F02` | 119,839.85 | 12.74% | 24.72 | 680.3 | 698.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 74,128.54 | 7.88% | 20.32 | 937.6 | 1,399.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 125,593.23 | 13.35% | 22.85 | 940.2 | 1,071.1 |
| 32 | Hot & Moderate | `#994D32` | 113,809.70 | 12.10% | 24.62 | 923.8 | 507.1 |
| 13 | Cool & Wet | `#1C6BA0` | 136,643.02 | 14.53% | 19.20 | 1,409.3 | 1,469.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 90,265.35 | 9.60% | 22.87 | 1,310.4 | 1,024.5 |
| 33 | Hot & Wet | `#2E1E36` | 86,623.10 | 9.21% | 24.82 | 1,272.5 | 440.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.65 | 356.0 | 600 | -2.530 | 35.949 |
| Coldest pixel | -6.59 | 3,932.6 | 5,783 | -3.064 | 37.356 |
| Wettest pixel | 16.10 | 6,219.9 | 1,743 | -9.280 | 33.981 |
| Driest pixel | 25.24 | 324.7 | 697 | -7.129 | 35.971 |
| Highest pixel | -6.47 | 3,831.7 | 5,789 | -3.078 | 37.356 |
| Lowest pixel | 25.85 | 1,397.2 | 0 | -4.860 | 39.683 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dar es Salaam | -6.798 | 39.266 | 12 | 26.05 | 1,184.6 | 33 (Hot & Wet) |
| Moshi | -3.340 | 37.340 | 875 | 22.95 | 1,161.0 | 23 (Moderate & Wet) |
| Mwanza | -2.520 | 32.930 | 1,285 | 22.34 | 1,070.3 | 23 (Moderate & Wet) |
| Zanzibar | -6.160 | 39.200 | 8 | 26.25 | 1,561.1 | 33 (Hot & Wet) |
| Arusha | -3.360 | 36.670 | 1,420 | 19.18 | 872.4 | 12 (Cool & Moderate) |
| Mbeya | -8.890 | 33.430 | 1,754 | 18.24 | 1,208.5 | 13 (Cool & Wet) |
| Morogoro | -6.820 | 37.660 | 504 | 24.03 | 882.8 | 32 (Hot & Moderate) |
| Tanga | -5.070 | 39.090 | 19 | 26.19 | 1,165.3 | 33 (Hot & Wet) |
| Dodoma | -6.183 | 35.750 | 1,129 | 22.73 | 679.5 | 21 (Moderate & Dry) |
| Kigoma | -4.880 | 29.610 | 770 | 24.75 | 1,048.4 | 33 (Hot & Wet) |
| Tabora | -5.020 | 32.800 | 1,195 | 23.30 | 965.7 | 22 (Moderate & Moderate) |
| Musoma | -1.490 | 33.800 | 1,133 | 23.33 | 930.1 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
