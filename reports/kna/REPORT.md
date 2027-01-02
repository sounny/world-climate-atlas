# Saint Kitts and Nevis (KNA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 267 km² (1,247,678 grid pixels; `415` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (17.3°N, 62.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saint Kitts and Nevis Thermo-Pluviometric Map](../../outputs_web/kna/map_4x5.jpg)

![Saint Kitts and Nevis Climate-Topography Summary](../../outputs_web/kna/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `21.66°C` to `26.15°C` (median `25.53°C`, mean `25.21°C`, tertiles `T1 = 25.10°C`, `T2 = 25.84°C`).
- **Annual Precipitation (BIO12):** `1089.7` to `1,534.3 mm/yr` (median `1,323.1 mm/yr`, mean `1,325.2 mm/yr`, tertiles `P1 = 1249.5 mm/yr`, `P2 = 1401.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,137 m` (median `121 m`, mean `191 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `17.87%` (47.8 km²).
- **Empirical Lapse Rate:** `-3.95°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.983` for BIO1 vs elevation, `r = 0.402` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 5.95 | 2.23% | 24.84 | 1,229.6 | 259.7 |
| 21 | Moderate & Dry | `#F2B980` | 35.38 | 13.24% | 25.55 | 1,189.1 | 119.4 |
| 31 | Hot & Dry | `#D95F02` | 47.75 | 17.87% | 26.03 | 1,175.6 | 38.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 37.83 | 14.15% | 24.12 | 1,327.6 | 412.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 24.01 | 8.98% | 25.51 | 1,319.3 | 125.1 |
| 32 | Hot & Moderate | `#994D32` | 27.25 | 10.20% | 26.01 | 1,324.3 | 28.0 |
| 13 | Cool & Wet | `#1C6BA0` | 45.31 | 16.95% | 23.99 | 1,473.2 | 438.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 29.70 | 11.11% | 25.49 | 1,467.1 | 125.4 |
| 33 | Hot & Wet | `#2E1E36` | 14.08 | 5.27% | 26.00 | 1,445.4 | 33.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,198.7 | 0 | 17.413 | -62.837 |
| Coldest pixel | 21.66 | 1,431.9 | 1,009 | 17.371 | -62.804 |
| Wettest pixel | 24.95 | 1,534.3 | 231 | 17.354 | -62.754 |
| Driest pixel | 26.15 | 1,089.7 | 0 | 17.100 | -62.613 |
| Highest pixel | 21.90 | 1,432.9 | 1,137 | 17.369 | -62.803 |
| Lowest pixel | 26.08 | 1,240.1 | 0 | 17.418 | -62.820 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Basseterre | 17.302 | -62.717 | 16 | 26.00 | 1,352.9 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
