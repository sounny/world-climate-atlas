# Togo (TGO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 56,907 km² (1,107,825 grid pixels; `68,461` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.5°N, 1.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Togo Thermo-Pluviometric Map](../../outputs_web/tgo/map_4x5.jpg)

![Togo Climate-Topography Summary](../../outputs_web/tgo/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.15°C` to `29.25°C` (median `26.66°C`, mean `26.72°C`, tertiles `T1 = 26.45°C`, `T2 = 26.88°C`).
- **Annual Precipitation (BIO12):** `838.2` to `2,051.6 mm/yr` (median `1,178.1 mm/yr`, mean `1,219.8 mm/yr`, tertiles `P1 = 1119.0 mm/yr`, `P2 = 1249.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `970 m` (median `224 m`, mean `259 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.08%` (12,563.3 km²).
- **Empirical Lapse Rate:** `-5.35°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.722` for BIO1 vs elevation, `r = 0.788` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 894.17 | 1.57% | 26.31 | 1,098.6 | 211.5 |
| 21 | Moderate & Dry | `#F2B980` | 8,090.31 | 14.22% | 26.68 | 1,040.9 | 107.4 |
| 31 | Hot & Dry | `#D95F02` | 9,984.63 | 17.55% | 28.30 | 1,022.1 | 168.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,786.74 | 8.41% | 26.19 | 1,183.0 | 272.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 8,088.10 | 14.21% | 26.67 | 1,183.2 | 239.3 |
| 32 | Hot & Moderate | `#994D32` | 6,094.38 | 10.71% | 27.56 | 1,171.9 | 190.0 |
| 13 | Cool & Wet | `#1C6BA0` | 12,563.28 | 22.08% | 25.26 | 1,486.4 | 475.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 3,515.72 | 6.18% | 26.63 | 1,354.0 | 292.3 |
| 33 | Hot & Wet | `#2E1E36` | 2,890.15 | 5.08% | 27.15 | 1,382.8 | 201.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.25 | 893.5 | 148 | 10.996 | 0.897 |
| Coldest pixel | 22.15 | 1,825.3 | 850 | 7.321 | 0.711 |
| Wettest pixel | 22.74 | 2,051.6 | 864 | 7.511 | 0.662 |
| Driest pixel | 26.65 | 838.2 | 3 | 6.115 | 1.205 |
| Highest pixel | 22.39 | 1,833.4 | 970 | 7.329 | 0.709 |
| Lowest pixel | 26.85 | 919.4 | 0 | 6.234 | 1.619 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Lomé | 6.134 | 1.221 | 8 | 26.65 | 858.2 | 21 (Moderate & Dry) |
| Sokodé | 8.991 | 1.150 | 374 | 26.18 | 1,296.1 | 13 (Cool & Wet) |
| Kpalimé | 6.900 | 0.630 | 232 | 25.89 | 1,355.5 | 13 (Cool & Wet) |
| Atakpamé | 7.530 | 1.120 | 356 | 25.85 | 1,402.7 | 13 (Cool & Wet) |
| Bassar | 9.261 | 0.789 | 291 | 26.57 | 1,455.3 | 23 (Moderate & Wet) |
| Mango | 10.360 | 0.471 | 145 | 28.75 | 1,058.9 | 31 (Hot & Dry) |
| Sotouboua | 8.557 | 0.985 | 387 | 25.93 | 1,165.1 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
