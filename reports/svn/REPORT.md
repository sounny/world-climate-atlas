# Slovenia (SVN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 19,956 km² (1,980,729 grid pixels; `34,331` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.1°N, 14.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Slovenia Thermo-Pluviometric Map](../../outputs_web/svn/map_4x5.jpg)

![Slovenia Climate-Topography Summary](../../outputs_web/svn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-2.38°C` to `14.98°C` (median `9.95°C`, mean `9.43°C`, tertiles `T1 = 9.16°C`, `T2 = 10.53°C`).
- **Annual Precipitation (BIO12):** `762.8` to `3,339.6 mm/yr` (median `1,429.5 mm/yr`, mean `1,536.4 mm/yr`, tertiles `P1 = 1243.5 mm/yr`, `P2 = 1664.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `2,767 m` (median `485 m`, mean `570 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.38%` (4,067.0 km²).
- **Empirical Lapse Rate:** `-5.62°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.969` for BIO1 vs elevation, `r = 0.613` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 344.19 | 1.72% | 8.52 | 1,178.1 | 682.2 |
| 21 | Moderate & Dry | `#F2B980` | 2,240.92 | 11.23% | 10.09 | 1,076.4 | 389.6 |
| 31 | Hot & Dry | `#D95F02` | 4,066.99 | 20.38% | 10.96 | 1,008.1 | 244.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,290.56 | 11.48% | 7.66 | 1,458.1 | 857.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 2,896.82 | 14.52% | 9.87 | 1,445.1 | 492.7 |
| 32 | Hot & Moderate | `#994D32` | 1,464.72 | 7.34% | 11.39 | 1,407.6 | 288.6 |
| 13 | Cool & Wet | `#1C6BA0` | 4,017.35 | 20.13% | 6.81 | 2,173.8 | 1,058.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,514.36 | 7.59% | 9.78 | 1,984.6 | 575.7 |
| 33 | Hot & Wet | `#2E1E36` | 1,120.40 | 5.61% | 11.70 | 2,157.5 | 309.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 14.98 | 1,204.4 | 0 | 45.514 | 13.573 |
| Coldest pixel | -2.38 | 3,031.5 | 2,642 | 46.380 | 13.838 |
| Wettest pixel | 0.44 | 3,339.6 | 2,180 | 46.371 | 13.488 |
| Driest pixel | 11.25 | 762.8 | 149 | 46.480 | 16.582 |
| Highest pixel | -2.25 | 3,032.1 | 2,767 | 46.379 | 13.837 |
| Lowest pixel | 14.94 | 1,237.5 | -2 | 45.497 | 13.596 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Ljubljana | 46.055 | 14.515 | 300 | 10.95 | 1,376.1 | 32 (Hot & Moderate) |
| Maribor | 46.541 | 15.650 | 274 | 10.65 | 998.9 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
