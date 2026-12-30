# France (FRA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 549,701 km² (2,514,636 grid pixels; `936,076` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.6°N, 2.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![France Thermo-Pluviometric Map](../../outputs_web/fra/map_4x5.jpg)

![France Climate-Topography Summary](../../outputs_web/fra/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-15.00°C` to `17.15°C` (median `11.15°C`, mean `11.02°C`, tertiles `T1 = 10.61°C`, `T2 = 11.75°C`).
- **Annual Precipitation (BIO12):** `528.7` to `3,105.8 mm/yr` (median `898.0 mm/yr`, mean `980.0 mm/yr`, tertiles `P1 = 830.9 mm/yr`, `P2 = 992.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-14 m` to `4,665 m` (median `196 m`, mean `347 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.01%` (104,495.7 km²).
- **Empirical Lapse Rate:** `-6.15°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.844` for BIO1 vs elevation, `r = 0.671` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 26,995.21 | 4.91% | 10.36 | 772.3 | 187.4 |
| 21 | Moderate & Dry | `#F2B980` | 83,193.07 | 15.13% | 11.15 | 750.2 | 127.7 |
| 31 | Hot & Dry | `#D95F02` | 73,045.41 | 13.29% | 13.23 | 740.5 | 122.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 51,742.78 | 9.41% | 9.92 | 914.8 | 382.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 55,759.78 | 10.14% | 11.17 | 896.6 | 214.9 |
| 32 | Hot & Moderate | `#994D32` | 75,731.14 | 13.78% | 12.91 | 898.1 | 147.6 |
| 13 | Cool & Wet | `#1C6BA0` | 104,495.71 | 19.01% | 7.87 | 1,361.1 | 946.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 38,859.55 | 7.07% | 11.15 | 1,203.3 | 376.1 |
| 33 | Hot & Wet | `#2E1E36` | 39,878.44 | 7.25% | 12.93 | 1,179.9 | 248.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 17.15 | 550.9 | 3 | 41.336 | 9.261 |
| Coldest pixel | -15.00 | 3,076.1 | 4,665 | 45.833 | 6.866 |
| Wettest pixel | -14.62 | 3,105.8 | 4,405 | 45.837 | 6.861 |
| Driest pixel | 15.55 | 528.7 | 15 | 43.263 | 5.290 |
| Highest pixel | -15.00 | 3,076.1 | 4,665 | 45.833 | 6.866 |
| Lowest pixel | 12.23 | 858.0 | -14 | 47.505 | -2.289 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Paris | 48.858 | 2.353 | 45 | 11.28 | 659.4 | 21 (Moderate & Dry) |
| Monaco | 43.740 | 7.407 | 256 | 14.56 | 851.3 | 32 (Hot & Moderate) |
| Lyon | 45.772 | 4.828 | 201 | 12.27 | 831.7 | 32 (Hot & Moderate) |
| Marseille | 43.292 | 5.373 | 35 | 15.34 | 574.0 | 31 (Hot & Dry) |
| Lille | 50.652 | 3.078 | 38 | 10.55 | 790.8 | 11 (Cool & Dry) |
| Nice | 43.717 | 7.263 | 53 | 15.67 | 838.4 | 32 (Hot & Moderate) |
| Toulouse | 43.622 | 1.448 | 142 | 13.75 | 653.9 | 31 (Hot & Dry) |
| Bordeaux | 44.852 | -0.597 | 16 | 13.65 | 858.7 | 32 (Hot & Moderate) |
| Rouen | 49.430 | 1.080 | 13 | 11.05 | 802.4 | 21 (Moderate & Dry) |
| Strasbourg | 48.580 | 7.750 | 148 | 10.85 | 852.0 | 22 (Moderate & Moderate) |
| Nantes | 47.210 | -1.590 | 43 | 12.05 | 875.9 | 32 (Hot & Moderate) |
| Metz | 49.120 | 6.180 | 181 | 10.36 | 768.0 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
