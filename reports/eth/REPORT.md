# Ethiopia (ETH) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,129,018 km² (2,502,207 grid pixels; `1,340,670` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.6°N, 39.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Ethiopia Thermo-Pluviometric Map](../../outputs_web/eth/map_4x5.jpg)

![Ethiopia Climate-Topography Summary](../../outputs_web/eth/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.96°C` to `34.75°C` (median `23.64°C`, mean `23.12°C`, tertiles `T1 = 21.18°C`, `T2 = 25.95°C`).
- **Annual Precipitation (BIO12):** `66.3` to `6,543.1 mm/yr` (median `711.5 mm/yr`, mean `916.0 mm/yr`, tertiles `P1 = 446.4 mm/yr`, `P2 = 1066.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-125 m` to `4,405 m` (median `1,146 m`, mean `1,254 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `23.81%` (268,763.5 km²).
- **Empirical Lapse Rate:** `-5.99°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.975` for BIO1 vs elevation, `r = 0.680` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 537 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 4,648.81 | 0.41% | 20.61 | 391.3 | 1,551.7 |
| 21 | Moderate & Dry | `#F2B980` | 102,927.07 | 9.12% | 24.27 | 337.6 | 988.7 |
| 31 | Hot & Dry | `#D95F02` | 268,763.48 | 23.81% | 28.35 | 272.4 | 481.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 104,421.92 | 9.25% | 19.24 | 811.2 | 1,828.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 183,746.70 | 16.27% | 23.39 | 669.0 | 1,217.9 |
| 32 | Hot & Moderate | `#994D32` | 88,170.73 | 7.81% | 27.67 | 752.2 | 663.2 |
| 13 | Cool & Wet | `#1C6BA0` | 267,268.63 | 23.67% | 16.95 | 1,809.0 | 2,176.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 89,001.86 | 7.88% | 23.29 | 1,578.4 | 1,222.3 |
| 33 | Hot & Wet | `#2E1E36` | 20,068.87 | 1.78% | 26.78 | 1,322.3 | 699.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 34.75 | 108.3 | -115 | 13.261 | 40.872 |
| Coldest pixel | 3.96 | 4,432.0 | 4,228 | 6.820 | 39.821 |
| Wettest pixel | 11.56 | 6,543.1 | 3,305 | 13.133 | 38.215 |
| Driest pixel | 33.60 | 66.3 | -108 | 13.913 | 40.391 |
| Highest pixel | 7.87 | 4,801.3 | 4,405 | 13.237 | 38.370 |
| Lowest pixel | 33.35 | 67.9 | -125 | 14.083 | 40.366 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Addis Ababa | 9.035 | 38.698 | 2,421 | 15.18 | 1,179.1 | 13 (Cool & Wet) |
| Nazret | 8.550 | 39.270 | 1,627 | 21.10 | 846.5 | 12 (Cool & Moderate) |
| Dire Dawa | 9.590 | 41.860 | 1,222 | 22.99 | 871.7 | 22 (Moderate & Moderate) |
| Bahir Dar | 11.600 | 37.383 | 1,792 | 20.47 | 1,280.6 | 13 (Cool & Wet) |
| Dese | 11.130 | 39.630 | 2,508 | 14.99 | 1,135.8 | 13 (Cool & Wet) |
| Harar | 9.320 | 42.150 | 1,775 | 19.05 | 915.7 | 12 (Cool & Moderate) |
| Gondar | 12.610 | 37.460 | 2,128 | 17.79 | 1,452.9 | 13 (Cool & Wet) |
| Awasa | 7.060 | 38.477 | 1,696 | 19.65 | 1,077.7 | 13 (Cool & Wet) |
| Jima | 7.680 | 36.830 | 1,727 | 19.05 | 1,570.4 | 13 (Cool & Wet) |
| Giyon | 8.530 | 37.970 | 2,018 | 17.86 | 1,417.7 | 13 (Cool & Wet) |
| Shashemene | 7.200 | 38.590 | 1,922 | 18.15 | 1,681.4 | 13 (Cool & Wet) |
| Adigrat | 14.280 | 39.470 | 2,430 | 15.94 | 873.5 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
