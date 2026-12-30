# Sudan (SDN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,872,242 km² (3,407,136 grid pixels; `2,285,578` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.0°N, 30.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Sudan Thermo-Pluviometric Map](../../outputs_web/sdn/map_4x5.jpg)

![Sudan Climate-Topography Summary](../../outputs_web/sdn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.74°C` to `30.65°C` (median `27.16°C`, mean `26.82°C`, tertiles `T1 = 26.15°C`, `T2 = 28.14°C`).
- **Annual Precipitation (BIO12):** `0.7` to `2,101.4 mm/yr` (median `89.5 mm/yr`, mean `218.6 mm/yr`, tertiles `P1 = 22.8 mm/yr`, `P2 = 250.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,895 m` (median `491 m`, mean `529 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `17.91%` (335,265.7 km²).
- **Empirical Lapse Rate:** `-5.66°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.554` for BIO1 vs elevation, `r = 0.214` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 335,265.68 | 17.91% | 23.87 | 6.3 | 520.3 |
| 21 | Moderate & Dry | `#F2B980` | 170,485.33 | 9.11% | 27.10 | 8.1 | 383.3 |
| 31 | Hot & Dry | `#D95F02` | 118,329.52 | 6.32% | 28.80 | 10.9 | 359.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 192,881.54 | 10.30% | 24.50 | 102.9 | 802.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 174,752.79 | 9.33% | 27.02 | 111.1 | 518.1 |
| 32 | Hot & Moderate | `#994D32` | 256,446.19 | 13.70% | 29.31 | 100.2 | 412.6 |
| 13 | Cool & Wet | `#1C6BA0` | 89,570.57 | 4.78% | 24.81 | 594.0 | 952.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 285,205.14 | 15.23% | 27.28 | 518.0 | 554.5 |
| 33 | Hot & Wet | `#2E1E36` | 249,304.82 | 13.32% | 28.92 | 555.7 | 454.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.65 | 69.6 | 373 | 17.001 | 34.746 |
| Coldest pixel | 12.74 | 1,872.4 | 2,858 | 12.939 | 24.229 |
| Wettest pixel | 19.36 | 2,101.4 | 1,883 | 13.039 | 24.220 |
| Driest pixel | 26.65 | 0.7 | 171 | 22.067 | 31.344 |
| Highest pixel | 12.79 | 1,212.4 | 2,895 | 13.036 | 24.364 |
| Lowest pixel | 27.35 | 33.2 | -1 | 21.046 | 37.242 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Khartoum | 15.590 | 32.532 | 385 | 29.55 | 104.7 | 32 (Hot & Moderate) |
| Omdurman | 15.617 | 32.480 | 387 | 29.45 | 100.5 | 32 (Hot & Moderate) |
| Port Sudan | 19.616 | 37.216 | 6 | 28.43 | 57.8 | 32 (Hot & Moderate) |
| Kassala | 15.460 | 36.390 | 506 | 29.35 | 250.0 | 32 (Hot & Moderate) |
| Al-Ubayyid | 13.183 | 30.217 | 572 | 27.05 | 349.0 | 23 (Moderate & Wet) |
| Nyala | 12.060 | 24.890 | 658 | 26.85 | 370.8 | 23 (Moderate & Wet) |
| Kosti | 13.170 | 32.660 | 385 | 29.25 | 309.2 | 33 (Hot & Wet) |
| Medani | 14.400 | 33.520 | 410 | 29.95 | 278.2 | 33 (Hot & Wet) |
| El Fasher | 13.630 | 25.350 | 739 | 26.15 | 197.0 | 22 (Moderate & Moderate) |
| Gedaref | 14.040 | 35.380 | 596 | 28.95 | 599.9 | 33 (Hot & Wet) |
| Shendi | 16.680 | 33.420 | 363 | 29.65 | 60.8 | 32 (Hot & Moderate) |
| Ad Damazīn | 11.770 | 34.350 | 483 | 28.75 | 647.0 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
