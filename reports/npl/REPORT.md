# Nepal (NPL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 147,661 km² (1,385,314 grid pixels; `197,826` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (28.3°N, 83.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Nepal Thermo-Pluviometric Map](../../outputs_web/npl/map_4x5.jpg)

![Nepal Climate-Topography Summary](../../outputs_web/npl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-25.45°C` to `25.35°C` (median `16.06°C`, mean `12.56°C`, tertiles `T1 = 9.18°C`, `T2 = 20.12°C`).
- **Annual Precipitation (BIO12):** `194.3` to `6,492.5 mm/yr` (median `2,065.4 mm/yr`, mean `2,173.1 mm/yr`, tertiles `P1 = 1835.9 mm/yr`, `P2 = 2347.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `59 m` to `8,582 m` (median `1,579 m`, mean `2,105 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `15.48%` (22,853.3 km²).
- **Empirical Lapse Rate:** `-5.74°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.995` for BIO1 vs elevation, `r = 0.045` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 22,421.75 | 15.18% | -2.72 | 1,181.1 | 4,451.9 |
| 21 | Moderate & Dry | `#F2B980` | 8,779.61 | 5.95% | 15.94 | 1,588.7 | 1,587.4 |
| 31 | Hot & Dry | `#D95F02` | 18,018.83 | 12.20% | 23.80 | 1,657.6 | 294.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 7,196.96 | 4.87% | -0.06 | 2,074.3 | 4,116.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 19,169.90 | 12.98% | 16.00 | 2,090.0 | 1,599.3 |
| 32 | Hot & Moderate | `#994D32` | 22,853.33 | 15.48% | 23.16 | 2,064.7 | 382.4 |
| 13 | Cool & Wet | `#1C6BA0` | 19,601.59 | 13.27% | 0.22 | 3,369.4 | 4,178.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 21,270.57 | 14.41% | 15.07 | 2,860.2 | 1,725.8 |
| 33 | Hot & Wet | `#2E1E36` | 8,348.13 | 5.65% | 22.38 | 2,576.9 | 487.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.35 | 1,514.9 | 67 | 26.702 | 85.730 |
| Coldest pixel | -25.45 | 2,509.3 | 8,322 | 27.983 | 86.929 |
| Wettest pixel | -0.66 | 6,492.5 | 4,155 | 27.706 | 87.236 |
| Driest pixel | 1.67 | 194.3 | 4,057 | 29.247 | 83.962 |
| Highest pixel | -25.18 | 2,442.3 | 8,582 | 27.986 | 86.926 |
| Lowest pixel | 24.95 | 1,900.5 | 58 | 26.362 | 87.357 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kathmandu | 27.719 | 85.315 | 1,309 | 18.45 | 1,695.4 | 21 (Moderate & Dry) |
| Lalitpur | 27.667 | 85.333 | 1,295 | 18.36 | 1,572.4 | 21 (Moderate & Dry) |
| Hetauda | 27.417 | 85.033 | 451 | 23.18 | 2,331.7 | 32 (Hot & Moderate) |
| Pokhara | 28.204 | 84.006 | 838 | 20.05 | 3,040.4 | 23 (Moderate & Wet) |
| Biratnagar | 26.484 | 87.283 | 78 | 24.95 | 1,897.5 | 32 (Hot & Moderate) |
| Birganj | 27.000 | 84.867 | 82 | 24.95 | 1,713.3 | 31 (Hot & Dry) |
| Dhangarhi | 28.695 | 80.593 | 179 | 23.75 | 1,948.1 | 32 (Hot & Moderate) |
| Nepalganj | 28.050 | 81.617 | 152 | 24.25 | 1,600.2 | 31 (Hot & Dry) |
| Bhairawa | 27.533 | 83.383 | 106 | 24.65 | 1,919.3 | 32 (Hot & Moderate) |
| Rajbiraj | 26.533 | 86.733 | 83 | 24.95 | 1,697.6 | 31 (Hot & Dry) |
| Baglung | 28.267 | 83.583 | 1,023 | 19.38 | 2,190.3 | 22 (Moderate & Moderate) |
| Dandeldhura | 29.300 | 80.600 | 1,647 | 15.38 | 1,635.7 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
