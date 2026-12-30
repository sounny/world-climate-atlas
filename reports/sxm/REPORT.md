# Sint Maarten (SXM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 38 km² (1,047,092 grid pixels; `79` overlapping CHELSA ~1 km source cells, tier: `small`)  
**Projection:** Lambert Azimuthal Equal-Area (18.0°N, 63.1°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Sint Maarten Thermo-Pluviometric Map](../../outputs_web/sxm/map_4x5.jpg)

![Sint Maarten Climate-Topography Summary](../../outputs_web/sxm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.65°C` to `26.05°C` (median `25.87°C`, mean `25.81°C`, tertiles `T1 = 25.75°C`, `T2 = 25.97°C`).
- **Annual Precipitation (BIO12):** `1132.7` to `1,330.8 mm/yr` (median `1,204.0 mm/yr`, mean `1,214.4 mm/yr`, tertiles `P1 = 1174.1 mm/yr`, `P2 = 1240.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `371 m` (median `29 m`, mean `55 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `21.79%` (8.3 km²).
- **Empirical Lapse Rate:** `-1.70°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.799` for BIO1 vs elevation, `r = 0.325` for BIO12 vs elevation).
- **Scale Note:** This unit overlaps fewer than 100 native ~1 km CHELSA cells (`tier = small`), so within-country gradients reflect a coarse climatological sample.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1.35 | 3.55% | 25.65 | 1,166.7 | 71.1 |
| 21 | Moderate & Dry | `#F2B980` | 3.03 | 7.99% | 25.88 | 1,154.0 | 37.5 |
| 31 | Hot & Dry | `#D95F02` | 8.28 | 21.79% | 26.04 | 1,156.8 | 10.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 4.03 | 10.62% | 25.53 | 1,204.2 | 117.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 4.56 | 12.01% | 25.87 | 1,211.7 | 45.7 |
| 32 | Hot & Moderate | `#994D32` | 4.06 | 10.71% | 26.03 | 1,196.9 | 10.9 |
| 13 | Cool & Wet | `#1C6BA0` | 7.28 | 19.16% | 25.51 | 1,281.0 | 118.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 5.06 | 13.34% | 25.85 | 1,282.1 | 36.9 |
| 33 | Hot & Wet | `#2E1E36` | 0.32 | 0.83% | 26.00 | 1,278.9 | 5.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.05 | 1,183.5 | 9 | 18.054 | -63.134 |
| Coldest pixel | 24.65 | 1,287.9 | 344 | 18.062 | -63.054 |
| Wettest pixel | 25.77 | 1,330.8 | 20 | 18.056 | -63.022 |
| Driest pixel | 26.05 | 1,132.7 | 0 | 18.017 | -63.079 |
| Highest pixel | 24.71 | 1,286.3 | 371 | 18.063 | -63.055 |
| Lowest pixel | 26.05 | 1,182.9 | -2 | 18.054 | -63.133 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
