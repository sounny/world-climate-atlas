# Zimbabwe (ZWE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 390,038 km² (3,423,092 grid pixels; `484,241` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (19.0°S, 29.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Zimbabwe Thermo-Pluviometric Map](../../outputs_web/zwe/map_4x5.jpg)

![Zimbabwe Climate-Topography Summary](../../outputs_web/zwe/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `9.87°C` to `26.45°C` (median `21.43°C`, mean `21.34°C`, tertiles `T1 = 20.52°C`, `T2 = 22.25°C`).
- **Annual Precipitation (BIO12):** `278.3` to `1,823.6 mm/yr` (median `669.9 mm/yr`, mean `682.0 mm/yr`, tertiles `P1 = 601.5 mm/yr`, `P2 = 738.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `152 m` to `2,532 m` (median `1,019 m`, mean `974 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `15.92%` (62,106.3 km²).
- **Empirical Lapse Rate:** `-6.32°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.880` for BIO1 vs elevation, `r = 0.343` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 19,766.77 | 5.07% | 19.89 | 561.4 | 1,197.6 |
| 21 | Moderate & Dry | `#F2B980` | 50,129.01 | 12.85% | 21.50 | 522.4 | 974.8 |
| 31 | Hot & Dry | `#D95F02` | 60,116.94 | 15.41% | 23.16 | 498.0 | 618.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 48,139.67 | 12.34% | 19.34 | 670.5 | 1,244.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 44,300.47 | 11.36% | 21.41 | 665.7 | 1,022.0 |
| 32 | Hot & Moderate | `#994D32` | 37,572.57 | 9.63% | 23.62 | 674.4 | 687.0 |
| 13 | Cool & Wet | `#1C6BA0` | 62,106.27 | 15.92% | 18.76 | 894.2 | 1,308.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 35,444.23 | 9.09% | 21.27 | 821.9 | 1,013.5 |
| 33 | Hot & Wet | `#2E1E36` | 32,462.44 | 8.32% | 23.82 | 831.6 | 673.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.45 | 771.5 | 329 | -15.986 | 31.143 |
| Coldest pixel | 9.87 | 1,723.0 | 2,468 | -18.297 | 32.845 |
| Wettest pixel | 13.14 | 1,823.6 | 1,909 | -18.290 | 32.887 |
| Driest pixel | 23.52 | 278.3 | 482 | -22.174 | 29.954 |
| Highest pixel | 10.24 | 1,711.7 | 2,532 | -18.300 | 32.842 |
| Lowest pixel | 24.75 | 512.8 | 152 | -21.314 | 32.465 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Harare | -17.816 | 31.043 | 1,491 | 18.37 | 797.2 | 13 (Cool & Wet) |
| Bulawayo | -20.170 | 28.580 | 1,356 | 19.15 | 610.9 | 12 (Cool & Moderate) |
| Chitungwiza | -18.000 | 31.100 | 1,453 | 18.64 | 779.7 | 13 (Cool & Wet) |
| Mutare | -18.970 | 32.650 | 1,089 | 18.86 | 952.9 | 13 (Cool & Wet) |
| Gweru | -19.450 | 29.820 | 1,409 | 18.49 | 745.4 | 13 (Cool & Wet) |
| Kwekwe | -18.930 | 29.800 | 1,224 | 20.65 | 647.9 | 22 (Moderate & Moderate) |
| Kadoma | -18.330 | 29.910 | 1,183 | 21.15 | 737.1 | 22 (Moderate & Moderate) |
| Masvingo | -20.060 | 30.820 | 1,096 | 19.65 | 666.8 | 12 (Cool & Moderate) |
| Chinhoyi | -17.360 | 30.180 | 1,148 | 21.05 | 800.6 | 23 (Moderate & Wet) |
| Zvishavane | -20.330 | 30.050 | 924 | 20.45 | 615.7 | 12 (Cool & Moderate) |
| Victoria Falls | -17.930 | 25.840 | 918 | 22.82 | 636.5 | 32 (Hot & Moderate) |
| Hwange | -18.370 | 26.500 | 765 | 24.01 | 542.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
