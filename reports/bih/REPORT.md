# Bosnia and Herzegovina (BIH) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 51,069 km² (3,219,694 grid pixels; `83,925` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (44.2°N, 17.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bosnia and Herzegovina Thermo-Pluviometric Map](../../outputs_web/bih/map_4x5.jpg)

![Bosnia and Herzegovina Climate-Topography Summary](../../outputs_web/bih/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.10°C` to `15.95°C` (median `10.05°C`, mean `9.71°C`, tertiles `T1 = 8.82°C`, `T2 = 11.00°C`).
- **Annual Precipitation (BIO12):** `727.3` to `3,401.1 mm/yr` (median `1,199.3 mm/yr`, mean `1,279.5 mm/yr`, tertiles `P1 = 1064.5 mm/yr`, `P2 = 1343.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,280 m` (median `662 m`, mean `688 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `21.02%` (10,734.0 km²).
- **Empirical Lapse Rate:** `-5.01°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.939` for BIO1 vs elevation, `r = 0.547` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,007.45 | 1.97% | 8.32 | 1,004.7 | 965.6 |
| 21 | Moderate & Dry | `#F2B980` | 5,281.47 | 10.34% | 10.19 | 974.7 | 586.1 |
| 31 | Hot & Dry | `#D95F02` | 10,733.98 | 21.02% | 11.72 | 898.9 | 207.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 6,408.99 | 12.55% | 7.65 | 1,225.4 | 1,055.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 7,777.49 | 15.23% | 9.98 | 1,188.4 | 595.8 |
| 32 | Hot & Moderate | `#994D32` | 2,836.42 | 5.55% | 11.86 | 1,180.1 | 271.5 |
| 13 | Cool & Wet | `#1C6BA0` | 9,606.46 | 18.81% | 6.70 | 1,653.9 | 1,255.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 3,963.94 | 7.76% | 9.78 | 1,745.0 | 796.9 |
| 33 | Hot & Wet | `#2E1E36` | 3,452.51 | 6.76% | 12.94 | 1,819.7 | 415.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.95 | 1,174.4 | 4 | 42.934 | 17.552 |
| Coldest pixel | 1.10 | 2,072.3 | 2,246 | 43.254 | 18.688 |
| Wettest pixel | 7.02 | 3,401.1 | 1,529 | 42.595 | 18.569 |
| Driest pixel | 11.46 | 727.3 | 429 | 43.620 | 19.378 |
| Highest pixel | 1.16 | 2,069.9 | 2,280 | 43.255 | 18.688 |
| Lowest pixel | 15.48 | 1,463.5 | -1 | 43.056 | 17.819 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Sarajevo | 43.850 | 18.383 | 524 | 10.94 | 973.9 | 21 (Moderate & Dry) |
| Banja Luka | 44.780 | 17.180 | 203 | 11.57 | 1,004.4 | 31 (Hot & Dry) |
| Zenica | 44.220 | 17.920 | 377 | 11.60 | 878.2 | 31 (Hot & Dry) |
| Mostar | 43.350 | 17.820 | 187 | 14.03 | 1,793.0 | 33 (Hot & Wet) |
| Tuzla | 44.550 | 18.680 | 321 | 11.19 | 934.6 | 31 (Hot & Dry) |
| Prijedor | 44.980 | 16.700 | 136 | 11.85 | 953.8 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
