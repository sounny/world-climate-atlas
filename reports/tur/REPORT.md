# Türkiye (TUR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 780,909 km² (1,699,694 grid pixels; `1,178,120` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (39.1°N, 35.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Türkiye Thermo-Pluviometric Map](../../outputs_web/tur/map_4x5.jpg)

![Türkiye Climate-Topography Summary](../../outputs_web/tur/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-13.65°C` to `20.45°C` (median `11.46°C`, mean `11.08°C`, tertiles `T1 = 9.56°C`, `T2 = 13.09°C`).
- **Annual Precipitation (BIO12):** `265.3` to `4,244.3 mm/yr` (median `663.4 mm/yr`, mean `739.9 mm/yr`, tertiles `P1 = 568.7 mm/yr`, `P2 = 794.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-7 m` to `4,962 m` (median `1,088 m`, mean `1,138 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `17.66%` (137,897.6 km²).
- **Empirical Lapse Rate:** `-5.69°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.912` for BIO1 vs elevation, `r = 0.193` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 47,905.93 | 6.13% | 7.84 | 487.7 | 1,607.7 |
| 21 | Moderate & Dry | `#F2B980` | 137,897.58 | 17.66% | 11.57 | 452.5 | 1,108.2 |
| 31 | Hot & Dry | `#D95F02` | 74,499.76 | 9.54% | 15.27 | 439.7 | 685.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 88,852.24 | 11.38% | 6.72 | 675.5 | 1,773.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 60,102.71 | 7.70% | 11.25 | 666.3 | 1,085.6 |
| 32 | Hot & Moderate | `#994D32` | 111,347.85 | 14.26% | 15.43 | 667.1 | 440.2 |
| 13 | Cool & Wet | `#1C6BA0` | 123,545.09 | 15.82% | 5.52 | 1,143.1 | 1,963.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 62,302.51 | 7.98% | 11.31 | 1,086.2 | 986.5 |
| 33 | Hot & Wet | `#2E1E36` | 74,455.65 | 9.53% | 15.67 | 1,020.7 | 427.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 20.45 | 796.7 | 4 | 36.333 | 30.259 |
| Coldest pixel | -13.65 | 1,005.1 | 4,962 | 39.705 | 44.299 |
| Wettest pixel | 8.08 | 4,244.3 | 1,203 | 41.496 | 41.623 |
| Driest pixel | 10.25 | 265.3 | 1,406 | 39.439 | 44.423 |
| Highest pixel | -13.65 | 1,005.1 | 4,962 | 39.705 | 44.299 |
| Lowest pixel | 14.95 | 823.2 | -7 | 41.315 | 28.767 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Ankara | 39.929 | 32.862 | 868 | 12.96 | 416.7 | 21 (Moderate & Dry) |
| Istanbul | 41.018 | 28.974 | 2 | 14.93 | 774.0 | 32 (Hot & Moderate) |
| İzmir | 38.438 | 27.150 | 6 | 17.95 | 669.9 | 32 (Hot & Moderate) |
| Bursa | 40.202 | 29.068 | 142 | 15.16 | 1,030.2 | 33 (Hot & Wet) |
| Adana | 36.997 | 35.318 | 25 | 18.82 | 678.5 | 32 (Hot & Moderate) |
| Gaziantep | 37.077 | 37.383 | 838 | 15.18 | 695.3 | 32 (Hot & Moderate) |
| Konya | 37.877 | 32.473 | 1,024 | 12.97 | 397.2 | 21 (Moderate & Dry) |
| Tarsus | 36.920 | 34.880 | 24 | 18.65 | 612.3 | 32 (Hot & Moderate) |
| Antalya | 36.892 | 30.698 | 52 | 19.46 | 1,027.8 | 33 (Hot & Wet) |
| Trabzon | 40.980 | 39.720 | 235 | 13.99 | 936.1 | 33 (Hot & Wet) |
| Diyarbakır | 37.920 | 40.230 | 670 | 16.21 | 556.5 | 31 (Hot & Dry) |
| Icel | 36.800 | 34.620 | 9 | 19.14 | 597.3 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
