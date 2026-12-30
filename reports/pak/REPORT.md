# Pakistan (PAK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 862,414 km² (2,400,286 grid pixels; `1,185,078` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (29.3°N, 68.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Pakistan Thermo-Pluviometric Map](../../outputs_web/pak/map_4x5.jpg)

![Pakistan Climate-Topography Summary](../../outputs_web/pak/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-30.89°C` to `29.44°C` (median `24.42°C`, mean `20.57°C`, tertiles `T1 = 21.95°C`, `T2 = 25.85°C`).
- **Annual Precipitation (BIO12):** `36.9` to `3,303.4 mm/yr` (median `263.1 mm/yr`, mean `402.4 mm/yr`, tertiles `P1 = 188.9 mm/yr`, `P2 = 373.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `7,848 m` (median `487 m`, mean `956 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.42%` (176,122.7 km²).
- **Empirical Lapse Rate:** `-8.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.976` for BIO1 vs elevation, `r = 0.402` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 16,928.61 | 1.96% | 20.13 | 120.2 | 1,383.0 |
| 21 | Moderate & Dry | `#F2B980` | 94,420.20 | 10.95% | 24.19 | 106.2 | 782.4 |
| 31 | Hot & Dry | `#D95F02` | 176,122.74 | 20.42% | 27.15 | 142.6 | 121.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 95,040.34 | 11.02% | 14.48 | 282.7 | 1,934.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 84,548.17 | 9.80% | 24.78 | 288.5 | 461.2 |
| 32 | Hot & Moderate | `#994D32` | 107,882.31 | 12.51% | 26.85 | 244.5 | 119.7 |
| 13 | Cool & Wet | `#1C6BA0` | 175,502.24 | 20.35% | 7.26 | 925.8 | 2,496.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 104,113.29 | 12.07% | 23.80 | 640.3 | 302.2 |
| 33 | Hot & Wet | `#2E1E36` | 7,856.01 | 0.91% | 27.67 | 391.0 | 61.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.44 | 229.7 | 76 | 27.075 | 67.369 |
| Coldest pixel | -30.89 | 665.3 | 7,529 | 36.204 | 75.207 |
| Wettest pixel | -6.21 | 3,303.4 | 4,434 | 35.230 | 72.755 |
| Driest pixel | 25.05 | 36.9 | 648 | 28.671 | 62.265 |
| Highest pixel | -26.97 | 1,511.5 | 7,848 | 35.241 | 74.586 |
| Lowest pixel | 26.43 | 143.6 | -1 | 25.386 | 65.520 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Islamabad | 33.689 | 73.081 | 552 | 21.34 | 1,383.2 | 13 (Cool & Wet) |
| Karachi | 24.872 | 66.988 | 12 | 26.07 | 179.8 | 31 (Hot & Dry) |
| Lahore | 31.562 | 74.348 | 220 | 23.85 | 684.3 | 23 (Moderate & Wet) |
| Faisalabad | 31.412 | 73.108 | 188 | 24.85 | 426.6 | 23 (Moderate & Wet) |
| Saidu | 34.750 | 72.350 | 952 | 17.94 | 1,372.4 | 13 (Cool & Wet) |
| Rawalpindi | 33.591 | 73.067 | 503 | 21.35 | 1,337.7 | 13 (Cool & Wet) |
| Multan | 30.202 | 71.453 | 128 | 25.95 | 228.7 | 32 (Hot & Moderate) |
| Gujranwala | 32.162 | 74.183 | 234 | 23.45 | 943.1 | 23 (Moderate & Wet) |
| Hyderabad | 25.382 | 68.373 | 29 | 26.85 | 169.8 | 31 (Hot & Dry) |
| Peshawar | 34.007 | 71.533 | 351 | 23.03 | 594.3 | 23 (Moderate & Wet) |
| Abbottabad | 34.150 | 73.200 | 1,316 | 15.86 | 2,468.0 | 13 (Cool & Wet) |
| Quetta | 30.222 | 67.023 | 1,699 | 17.31 | 338.4 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
