# Zambia (ZMB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 751,162 km² (2,778,268 grid pixels; `907,583` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.5°S, 27.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Zambia Thermo-Pluviometric Map](../../outputs_web/zmb/map_4x5.jpg)

![Zambia Climate-Topography Summary](../../outputs_web/zmb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.93°C` to `26.10°C` (median `21.77°C`, mean `21.85°C`, tertiles `T1 = 21.26°C`, `T2 = 22.25°C`).
- **Annual Precipitation (BIO12):** `488.7` to `2,093.1 mm/yr` (median `1,017.4 mm/yr`, mean `1,017.8 mm/yr`, tertiles `P1 = 924.3 mm/yr`, `P2 = 1112.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `325 m` to `2,289 m` (median `1,145 m`, mean `1,119 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.39%` (145,663.7 km²).
- **Empirical Lapse Rate:** `-5.78°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.922` for BIO1 vs elevation, `r = 0.499` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 40,778.35 | 5.43% | 20.65 | 802.0 | 1,191.3 |
| 21 | Moderate & Dry | `#F2B980` | 75,869.46 | 10.10% | 21.79 | 804.5 | 1,101.6 |
| 31 | Hot & Dry | `#D95F02` | 133,739.28 | 17.80% | 23.22 | 773.8 | 916.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 63,945.04 | 8.51% | 20.59 | 1,029.3 | 1,269.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 87,925.01 | 11.71% | 21.74 | 1,027.3 | 1,154.7 |
| 32 | Hot & Moderate | `#994D32` | 98,517.04 | 13.12% | 23.45 | 1,006.2 | 889.8 |
| 13 | Cool & Wet | `#1C6BA0` | 145,663.70 | 19.39% | 20.31 | 1,278.0 | 1,360.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 76,498.88 | 10.18% | 21.74 | 1,201.7 | 1,179.8 |
| 33 | Hot & Wet | `#2E1E36` | 28,224.78 | 3.76% | 23.17 | 1,202.8 | 954.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.10 | 841.0 | 446 | -14.036 | 30.771 |
| Coldest pixel | 13.93 | 1,343.7 | 2,289 | -9.982 | 33.345 |
| Wettest pixel | 14.33 | 2,093.1 | 2,223 | -10.575 | 33.708 |
| Driest pixel | 24.86 | 488.7 | 493 | -17.991 | 26.849 |
| Highest pixel | 14.07 | 1,347.4 | 2,289 | -9.972 | 33.349 |
| Lowest pixel | 25.95 | 724.9 | 325 | -15.610 | 30.409 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Lusaka | -15.415 | 28.281 | 1,280 | 20.15 | 888.0 | 11 (Cool & Dry) |
| Kitwe | -12.810 | 28.220 | 1,215 | 21.31 | 1,340.3 | 23 (Moderate & Wet) |
| Ndola | -13.000 | 28.650 | 1,266 | 21.05 | 1,323.4 | 13 (Cool & Wet) |
| Kasama | -10.200 | 31.180 | 1,398 | 20.15 | 1,422.2 | 13 (Cool & Wet) |
| Kabwe | -14.440 | 28.450 | 1,196 | 20.65 | 973.2 | 12 (Cool & Moderate) |
| Chingola | -12.540 | 27.850 | 1,335 | 20.76 | 1,295.0 | 13 (Cool & Wet) |
| Livingstone | -17.860 | 25.860 | 909 | 22.85 | 615.3 | 31 (Hot & Dry) |
| Mufulira | -12.550 | 28.260 | 1,312 | 21.03 | 1,387.4 | 13 (Cool & Wet) |
| Luanshya | -13.133 | 28.400 | 1,221 | 21.23 | 1,200.2 | 13 (Cool & Wet) |
| Chipata | -13.630 | 32.640 | 1,126 | 21.22 | 1,143.7 | 13 (Cool & Wet) |
| Chililabombwe | -12.370 | 27.820 | 1,316 | 21.06 | 1,251.1 | 13 (Cool & Wet) |
| Solwezi | -12.180 | 26.400 | 1,357 | 20.61 | 1,252.4 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
