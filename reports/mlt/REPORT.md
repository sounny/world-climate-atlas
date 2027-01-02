# Malta (MLT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 323 km² (1,555,128 grid pixels; `581` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (35.9°N, 14.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Malta Thermo-Pluviometric Map](../../outputs_web/mlt/map_4x5.jpg)

![Malta Climate-Topography Summary](../../outputs_web/mlt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `17.95°C` to `19.21°C` (median `18.74°C`, mean `18.72°C`, tertiles `T1 = 18.63°C`, `T2 = 18.86°C`).
- **Annual Precipitation (BIO12):** `494.7` to `616.8 mm/yr` (median `567.7 mm/yr`, mean `567.4 mm/yr`, tertiles `P1 = 556.1 mm/yr`, `P2 = 579.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `250 m` (median `75 m`, mean `79 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `18.95%` (61.3 km²).
- **Empirical Lapse Rate:** `-2.33°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.935` for BIO1 vs elevation, `r = 0.348` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 21.95 | 6.79% | 18.44 | 543.4 | 138.7 |
| 21 | Moderate & Dry | `#F2B980` | 24.56 | 7.60% | 18.75 | 540.4 | 71.8 |
| 31 | Hot & Dry | `#D95F02` | 61.27 | 18.95% | 18.99 | 539.2 | 27.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 35.13 | 10.86% | 18.44 | 569.3 | 132.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 34.61 | 10.70% | 18.75 | 568.5 | 71.2 |
| 32 | Hot & Moderate | `#994D32` | 38.04 | 11.77% | 18.97 | 565.4 | 29.5 |
| 13 | Cool & Wet | `#1C6BA0` | 50.70 | 15.68% | 18.42 | 597.0 | 134.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 48.61 | 15.03% | 18.73 | 592.8 | 75.1 |
| 33 | Hot & Wet | `#2E1E36` | 8.47 | 2.62% | 18.93 | 584.4 | 38.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.21 | 494.7 | 0 | 35.786 | 14.408 |
| Coldest pixel | 17.95 | 565.3 | 215 | 35.862 | 14.379 |
| Wettest pixel | 18.45 | 616.8 | 126 | 35.879 | 14.412 |
| Driest pixel | 19.21 | 494.7 | 0 | 35.786 | 14.408 |
| Highest pixel | 18.22 | 562.0 | 250 | 35.846 | 14.397 |
| Lowest pixel | 19.06 | 538.4 | -2 | 35.892 | 14.518 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Valletta | 35.900 | 14.515 | 46 | 19.04 | 534.6 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
