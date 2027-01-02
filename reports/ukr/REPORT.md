# Ukraine (UKR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 601,460 km² (2,069,506 grid pixels; `1,071,925` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (49.0°N, 31.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Ukraine Thermo-Pluviometric Map](../../outputs_web/ukr/map_4x5.jpg)

![Ukraine Climate-Topography Summary](../../outputs_web/ukr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-1.04°C` to `13.05°C` (median `8.35°C`, mean `8.61°C`, tertiles `T1 = 7.95°C`, `T2 = 8.80°C`).
- **Annual Precipitation (BIO12):** `298.4` to `1,775.4 mm/yr` (median `600.5 mm/yr`, mean `606.9 mm/yr`, tertiles `P1 = 562.8 mm/yr`, `P2 = 631.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-272 m` to `1,936 m` (median `156 m`, mean `180 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `26.63%` (160,177.9 km²).
- **Empirical Lapse Rate:** `-5.54°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.687` for BIO1 vs elevation, `r = 0.892` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,572.60 | 0.26% | 7.80 | 553.3 | 149.8 |
| 21 | Moderate & Dry | `#F2B980` | 38,735.69 | 6.44% | 8.53 | 543.8 | 136.8 |
| 31 | Hot & Dry | `#D95F02` | 160,177.89 | 26.63% | 10.18 | 490.4 | 70.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 54,632.26 | 9.08% | 7.67 | 612.0 | 163.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 115,481.67 | 19.20% | 8.32 | 596.4 | 166.7 |
| 32 | Hot & Moderate | `#994D32` | 30,372.54 | 5.05% | 9.20 | 587.1 | 157.8 |
| 13 | Cool & Wet | `#1C6BA0` | 128,842.79 | 21.42% | 7.27 | 735.4 | 311.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 61,708.22 | 10.26% | 8.23 | 680.0 | 258.9 |
| 33 | Hot & Wet | `#2E1E36` | 9,936.04 | 1.65% | 10.02 | 772.2 | 239.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 13.05 | 576.4 | 0 | 44.584 | 33.379 |
| Coldest pixel | -1.04 | 1,722.7 | 1,936 | 48.098 | 24.581 |
| Wettest pixel | 0.84 | 1,775.4 | 1,637 | 47.956 | 24.491 |
| Driest pixel | 12.15 | 298.4 | 0 | 45.205 | 29.689 |
| Highest pixel | -1.04 | 1,722.7 | 1,936 | 48.098 | 24.581 |
| Lowest pixel | 10.72 | 478.9 | -272 | 47.672 | 33.221 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kyiv | 50.435 | 30.515 | 136 | 8.06 | 641.2 | 23 (Moderate & Wet) |
| Kharkiv | 50.002 | 36.248 | 133 | 7.88 | 537.4 | 11 (Cool & Dry) |
| Dnipro | 48.482 | 34.998 | 61 | 9.15 | 544.1 | 31 (Hot & Dry) |
| Odessa | 46.492 | 30.708 | 23 | 10.91 | 469.7 | 31 (Hot & Dry) |
| Donetsk | 48.002 | 37.828 | 161 | 8.64 | 505.5 | 21 (Moderate & Dry) |
| Lviv | 49.835 | 24.030 | 300 | 8.12 | 753.5 | 23 (Moderate & Wet) |
| Zaporizhzhya | 47.859 | 35.175 | 65 | 9.82 | 518.4 | 31 (Hot & Dry) |
| Kryvyy Rih | 47.928 | 33.345 | 44 | 9.65 | 497.4 | 31 (Hot & Dry) |
| Mykolayiv | 46.968 | 31.984 | 38 | 10.33 | 424.5 | 31 (Hot & Dry) |
| Mariupol | 47.096 | 37.556 | 46 | 10.57 | 548.2 | 31 (Hot & Dry) |
| Luhansk | 48.570 | 39.334 | 74 | 8.93 | 522.4 | 31 (Hot & Dry) |
| Khmelnytskyy | 49.425 | 27.002 | 285 | 7.95 | 641.0 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
