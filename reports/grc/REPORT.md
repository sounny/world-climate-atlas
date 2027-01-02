# Greece (GRC) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 132,724 km² (968,408 grid pixels; `209,874` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (39.0°N, 23.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Greece Thermo-Pluviometric Map](../../outputs_web/grc/map_4x5.jpg)

![Greece Climate-Topography Summary](../../outputs_web/grc/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-0.57°C` to `20.08°C` (median `14.97°C`, mean `14.32°C`, tertiles `T1 = 13.47°C`, `T2 = 16.05°C`).
- **Annual Precipitation (BIO12):** `305.1` to `1,877.4 mm/yr` (median `676.4 mm/yr`, mean `737.9 mm/yr`, tertiles `P1 = 590.3 mm/yr`, `P2 = 797.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `2,788 m` (median `359 m`, mean `478 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `17.41%` (23,111.7 km²).
- **Empirical Lapse Rate:** `-6.26°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.918` for BIO1 vs elevation, `r = 0.479` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 4,725.19 | 3.56% | 12.52 | 546.5 | 674.2 |
| 21 | Moderate & Dry | `#F2B980` | 16,706.40 | 12.59% | 15.19 | 527.1 | 255.1 |
| 31 | Hot & Dry | `#D95F02` | 22,809.67 | 17.19% | 17.15 | 478.3 | 122.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 16,404.34 | 12.36% | 11.34 | 698.0 | 854.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 16,947.62 | 12.77% | 14.72 | 663.3 | 323.4 |
| 32 | Hot & Moderate | `#994D32` | 10,889.17 | 8.20% | 17.40 | 686.1 | 172.0 |
| 13 | Cool & Wet | `#1C6BA0` | 23,111.73 | 17.41% | 10.19 | 1,047.9 | 1,091.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 10,587.10 | 7.98% | 14.72 | 1,065.9 | 471.6 |
| 33 | Hot & Wet | `#2E1E36` | 10,542.42 | 7.94% | 17.10 | 946.1 | 157.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 20.08 | 508.3 | 1 | 34.985 | 25.329 |
| Coldest pixel | -0.57 | 1,389.2 | 2,756 | 40.078 | 22.348 |
| Wettest pixel | 12.56 | 1,877.4 | 772 | 39.677 | 20.228 |
| Driest pixel | 18.17 | 305.1 | 31 | 36.405 | 25.405 |
| Highest pixel | -0.34 | 1,387.2 | 2,788 | 40.081 | 22.348 |
| Lowest pixel | 18.85 | 391.2 | -3 | 37.404 | 23.308 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Athens | 37.985 | 23.731 | 95 | 18.01 | 391.5 | 31 (Hot & Dry) |
| Thessaloniki | 40.698 | 22.883 | 97 | 15.79 | 518.6 | 21 (Moderate & Dry) |
| Patra | 38.230 | 21.730 | 10 | 17.84 | 837.0 | 33 (Hot & Wet) |
| Iraklio | 35.325 | 25.131 | 68 | 18.84 | 628.7 | 32 (Hot & Moderate) |
| Larissa | 39.630 | 22.420 | 79 | 16.53 | 440.9 | 31 (Hot & Dry) |
| Volos | 39.370 | 22.950 | 20 | 17.08 | 559.1 | 31 (Hot & Dry) |
| Ioanina | 39.668 | 20.851 | 501 | 13.79 | 1,116.0 | 23 (Moderate & Wet) |
| Hania | 35.512 | 24.016 | 18 | 18.55 | 717.2 | 32 (Hot & Moderate) |
| Agrinio | 38.622 | 21.408 | 70 | 17.05 | 1,028.8 | 33 (Hot & Wet) |
| Chalkida | 38.464 | 23.612 | 10 | 18.00 | 431.7 | 31 (Hot & Dry) |
| Kalamata | 37.039 | 22.114 | 23 | 17.95 | 997.0 | 33 (Hot & Wet) |
| Kavala | 40.941 | 24.402 | 76 | 15.25 | 597.3 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
