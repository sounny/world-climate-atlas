# Hungary (HUN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 93,040 km² (2,134,091 grid pixels; `160,583` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (47.2°N, 19.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Hungary Thermo-Pluviometric Map](../../outputs_web/hun/map_4x5.jpg)

![Hungary Climate-Topography Summary](../../outputs_web/hun/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `5.96°C` to `11.65°C` (median `11.05°C`, mean `10.86°C`, tertiles `T1 = 10.85°C`, `T2 = 11.16°C`).
- **Annual Precipitation (BIO12):** `515.0` to `898.7 mm/yr` (median `597.8 mm/yr`, mean `621.7 mm/yr`, tertiles `P1 = 578.0 mm/yr`, `P2 = 636.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `35 m` to `1,016 m` (median `122 m`, mean `150 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.01%` (16,755.2 km²).
- **Empirical Lapse Rate:** `-5.78°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.905` for BIO1 vs elevation, `r = 0.558` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,508.72 | 3.77% | 10.52 | 561.3 | 157.9 |
| 21 | Moderate & Dry | `#F2B980` | 11,152.95 | 11.99% | 11.04 | 563.1 | 109.0 |
| 31 | Hot & Dry | `#D95F02` | 16,351.48 | 17.57% | 11.35 | 556.5 | 87.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 10,412.59 | 11.19% | 10.29 | 607.8 | 191.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 12,010.46 | 12.91% | 11.02 | 598.7 | 120.8 |
| 32 | Hot & Moderate | `#994D32` | 8,590.24 | 9.23% | 11.32 | 597.8 | 98.2 |
| 13 | Cool & Wet | `#1C6BA0` | 16,755.19 | 18.01% | 10.07 | 699.8 | 262.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 8,186.53 | 8.80% | 11.00 | 699.6 | 162.4 |
| 33 | Hot & Wet | `#2E1E36` | 6,071.52 | 6.53% | 11.37 | 722.5 | 126.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.65 | 547.6 | 76 | 46.262 | 20.230 |
| Coldest pixel | 5.96 | 780.3 | 1,006 | 47.871 | 20.012 |
| Wettest pixel | 10.57 | 898.7 | 252 | 46.572 | 16.530 |
| Driest pixel | 10.66 | 515.0 | 101 | 47.771 | 19.128 |
| Highest pixel | 6.13 | 780.0 | 1,016 | 47.873 | 20.010 |
| Lowest pixel | 10.67 | 570.7 | 35 | 47.747 | 20.064 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Budapest | 47.502 | 19.081 | 119 | 10.85 | 551.1 | 21 (Moderate & Dry) |
| Miskolc | 48.100 | 20.780 | 142 | 10.39 | 613.4 | 12 (Cool & Moderate) |
| Debrecen | 47.531 | 21.630 | 126 | 11.05 | 577.8 | 21 (Moderate & Dry) |
| Szeged | 46.250 | 20.150 | 88 | 11.55 | 550.3 | 31 (Hot & Dry) |
| Pécs | 46.080 | 18.220 | 182 | 10.95 | 750.4 | 23 (Moderate & Wet) |
| Nyíregyháza | 47.965 | 21.719 | 112 | 11.05 | 566.1 | 21 (Moderate & Dry) |
| Székesfehérvár | 47.195 | 18.408 | 116 | 10.85 | 542.2 | 21 (Moderate & Dry) |
| Győr | 47.700 | 17.630 | 112 | 11.15 | 575.6 | 21 (Moderate & Dry) |
| Kecskemét | 46.900 | 19.700 | 115 | 11.05 | 556.8 | 21 (Moderate & Dry) |
| Szombathely | 47.225 | 16.629 | 210 | 10.51 | 667.8 | 13 (Cool & Wet) |
| Szolnok | 47.186 | 20.179 | 88 | 11.25 | 544.9 | 31 (Hot & Dry) |
| Kaposvár | 46.367 | 17.800 | 146 | 11.15 | 691.8 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
