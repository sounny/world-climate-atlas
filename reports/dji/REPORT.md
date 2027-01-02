# Djibouti (DJI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 22,371 km² (3,403,620 grid pixels; `27,350` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (11.7°N, 42.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Djibouti Thermo-Pluviometric Map](../../outputs_web/dji/map_4x5.jpg)

![Djibouti Climate-Topography Summary](../../outputs_web/dji/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.78°C` to `32.35°C` (median `28.35°C`, mean `28.15°C`, tertiles `T1 = 27.52°C`, `T2 = 28.95°C`).
- **Annual Precipitation (BIO12):** `71.2` to `357.4 mm/yr` (median `195.1 mm/yr`, mean `199.1 mm/yr`, tertiles `P1 = 166.4 mm/yr`, `P2 = 229.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-154 m` to `1,917 m` (median `430 m`, mean `448 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.34%` (4,997.6 km²).
- **Empirical Lapse Rate:** `-5.27°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.838` for BIO1 vs elevation, `r = 0.543` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 967.94 | 4.33% | 26.89 | 144.1 | 609.4 |
| 21 | Moderate & Dry | `#F2B980` | 2,560.38 | 11.45% | 28.30 | 122.9 | 310.5 |
| 31 | Hot & Dry | `#D95F02` | 3,928.65 | 17.56% | 30.19 | 135.2 | 185.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,491.42 | 6.67% | 26.37 | 204.3 | 749.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 2,857.55 | 12.77% | 28.29 | 197.6 | 406.7 |
| 32 | Hot & Moderate | `#994D32` | 3,108.00 | 13.89% | 29.93 | 189.8 | 309.7 |
| 13 | Cool & Wet | `#1C6BA0` | 4,997.61 | 22.34% | 25.91 | 275.2 | 761.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,988.34 | 8.89% | 28.24 | 260.1 | 359.5 |
| 33 | Hot & Wet | `#2E1E36` | 471.02 | 2.11% | 29.39 | 246.9 | 289.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 32.35 | 126.0 | -154 | 11.729 | 42.354 |
| Coldest pixel | 20.78 | 186.3 | 1,824 | 12.464 | 42.404 |
| Wettest pixel | 24.36 | 357.4 | 1,062 | 11.070 | 42.762 |
| Driest pixel | 29.55 | 71.2 | 62 | 12.651 | 42.989 |
| Highest pixel | 21.06 | 187.1 | 1,917 | 12.467 | 42.406 |
| Lowest pixel | 32.24 | 131.4 | -154 | 11.645 | 42.370 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Djibouti | 11.595 | 43.148 | 7 | 28.85 | 227.8 | 22 (Moderate & Moderate) |
| Ali Sabih | 11.156 | 42.712 | 700 | 25.98 | 303.4 | 13 (Cool & Wet) |
| Tadjoura | 11.783 | 42.900 | 14 | 28.86 | 202.2 | 22 (Moderate & Moderate) |
| Obock | 11.973 | 43.286 | 8 | 28.53 | 194.4 | 22 (Moderate & Moderate) |
| Dikhil | 11.104 | 42.372 | 481 | 28.44 | 185.7 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
