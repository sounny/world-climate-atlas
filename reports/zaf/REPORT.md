# South Africa (ZAF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,219,787 km² (2,804,219 grid pixels; `1,634,542` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (29.0°S, 25.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![South Africa Thermo-Pluviometric Map](../../outputs_web/zaf/map_4x5.jpg)

![South Africa Climate-Topography Summary](../../outputs_web/zaf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.03°C` to `24.75°C` (median `17.54°C`, mean `17.69°C`, tertiles `T1 = 16.70°C`, `T2 = 18.54°C`).
- **Annual Precipitation (BIO12):** `38.2` to `2,729.5 mm/yr` (median `474.8 mm/yr`, mean `496.8 mm/yr`, tertiles `P1 = 347.6 mm/yr`, `P2 = 595.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `3,385 m` (median `1,069 m`, mean `1,031 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.61%` (227,052.3 km²).
- **Empirical Lapse Rate:** `-4.95°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.582` for BIO1 vs elevation, `r = 0.146` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 76,964.10 | 6.31% | 15.65 | 252.6 | 1,135.8 |
| 21 | Moderate & Dry | `#F2B980` | 151,062.97 | 12.38% | 17.62 | 220.9 | 823.5 |
| 31 | Hot & Dry | `#D95F02` | 178,568.66 | 14.64% | 20.07 | 209.6 | 892.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 102,579.36 | 8.41% | 15.38 | 477.1 | 1,231.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 166,993.77 | 13.69% | 17.55 | 476.2 | 1,072.3 |
| 32 | Hot & Moderate | `#994D32` | 137,022.16 | 11.23% | 20.70 | 468.3 | 887.4 |
| 13 | Cool & Wet | `#1C6BA0` | 227,052.27 | 18.61% | 14.86 | 796.7 | 1,437.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 88,537.68 | 7.26% | 17.45 | 779.1 | 969.2 |
| 33 | Hot & Wet | `#2E1E36` | 91,005.78 | 7.46% | 20.51 | 804.5 | 522.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.75 | 401.5 | 206 | -22.379 | 31.273 |
| Coldest pixel | 4.03 | 1,841.6 | 3,385 | -29.201 | 29.359 |
| Wettest pixel | 13.55 | 2,729.5 | 832 | -34.031 | 18.879 |
| Driest pixel | 18.61 | 38.2 | 67 | -28.287 | 16.775 |
| Highest pixel | 4.03 | 1,841.6 | 3,385 | -29.201 | 29.359 |
| Lowest pixel | 22.64 | 1,008.7 | -2 | -27.906 | 32.483 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Cape Town | -33.918 | 18.433 | 5 | 16.46 | 865.8 | 13 (Cool & Wet) |
| Pretoria | -25.705 | 28.227 | 1,279 | 18.31 | 685.6 | 23 (Moderate & Wet) |
| Bloemfontein | -29.120 | 26.230 | 1,378 | 16.75 | 620.5 | 23 (Moderate & Wet) |
| Johannesburg | -26.168 | 28.028 | 1,661 | 15.45 | 783.9 | 13 (Cool & Wet) |
| Benoni | -26.148 | 28.328 | 1,656 | 15.54 | 753.4 | 13 (Cool & Wet) |
| Durban | -29.861 | 31.011 | 11 | 21.25 | 916.3 | 33 (Hot & Wet) |
| Vereeniging | -26.648 | 27.958 | 1,433 | 16.85 | 643.6 | 23 (Moderate & Wet) |
| Port Elizabeth | -33.968 | 25.598 | 52 | 18.11 | 576.0 | 22 (Moderate & Moderate) |
| Pietermaritzburg | -29.610 | 30.390 | 629 | 18.36 | 699.9 | 23 (Moderate & Wet) |
| Welkom | -27.970 | 26.730 | 1,367 | 16.96 | 579.1 | 22 (Moderate & Moderate) |
| Mbombela | -25.470 | 30.980 | 664 | 19.39 | 863.6 | 33 (Hot & Wet) |
| East London | -32.970 | 27.870 | 142 | 19.06 | 935.5 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
