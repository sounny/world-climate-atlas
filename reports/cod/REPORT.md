# Democratic Republic of the Congo (COD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 2,328,905 km² (3,123,932 grid pixels; `2,742,449` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (2.9°S, 23.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Democratic Republic of the Congo Thermo-Pluviometric Map](../../outputs_web/cod/map_4x5.jpg)

![Democratic Republic of the Congo Climate-Topography Summary](../../outputs_web/cod/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `0.43°C` to `26.95°C` (median `24.25°C`, mean `23.79°C`, tertiles `T1 = 23.67°C`, `T2 = 24.60°C`).
- **Annual Precipitation (BIO12):** `285.0` to `6,551.7 mm/yr` (median `1,671.4 mm/yr`, mean `1,670.9 mm/yr`, tertiles `P1 = 1539.0 mm/yr`, `P2 = 1797.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `4,723 m` (median `589 m`, mean `686 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `15.22%` (354,371.0 km²).
- **Empirical Lapse Rate:** `-5.42°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.929` for BIO1 vs elevation, `r = -0.012` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 628 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 354,371.00 | 15.22% | 22.08 | 1,276.3 | 1,116.3 |
| 21 | Moderate & Dry | `#F2B980` | 164,076.55 | 7.05% | 24.21 | 1,331.8 | 661.9 |
| 31 | Hot & Dry | `#D95F02` | 257,854.28 | 11.07% | 25.16 | 1,320.1 | 538.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 142,525.51 | 6.12% | 22.44 | 1,651.2 | 975.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 322,245.73 | 13.84% | 24.26 | 1,678.9 | 574.1 |
| 32 | Hot & Moderate | `#994D32` | 311,529.85 | 13.38% | 25.13 | 1,668.9 | 412.0 |
| 13 | Cool & Wet | `#1C6BA0` | 279,403.83 | 12.00% | 21.85 | 2,261.6 | 991.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 289,979.55 | 12.45% | 24.17 | 1,935.2 | 509.9 |
| 33 | Hot & Wet | `#2E1E36` | 206,918.45 | 8.88% | 24.98 | 1,888.7 | 370.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.95 | 631.9 | 620 | 1.363 | 30.489 |
| Coldest pixel | 0.43 | 6,549.3 | 4,497 | 0.378 | 29.868 |
| Wettest pixel | 23.18 | 6,551.7 | 790 | 0.479 | 29.682 |
| Driest pixel | 24.80 | 285.0 | 772 | -4.187 | 29.108 |
| Highest pixel | 2.44 | 6,549.3 | 4,723 | 0.386 | 29.876 |
| Lowest pixel | 24.65 | 800.5 | 0 | -6.037 | 12.415 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kinshasa | -4.328 | 15.313 | 285 | 25.55 | 1,458.1 | 31 (Hot & Dry) |
| Lubumbashi | -11.678 | 27.478 | 1,215 | 21.32 | 1,092.3 | 11 (Cool & Dry) |
| Mbuji-Mayi | -6.148 | 23.598 | 595 | 24.55 | 1,450.8 | 21 (Moderate & Dry) |
| Kananga | -5.888 | 22.398 | 616 | 24.19 | 1,508.8 | 21 (Moderate & Dry) |
| Kikwit | -5.030 | 18.850 | 413 | 25.20 | 1,377.1 | 31 (Hot & Dry) |
| Kisangani | 0.520 | 25.220 | 417 | 24.55 | 1,687.2 | 22 (Moderate & Moderate) |
| Bukavu | -2.510 | 28.840 | 1,766 | 19.28 | 1,504.3 | 11 (Cool & Dry) |
| Likasi | -10.970 | 26.780 | 1,210 | 21.34 | 1,186.9 | 11 (Cool & Dry) |
| Kolwezi | -10.717 | 25.472 | 1,492 | 20.35 | 1,237.0 | 11 (Cool & Dry) |
| Beni | 0.490 | 29.450 | 1,123 | 20.79 | 2,537.0 | 13 (Cool & Wet) |
| Butembo | 0.130 | 29.280 | 1,718 | 17.60 | 2,231.8 | 13 (Cool & Wet) |
| Mbandaka | 0.040 | 18.260 | 314 | 25.55 | 1,760.5 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
