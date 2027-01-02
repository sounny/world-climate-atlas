# Peru (PER) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 1,292,666 km² (1,894,631 grid pixels; `1,542,160` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (9.2°S, 74.4°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Peru Thermo-Pluviometric Map](../../outputs_web/per/map_4x5.jpg)

![Peru Climate-Topography Summary](../../outputs_web/per/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-5.04°C` to `27.37°C` (median `22.72°C`, mean `18.53°C`, tertiles `T1 = 17.00°C`, `T2 = 24.78°C`).
- **Annual Precipitation (BIO12):** `5.4` to `6,552.8 mm/yr` (median `1,838.8 mm/yr`, mean `1,888.3 mm/yr`, tertiles `P1 = 1391.9 mm/yr`, `P2 = 2409.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-23 m` to `6,354 m` (median `468 m`, mean `1,477 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `22.46%` (290,276.2 km²).
- **Empirical Lapse Rate:** `-4.81°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.988` for BIO1 vs elevation, `r = -0.348` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 566 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 269,856.25 | 20.88% | 8.19 | 914.3 | 3,621.2 |
| 21 | Moderate & Dry | `#F2B980` | 155,055.35 | 12.00% | 20.61 | 349.2 | 668.3 |
| 31 | Hot & Dry | `#D95F02` | 5,977.44 | 0.46% | 25.37 | 987.0 | 279.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 115,365.15 | 8.92% | 7.30 | 1,759.9 | 3,777.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 180,887.78 | 13.99% | 23.24 | 1,866.3 | 586.7 |
| 32 | Hot & Moderate | `#994D32` | 134,635.43 | 10.42% | 25.58 | 1,969.1 | 206.9 |
| 13 | Cool & Wet | `#1C6BA0` | 45,667.64 | 3.53% | 10.46 | 3,292.4 | 2,991.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 94,945.23 | 7.34% | 21.95 | 3,206.8 | 788.4 |
| 33 | Hot & Wet | `#2E1E36` | 290,276.17 | 22.46% | 25.28 | 3,009.8 | 155.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.37 | 62.7 | 403 | -15.989 | -73.171 |
| Coldest pixel | -5.04 | 2,190.3 | 6,354 | -9.118 | -77.604 |
| Wettest pixel | 17.07 | 6,552.8 | 1,714 | -8.300 | -75.909 |
| Driest pixel | 19.05 | 5.4 | 200 | -14.155 | -76.146 |
| Highest pixel | -5.04 | 2,190.3 | 6,354 | -9.118 | -77.604 |
| Lowest pixel | 21.27 | 62.0 | -23 | -6.053 | -80.850 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Lima | -12.046 | -77.052 | 130 | 18.93 | 34.4 | 21 (Moderate & Dry) |
| Arequipa | -16.418 | -71.532 | 2,326 | 15.38 | 148.5 | 11 (Cool & Dry) |
| Trujillo | -8.120 | -79.020 | 32 | 19.76 | 79.5 | 21 (Moderate & Dry) |
| Chiclayo | -6.763 | -79.837 | 32 | 22.05 | 73.9 | 21 (Moderate & Dry) |
| Iquitos | -3.750 | -73.250 | 98 | 25.75 | 3,275.2 | 33 (Hot & Wet) |
| Huancayo | -12.080 | -75.200 | 3,253 | 10.28 | 1,018.0 | 11 (Cool & Dry) |
| Piura | -5.210 | -80.630 | 28 | 24.04 | 182.2 | 21 (Moderate & Dry) |
| Cusco | -13.525 | -71.972 | 3,367 | 10.38 | 879.6 | 11 (Cool & Dry) |
| Chimbote | -9.070 | -78.570 | 14 | 19.55 | 31.6 | 21 (Moderate & Dry) |
| Pucallpa | -8.369 | -74.535 | 152 | 26.17 | 1,623.2 | 32 (Hot & Moderate) |
| Tacna | -18.000 | -70.250 | 590 | 18.75 | 57.5 | 21 (Moderate & Dry) |
| Ica | -14.068 | -75.725 | 406 | 22.40 | 38.6 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
