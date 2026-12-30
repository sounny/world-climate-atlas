# Virgin Islands, U.S. (VIR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 362 km² (322,396 grid pixels; `681` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.0°N, 64.8°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Virgin Islands, U.S. Thermo-Pluviometric Map](../../outputs_web/vir/map_4x5.jpg)

![Virgin Islands, U.S. Climate-Topography Summary](../../outputs_web/vir/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.16°C` to `26.25°C` (median `25.96°C`, mean `25.85°C`, tertiles `T1 = 25.78°C`, `T2 = 26.05°C`).
- **Annual Precipitation (BIO12):** `984.3` to `1,396.4 mm/yr` (median `1,200.3 mm/yr`, mean `1,199.3 mm/yr`, tertiles `P1 = 1139.3 mm/yr`, `P2 = 1257.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `468 m` (median `50 m`, mean `76 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.99%` (72.4 km²).
- **Empirical Lapse Rate:** `-3.85°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.898` for BIO1 vs elevation, `r = 0.411` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 12.65 | 3.49% | 25.65 | 1,083.2 | 126.1 |
| 21 | Moderate & Dry | `#F2B980` | 35.65 | 9.85% | 25.95 | 1,089.7 | 52.4 |
| 31 | Hot & Dry | `#D95F02` | 72.38 | 19.99% | 26.17 | 1,070.4 | 16.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 42.61 | 11.77% | 25.53 | 1,206.4 | 147.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 50.07 | 13.83% | 25.95 | 1,193.9 | 53.2 |
| 32 | Hot & Moderate | `#994D32` | 28.00 | 7.73% | 26.15 | 1,203.1 | 26.7 |
| 13 | Cool & Wet | `#1C6BA0` | 65.42 | 18.07% | 25.37 | 1,328.6 | 164.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 34.96 | 9.66% | 25.95 | 1,310.3 | 50.4 |
| 33 | Hot & Wet | `#2E1E36` | 20.30 | 5.61% | 26.12 | 1,308.6 | 30.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.25 | 990.6 | 15 | 17.788 | -64.613 |
| Coldest pixel | 24.16 | 1,372.0 | 432 | 18.354 | -64.946 |
| Wettest pixel | 26.15 | 1,396.4 | 0 | 18.363 | -64.937 |
| Driest pixel | 26.25 | 984.3 | 0 | 17.756 | -64.565 |
| Highest pixel | 24.42 | 1,341.6 | 468 | 18.357 | -64.972 |
| Lowest pixel | 26.05 | 1,253.8 | 0 | 18.415 | -64.907 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Christiansted | 17.750 | -64.750 | 129 | 25.70 | 1,174.8 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
