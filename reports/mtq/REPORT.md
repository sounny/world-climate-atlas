# Martinique (MTQ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 1,118 km² (2,280,700 grid pixels; `1,576` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (14.7°N, 61.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Martinique Thermo-Pluviometric Map](../../outputs_web/mtq/map_4x5.jpg)

![Martinique Climate-Topography Summary](../../outputs_web/mtq/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.26°C` to `26.35°C` (median `25.56°C`, mean `25.27°C`, tertiles `T1 = 25.18°C`, `T2 = 25.81°C`).
- **Annual Precipitation (BIO12):** `1554.4` to `2,673.7 mm/yr` (median `2,345.2 mm/yr`, mean `2,292.8 mm/yr`, tertiles `P1 = 2198.7 mm/yr`, `P2 = 2467.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-9 m` to `1,380 m` (median `118 m`, mean `182 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `15.17%` (169.6 km²).
- **Empirical Lapse Rate:** `-4.10°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.980` for BIO1 vs elevation, `r = 0.050` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 113.80 | 10.18% | 24.23 | 1,967.8 | 413.8 |
| 21 | Moderate & Dry | `#F2B980` | 89.18 | 7.98% | 25.53 | 1,932.0 | 141.4 |
| 31 | Hot & Dry | `#D95F02` | 169.61 | 15.17% | 26.02 | 1,990.6 | 30.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 112.91 | 10.10% | 24.09 | 2,351.0 | 432.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 138.06 | 12.35% | 25.57 | 2,351.7 | 110.5 |
| 32 | Hot & Moderate | `#994D32` | 121.62 | 10.88% | 25.95 | 2,324.2 | 34.5 |
| 13 | Cool & Wet | `#1C6BA0` | 145.88 | 13.05% | 24.46 | 2,588.0 | 349.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 145.35 | 13.00% | 25.51 | 2,564.3 | 119.9 |
| 33 | Hot & Wet | `#2E1E36` | 81.36 | 7.28% | 25.96 | 2,531.4 | 25.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.35 | 1,627.6 | 19 | 14.840 | -61.221 |
| Coldest pixel | 20.26 | 2,241.9 | 1,238 | 14.812 | -61.163 |
| Wettest pixel | 23.95 | 2,673.7 | 467 | 14.729 | -61.046 |
| Driest pixel | 26.29 | 1,554.4 | 1 | 14.803 | -61.227 |
| Highest pixel | 20.84 | 2,187.1 | 1,380 | 14.809 | -61.166 |
| Lowest pixel | 25.83 | 2,526.3 | -9 | 14.706 | -60.937 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Fort-de-France | 14.610 | -61.080 | 70 | 25.86 | 1,812.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
