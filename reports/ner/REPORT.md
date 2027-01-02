# Niger (NER) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,183,681 km² (2,516,165 grid pixels; `1,455,157` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (17.4°N, 9.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Niger Thermo-Pluviometric Map](../../outputs_web/ner/map_4x5.jpg)

![Niger Climate-Topography Summary](../../outputs_web/ner/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.79°C` to `30.45°C` (median `26.95°C`, mean `27.08°C`, tertiles `T1 = 26.25°C`, `T2 = 28.05°C`).
- **Annual Precipitation (BIO12):** `2.5` to `876.9 mm/yr` (median `44.3 mm/yr`, mean `128.9 mm/yr`, tertiles `P1 = 15.1 mm/yr`, `P2 = 137.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `154 m` to `1,883 m` (median `434 m`, mean `458 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `24.02%` (284,282.6 km²).
- **Empirical Lapse Rate:** `-4.83°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.722` for BIO1 vs elevation, `r = -0.482` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 284,282.64 | 24.02% | 25.12 | 7.7 | 572.0 |
| 21 | Moderate & Dry | `#F2B980` | 108,025.46 | 9.13% | 26.61 | 5.9 | 470.1 |
| 31 | Hot & Dry | `#D95F02` | 2,252.42 | 0.19% | 28.23 | 14.3 | 414.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 106,624.04 | 9.01% | 25.55 | 30.4 | 568.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 156,506.62 | 13.22% | 26.91 | 64.6 | 437.6 |
| 32 | Hot & Moderate | `#994D32` | 131,429.38 | 11.10% | 29.00 | 67.1 | 403.7 |
| 13 | Cool & Wet | `#1C6BA0` | 2,517.74 | 0.21% | 23.87 | 195.3 | 1,292.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 128,940.80 | 10.89% | 27.56 | 283.7 | 459.3 |
| 33 | Hot & Wet | `#2E1E36` | 263,101.97 | 22.23% | 28.94 | 344.1 | 315.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.45 | 255.6 | 258 | 15.262 | 1.351 |
| Coldest pixel | 18.79 | 30.5 | 1,874 | 19.998 | 8.592 |
| Wettest pixel | 29.14 | 876.9 | 256 | 12.004 | 2.370 |
| Driest pixel | 26.15 | 2.5 | 473 | 21.505 | 14.097 |
| Highest pixel | 20.11 | 215.6 | 1,883 | 17.842 | 8.725 |
| Lowest pixel | 29.25 | 803.5 | 154 | 11.700 | 3.607 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Niamey | 13.519 | 2.115 | 209 | 29.37 | 449.6 | 33 (Hot & Wet) |
| Zinder | 13.800 | 8.983 | 469 | 27.45 | 345.6 | 23 (Moderate & Wet) |
| Agadez | 16.996 | 7.983 | 499 | 29.05 | 131.1 | 32 (Hot & Moderate) |
| Tahoua | 14.900 | 5.260 | 371 | 28.89 | 346.2 | 33 (Hot & Wet) |
| Arlit | 18.736 | 7.389 | 420 | 29.15 | 53.6 | 32 (Hot & Moderate) |
| Birni Nkonni | 13.790 | 5.260 | 268 | 29.15 | 431.3 | 33 (Hot & Wet) |
| Dosso | 13.050 | 3.200 | 228 | 29.05 | 536.8 | 33 (Hot & Wet) |
| Gaya | 11.888 | 3.447 | 175 | 29.14 | 829.3 | 33 (Hot & Wet) |
| Diffa | 13.317 | 12.609 | 306 | 28.38 | 281.8 | 33 (Hot & Wet) |
| Ayorou | 14.732 | 0.919 | 224 | 30.05 | 305.5 | 33 (Hot & Wet) |
| Madaoua | 14.076 | 5.959 | 330 | 28.65 | 389.6 | 33 (Hot & Wet) |
| Tillabéri | 14.212 | 1.453 | 213 | 29.95 | 323.2 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
