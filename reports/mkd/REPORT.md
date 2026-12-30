# North Macedonia (MKD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 24,910 km² (3,318,682 grid pixels; `39,333` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (41.6°N, 21.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![North Macedonia Thermo-Pluviometric Map](../../outputs_web/mkd/map_4x5.jpg)

![North Macedonia Climate-Topography Summary](../../outputs_web/mkd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-1.08°C` to `15.65°C` (median `11.34°C`, mean `10.78°C`, tertiles `T1 = 9.94°C`, `T2 = 12.40°C`).
- **Annual Precipitation (BIO12):** `416.0` to `1,897.1 mm/yr` (median `691.8 mm/yr`, mean `743.6 mm/yr`, tertiles `P1 = 621.4 mm/yr`, `P2 = 772.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `42 m` to `2,721 m` (median `744 m`, mean `824 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.06%` (6,242.3 km²).
- **Empirical Lapse Rate:** `-6.27°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.988` for BIO1 vs elevation, `r = 0.811` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 90.58 | 0.36% | 9.51 | 598.9 | 1,005.5 |
| 21 | Moderate & Dry | `#F2B980` | 1,970.46 | 7.91% | 11.66 | 574.0 | 692.9 |
| 31 | Hot & Dry | `#D95F02` | 6,242.34 | 25.06% | 13.72 | 535.8 | 369.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,981.70 | 7.96% | 8.88 | 711.8 | 1,118.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,399.32 | 17.66% | 11.27 | 690.9 | 754.8 |
| 32 | Hot & Moderate | `#994D32` | 1,922.36 | 7.72% | 13.23 | 679.7 | 450.9 |
| 13 | Cool & Wet | `#1C6BA0` | 6,231.10 | 25.01% | 6.97 | 1,036.1 | 1,401.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,933.59 | 7.76% | 10.93 | 861.2 | 808.4 |
| 33 | Hot & Wet | `#2E1E36` | 138.69 | 0.56% | 12.84 | 828.9 | 480.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.65 | 606.9 | 46 | 41.146 | 22.554 |
| Coldest pixel | -1.08 | 1,568.4 | 2,584 | 41.988 | 20.796 |
| Wettest pixel | -0.01 | 1,897.1 | 2,542 | 41.788 | 20.572 |
| Driest pixel | 14.05 | 416.0 | 323 | 41.921 | 21.937 |
| Highest pixel | -0.64 | 1,549.9 | 2,721 | 41.992 | 20.798 |
| Lowest pixel | 15.56 | 619.8 | 42 | 41.133 | 22.535 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Skopje | 42.000 | 21.433 | 271 | 14.20 | 518.9 | 31 (Hot & Dry) |
| Tetovo | 42.009 | 20.970 | 472 | 12.49 | 807.2 | 33 (Hot & Wet) |
| Bitola | 41.039 | 21.340 | 627 | 12.41 | 689.0 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
