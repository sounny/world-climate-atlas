# Mayotte (MYT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 392 km² (1,406,905 grid pixels; `639` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.8°S, 45.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mayotte Thermo-Pluviometric Map](../../outputs_web/myt/map_4x5.jpg)

![Mayotte Climate-Topography Summary](../../outputs_web/myt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.66°C` to `26.15°C` (median `25.59°C`, mean `25.50°C`, tertiles `T1 = 25.39°C`, `T2 = 25.77°C`).
- **Annual Precipitation (BIO12):** `1261.6` to `1,705.7 mm/yr` (median `1,516.4 mm/yr`, mean `1,505.1 mm/yr`, tertiles `P1 = 1443.9 mm/yr`, `P2 = 1580.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `642 m` (median `103 m`, mean `124 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.22%` (71.4 km²).
- **Empirical Lapse Rate:** `-2.93°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.953` for BIO1 vs elevation, `r = 0.351` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 17.45 | 4.45% | 25.03 | 1,394.2 | 238.7 |
| 21 | Moderate & Dry | `#F2B980` | 44.96 | 11.47% | 25.62 | 1,374.7 | 106.4 |
| 31 | Hot & Dry | `#D95F02` | 68.20 | 17.41% | 25.94 | 1,353.9 | 32.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 41.78 | 10.66% | 24.96 | 1,527.3 | 239.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 46.91 | 11.97% | 25.58 | 1,504.3 | 104.0 |
| 32 | Hot & Moderate | `#994D32` | 41.92 | 10.70% | 25.92 | 1,512.1 | 30.7 |
| 13 | Cool & Wet | `#1C6BA0` | 71.38 | 18.22% | 24.97 | 1,638.2 | 233.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 38.74 | 9.89% | 25.57 | 1,632.9 | 99.7 |
| 33 | Hot & Wet | `#2E1E36` | 20.49 | 5.23% | 25.88 | 1,625.3 | 33.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,306.5 | 0 | -12.827 | 45.252 |
| Coldest pixel | 23.66 | 1,525.8 | 582 | -12.879 | 45.162 |
| Wettest pixel | 24.06 | 1,705.7 | 476 | -12.771 | 45.187 |
| Driest pixel | 26.15 | 1,261.6 | 0 | -12.963 | 45.078 |
| Highest pixel | 23.73 | 1,523.3 | 642 | -12.880 | 45.163 |
| Lowest pixel | 25.97 | 1,312.5 | -0 | -12.769 | 45.287 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dzaoudzi | -12.787 | 45.275 | 13 | 26.00 | 1,316.1 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
