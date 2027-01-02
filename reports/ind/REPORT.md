# India (IND) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 3,153,530 km² (2,265,181 grid pixels; `4,030,946` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (22.3°N, 79.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![India Thermo-Pluviometric Map](../../outputs_web/ind/map_4x5.jpg)

![India Climate-Topography Summary](../../outputs_web/ind/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-25.90°C` to `29.55°C` (median `25.57°C`, mean `23.72°C`, tertiles `T1 = 24.91°C`, `T2 = 26.34°C`).
- **Annual Precipitation (BIO12):** `136.4` to `6,553.2 mm/yr` (median `1,109.4 mm/yr`, mean `1,354.8 mm/yr`, tertiles `P1 = 884.2 mm/yr`, `P2 = 1395.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-64 m` to `7,866 m` (median `295 m`, mean `566 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.54%` (616,320.3 km²).
- **Empirical Lapse Rate:** `-7.21°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.975` for BIO1 vs elevation, `r = 0.154` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 13,919 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 205,518.52 | 6.52% | 14.01 | 649.4 | 1,799.6 |
| 21 | Moderate & Dry | `#F2B980` | 368,567.33 | 11.69% | 25.60 | 636.5 | 348.1 |
| 31 | Hot & Dry | `#D95F02` | 477,090.19 | 15.13% | 27.32 | 583.7 | 230.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 229,337.25 | 7.27% | 20.70 | 1,159.9 | 887.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 437,815.53 | 13.88% | 25.57 | 1,107.6 | 311.7 |
| 32 | Hot & Moderate | `#994D32` | 384,023.26 | 12.18% | 27.38 | 1,108.1 | 204.2 |
| 13 | Cool & Wet | `#1C6BA0` | 616,320.27 | 19.54% | 18.86 | 2,585.9 | 1,111.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 244,791.79 | 7.76% | 25.63 | 1,938.0 | 194.2 |
| 33 | Hot & Wet | `#2E1E36` | 190,065.37 | 6.03% | 26.87 | 2,005.8 | 135.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.55 | 816.4 | 64 | 9.391 | 78.026 |
| Coldest pixel | -25.90 | 907.1 | 6,736 | 34.870 | 77.750 |
| Wettest pixel | 12.70 | 6,553.2 | 1,837 | 27.630 | 93.951 |
| Driest pixel | 27.63 | 136.4 | 98 | 28.032 | 70.486 |
| Highest pixel | -6.83 | 3,994.6 | 7,866 | 27.700 | 88.153 |
| Lowest pixel | 28.45 | 1,216.8 | -64 | 11.530 | 79.500 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| New Delhi | 28.600 | 77.200 | 222 | 24.80 | 649.2 | 11 (Cool & Dry) |
| Mumbai | 19.068 | 72.876 | 7 | 26.56 | 2,714.4 | 33 (Hot & Wet) |
| Kolkata | 22.570 | 88.369 | 10 | 26.05 | 1,826.6 | 23 (Moderate & Wet) |
| Chennai | 13.092 | 80.278 | 9 | 27.95 | 1,373.7 | 32 (Hot & Moderate) |
| Bengaluru | 12.972 | 77.558 | 885 | 23.41 | 903.3 | 12 (Cool & Moderate) |
| Hyderabad | 17.402 | 78.478 | 510 | 26.55 | 858.3 | 31 (Hot & Dry) |
| Amaravati | 16.534 | 80.524 | 22 | 28.55 | 990.0 | 32 (Hot & Moderate) |
| Ahmedabad | 23.032 | 72.578 | 52 | 27.12 | 875.4 | 31 (Hot & Dry) |
| Pune | 18.516 | 73.852 | 562 | 24.59 | 1,011.6 | 12 (Cool & Moderate) |
| Surat | 21.202 | 72.838 | 17 | 27.00 | 1,412.0 | 33 (Hot & Wet) |
| Kanpur | 26.462 | 80.318 | 131 | 25.25 | 884.2 | 21 (Moderate & Dry) |
| Jaipur | 26.923 | 75.808 | 447 | 24.78 | 647.0 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
