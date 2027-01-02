# Pakistan (PAK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 874,457 km² (2,433,229 grid pixels; `1,185,078` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (29.3°N, 68.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Pakistan Thermo-Pluviometric Map](../../outputs_web/pak/map_4x5.jpg)

![Pakistan Climate-Topography Summary](../../outputs_web/pak/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-34.46°C` to `29.45°C` (median `24.35°C`, mean `20.11°C`, tertiles `T1 = 21.76°C`, `T2 = 25.85°C`).
- **Annual Precipitation (BIO12):** `36.9` to `3,293.1 mm/yr` (median `266.6 mm/yr`, mean `405.5 mm/yr`, tertiles `P1 = 190.5 mm/yr`, `P2 = 379.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `7,743 m` (median `503 m`, mean `1,009 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `20.60%` (180,128.0 km²).
- **Empirical Lapse Rate:** `-8.30°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.979` for BIO1 vs elevation, `r = 0.399` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 15,437.22 | 1.77% | 19.87 | 122.1 | 1,411.7 |
| 21 | Moderate & Dry | `#F2B980` | 96,712.74 | 11.06% | 24.14 | 106.8 | 789.2 |
| 31 | Hot & Dry | `#D95F02` | 179,335.57 | 20.51% | 27.15 | 143.5 | 120.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 95,920.30 | 10.97% | 14.17 | 285.7 | 1,966.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 88,961.60 | 10.17% | 24.72 | 292.1 | 471.2 |
| 32 | Hot & Moderate | `#994D32` | 106,603.99 | 12.19% | 26.86 | 248.6 | 119.7 |
| 13 | Cool & Wet | `#1C6BA0` | 180,128.00 | 20.60% | 5.51 | 916.7 | 2,698.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 105,474.81 | 12.06% | 23.69 | 657.3 | 310.9 |
| 33 | Hot & Wet | `#2E1E36` | 5,882.71 | 0.67% | 27.70 | 396.0 | 60.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.44 | 229.5 | 76 | 27.076 | 67.370 |
| Coldest pixel | -34.46 | 748.8 | 7,114 | 35.879 | 76.513 |
| Wettest pixel | -5.75 | 3,293.1 | 4,334 | 35.346 | 72.372 |
| Driest pixel | 25.04 | 36.9 | 648 | 28.672 | 62.265 |
| Highest pixel | -32.43 | 730.7 | 7,743 | 35.885 | 76.507 |
| Lowest pixel | 26.43 | 143.6 | -1 | 25.387 | 65.521 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Islamabad | 33.689 | 73.081 | 552 | 21.32 | 1,384.2 | 13 (Cool & Wet) |
| Karachi | 24.872 | 66.988 | 12 | 26.08 | 179.9 | 31 (Hot & Dry) |
| Lahore | 31.562 | 74.348 | 220 | 23.85 | 685.6 | 23 (Moderate & Wet) |
| Faisalabad | 31.412 | 73.108 | 188 | 24.85 | 427.1 | 23 (Moderate & Wet) |
| Saidu | 34.750 | 72.350 | 998 | 17.56 | 1,358.2 | 13 (Cool & Wet) |
| Rawalpindi | 33.591 | 73.067 | 509 | 21.35 | 1,340.9 | 13 (Cool & Wet) |
| Multan | 30.202 | 71.453 | 128 | 25.95 | 228.7 | 32 (Hot & Moderate) |
| Gujranwala | 32.162 | 74.183 | 233 | 23.45 | 944.3 | 23 (Moderate & Wet) |
| Hyderabad | 25.382 | 68.373 | 29 | 26.85 | 169.8 | 31 (Hot & Dry) |
| Peshawar | 34.007 | 71.533 | 348 | 23.05 | 594.4 | 23 (Moderate & Wet) |
| Abbottabad | 34.150 | 73.200 | 1,279 | 16.08 | 2,467.8 | 13 (Cool & Wet) |
| Quetta | 30.222 | 67.023 | 1,699 | 17.34 | 337.9 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
