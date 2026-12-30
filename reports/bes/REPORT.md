# Bonaire, Sint Eustatius and Saba (BES) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 324 km² (4,957 grid pixels; `500` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.8°N, 67.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bonaire, Sint Eustatius and Saba Thermo-Pluviometric Map](../../outputs_web/bes/map_4x5.jpg)

![Bonaire, Sint Eustatius and Saba Climate-Topography Summary](../../outputs_web/bes/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.04°C` to `26.55°C` (median `26.47°C`, mean `26.35°C`, tertiles `T1 = 26.41°C`, `T2 = 26.55°C`).
- **Annual Precipitation (BIO12):** `520.4` to `1,220.3 mm/yr` (median `559.3 mm/yr`, mean `626.1 mm/yr`, tertiles `P1 = 543.9 mm/yr`, `P2 = 575.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `814 m` (median `16 m`, mean `38 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `26.25%` (84.9 km²).
- **Empirical Lapse Rate:** `-5.34°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.922` for BIO1 vs elevation, `r = 0.598` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1.24 | 0.38% | 26.38 | 538.7 | 63.1 |
| 21 | Moderate & Dry | `#F2B980` | 21.67 | 6.70% | 26.49 | 538.4 | 16.8 |
| 31 | Hot & Dry | `#D95F02` | 84.91 | 26.25% | 26.55 | 535.0 | 2.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 40.33 | 12.47% | 26.28 | 563.6 | 64.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 49.99 | 15.45% | 26.47 | 555.6 | 16.6 |
| 32 | Hot & Moderate | `#994D32` | 17.49 | 5.41% | 26.55 | 561.4 | 5.4 |
| 13 | Cool & Wet | `#1C6BA0` | 66.24 | 20.48% | 25.88 | 908.1 | 113.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 35.83 | 11.08% | 26.47 | 583.8 | 19.3 |
| 33 | Hot & Wet | `#2E1E36` | 5.81 | 1.80% | 26.55 | 584.8 | 8.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.55 | 556.5 | 9 | 12.310 | -68.391 |
| Coldest pixel | 23.04 | 1,169.8 | 745 | 17.637 | -63.239 |
| Wettest pixel | 26.15 | 1,220.3 | 21 | 17.637 | -63.217 |
| Driest pixel | 26.55 | 520.4 | 2 | 12.162 | -68.313 |
| Highest pixel | 23.21 | 1,166.2 | 814 | 17.635 | -63.239 |
| Lowest pixel | 26.15 | 1,206.6 | 0 | 17.627 | -63.217 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
