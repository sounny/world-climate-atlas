# Bangladesh (BGD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 139,491 km² (1,972,489 grid pixels; `183,615` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (23.8°N, 90.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bangladesh Thermo-Pluviometric Map](../../outputs_web/bgd/map_4x5.jpg)

![Bangladesh Climate-Topography Summary](../../outputs_web/bgd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.45°C` to `26.55°C` (median `25.25°C`, mean `25.23°C`, tertiles `T1 = 24.95°C`, `T2 = 25.55°C`).
- **Annual Precipitation (BIO12):** `1451.9` to `6,553.1 mm/yr` (median `2,273.1 mm/yr`, mean `2,514.7 mm/yr`, tertiles `P1 = 2069.0 mm/yr`, `P2 = 2591.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `1,014 m` (median `11 m`, mean `27 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `18.38%` (25,638.9 km²).
- **Empirical Lapse Rate:** `-4.82°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.633` for BIO1 vs elevation, `r = 0.091` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 2,566 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,223.57 | 0.88% | 24.86 | 2,007.8 | 31.8 |
| 21 | Moderate & Dry | `#F2B980` | 19,634.59 | 14.08% | 25.22 | 1,816.1 | 16.9 |
| 31 | Hot & Dry | `#D95F02` | 25,638.93 | 18.38% | 25.76 | 1,795.7 | 8.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 12,935.73 | 9.27% | 24.71 | 2,365.9 | 52.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 17,817.70 | 12.77% | 25.17 | 2,260.2 | 13.2 |
| 32 | Hot & Moderate | `#994D32` | 15,743.60 | 11.29% | 25.85 | 2,272.4 | 4.8 |
| 13 | Cool & Wet | `#1C6BA0` | 25,541.62 | 18.31% | 24.43 | 3,773.2 | 70.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 12,673.72 | 9.09% | 25.20 | 3,051.6 | 23.8 |
| 33 | Hot & Wet | `#2E1E36` | 8,281.68 | 5.94% | 25.91 | 3,010.2 | 4.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.55 | 2,257.4 | 2 | 21.820 | 89.186 |
| Coldest pixel | 20.45 | 3,079.6 | 945 | 21.947 | 92.513 |
| Wettest pixel | 24.15 | 6,553.1 | 7 | 25.104 | 91.516 |
| Driest pixel | 25.74 | 1,451.9 | 10 | 23.604 | 88.596 |
| Highest pixel | 20.74 | 2,789.6 | 1,014 | 21.787 | 92.609 |
| Lowest pixel | 25.48 | 3,380.6 | -2 | 21.648 | 92.000 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dhaka | 23.725 | 90.407 | 12 | 25.51 | 2,147.1 | 22 (Moderate & Moderate) |
| Chattogram | 22.332 | 91.798 | 8 | 25.55 | 3,203.0 | 33 (Hot & Wet) |
| Khulna | 22.842 | 89.558 | 7 | 25.85 | 1,893.2 | 31 (Hot & Dry) |
| Rajshahi | 24.377 | 88.603 | 22 | 25.55 | 1,542.9 | 31 (Hot & Dry) |
| Comilla | 23.470 | 91.170 | 10 | 25.25 | 2,262.6 | 22 (Moderate & Moderate) |
| Mymensingh | 24.750 | 90.380 | 13 | 24.79 | 2,589.6 | 12 (Cool & Moderate) |
| Rangpur | 25.750 | 89.280 | 31 | 24.85 | 2,442.1 | 12 (Cool & Moderate) |
| Jashore | 23.170 | 89.200 | 11 | 25.65 | 1,771.7 | 31 (Hot & Dry) |
| Sylhet | 24.904 | 91.874 | 23 | 24.06 | 5,186.1 | 13 (Cool & Wet) |
| Saidpur | 25.800 | 89.000 | 39 | 24.75 | 2,394.5 | 12 (Cool & Moderate) |
| Narayanganj | 23.620 | 90.500 | 12 | 25.55 | 2,166.6 | 32 (Hot & Moderate) |
| Barishal | 22.700 | 90.375 | 2 | 25.90 | 2,337.3 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
