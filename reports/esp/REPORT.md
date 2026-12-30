# Spain (ESP) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 506,367 km² (682,284 grid pixels; `778,199` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (40.2°N, 3.6°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Spain Thermo-Pluviometric Map](../../outputs_web/esp/map_4x5.jpg)

![Spain Climate-Topography Summary](../../outputs_web/esp/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-3.36°C` to `20.19°C` (median `13.94°C`, mean `13.80°C`, tertiles `T1 = 12.55°C`, `T2 = 15.33°C`).
- **Annual Precipitation (BIO12):** `117.0` to `2,588.4 mm/yr` (median `590.8 mm/yr`, mean `709.8 mm/yr`, tertiles `P1 = 512.8 mm/yr`, `P2 = 697.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `3,493 m` (median `678 m`, mean `684 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.03%` (96,364.1 km²).
- **Empirical Lapse Rate:** `-6.13°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.851` for BIO1 vs elevation, `r = 0.143` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 25,528.98 | 5.04% | 11.81 | 475.5 | 1,013.8 |
| 21 | Moderate & Dry | `#F2B980` | 79,556.35 | 15.71% | 14.11 | 439.2 | 728.2 |
| 31 | Hot & Dry | `#D95F02` | 63,703.71 | 12.58% | 16.71 | 382.9 | 385.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 46,391.23 | 9.16% | 11.31 | 595.6 | 1,066.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 46,511.46 | 9.19% | 13.79 | 589.3 | 734.9 |
| 32 | Hot & Moderate | `#994D32` | 75,886.34 | 14.99% | 16.99 | 597.2 | 310.1 |
| 13 | Cool & Wet | `#1C6BA0` | 96,364.15 | 19.03% | 9.98 | 1,165.4 | 1,054.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 43,225.90 | 8.54% | 13.70 | 1,183.8 | 447.1 |
| 33 | Hot & Wet | `#2E1E36` | 29,198.99 | 5.77% | 16.80 | 825.0 | 339.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 20.19 | 129.9 | 22 | 28.193 | -14.126 |
| Coldest pixel | -3.36 | 1,822.9 | 3,084 | 42.642 | 0.646 |
| Wettest pixel | 11.17 | 2,588.4 | 671 | 43.248 | -1.785 |
| Driest pixel | 20.01 | 117.0 | 36 | 28.206 | -14.233 |
| Highest pixel | 5.56 | 612.5 | 3,493 | 28.275 | -16.642 |
| Lowest pixel | 18.85 | 292.4 | -4 | 38.012 | -0.727 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Madrid | 40.402 | -3.685 | 610 | 15.05 | 393.9 | 21 (Moderate & Dry) |
| Barcelona | 41.385 | 2.181 | 16 | 16.20 | 614.7 | 32 (Hot & Moderate) |
| Seville | 37.405 | -5.980 | 13 | 18.95 | 545.0 | 32 (Hot & Moderate) |
| Bilbao | 43.250 | -2.930 | 55 | 14.23 | 1,096.9 | 23 (Moderate & Wet) |
| Valencia | 39.487 | -0.402 | 26 | 18.15 | 516.6 | 32 (Hot & Moderate) |
| Zaragoza | 41.650 | -0.890 | 223 | 16.25 | 332.3 | 31 (Hot & Dry) |
| Málaga | 36.720 | -4.420 | 13 | 18.17 | 525.9 | 32 (Hot & Moderate) |
| Murcia | 37.980 | -1.130 | 51 | 18.55 | 270.1 | 31 (Hot & Dry) |
| Granada‎ | 37.165 | -3.585 | 706 | 16.18 | 611.5 | 32 (Hot & Moderate) |
| Vigo | 42.220 | -8.730 | 56 | 14.55 | 1,698.9 | 23 (Moderate & Wet) |
| Las Palmas | 28.100 | -15.430 | 85 | 18.56 | 280.4 | 31 (Hot & Dry) |
| Palma | 39.574 | 2.654 | 32 | 18.09 | 516.4 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
