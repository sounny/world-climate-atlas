# Chad (TCD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,269,946 km² (2,438,688 grid pixels; `1,547,121` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.4°N, 18.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Chad Thermo-Pluviometric Map](../../outputs_web/tcd/map_4x5.jpg)

![Chad Climate-Topography Summary](../../outputs_web/tcd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.47°C` to `29.55°C` (median `27.55°C`, mean `26.68°C`, tertiles `T1 = 26.81°C`, `T2 = 27.95°C`).
- **Annual Precipitation (BIO12):** `1.4` to `1,647.7 mm/yr` (median `112.3 mm/yr`, mean `305.3 mm/yr`, tertiles `P1 = 26.8 mm/yr`, `P2 = 384.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `164 m` to `3,357 m` (median `418 m`, mean `516 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `23.05%` (292,682.7 km²).
- **Empirical Lapse Rate:** `-5.69°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.881` for BIO1 vs elevation, `r = -0.254` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 292,682.69 | 23.05% | 24.07 | 8.3 | 721.0 |
| 21 | Moderate & Dry | `#F2B980` | 73,204.91 | 5.76% | 27.37 | 13.5 | 394.2 |
| 31 | Hot & Dry | `#D95F02` | 57,427.76 | 4.52% | 28.39 | 16.4 | 255.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 101,563.38 | 8.00% | 23.29 | 100.8 | 1,081.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 128,723.08 | 10.14% | 27.53 | 78.9 | 368.2 |
| 32 | Hot & Moderate | `#994D32` | 193,028.90 | 15.20% | 28.59 | 215.1 | 334.4 |
| 13 | Cool & Wet | `#1C6BA0` | 29,069.29 | 2.29% | 26.09 | 752.8 | 706.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 206,683.48 | 16.27% | 27.47 | 871.8 | 440.5 |
| 33 | Hot & Wet | `#2E1E36` | 187,562.59 | 14.77% | 28.45 | 636.3 | 360.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.55 | 307.5 | 273 | 13.749 | 13.626 |
| Coldest pixel | 10.47 | 222.6 | 3,082 | 19.779 | 18.541 |
| Wettest pixel | 23.96 | 1,647.7 | 956 | 7.461 | 15.847 |
| Driest pixel | 23.65 | 1.4 | 551 | 20.945 | 21.201 |
| Highest pixel | 11.73 | 227.6 | 3,357 | 19.793 | 18.548 |
| Lowest pixel | 29.03 | 16.7 | 164 | 17.149 | 17.743 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| N'Djamena | 12.115 | 15.047 | 297 | 28.75 | 486.0 | 33 (Hot & Wet) |
| Bongor | 10.286 | 15.387 | 328 | 28.35 | 768.3 | 33 (Hot & Wet) |
| Sarh | 9.150 | 18.390 | 367 | 27.56 | 1,015.5 | 23 (Moderate & Wet) |
| Abéché | 13.840 | 20.830 | 533 | 28.25 | 377.5 | 32 (Hot & Moderate) |
| Moundou | 8.550 | 16.090 | 400 | 27.05 | 992.5 | 23 (Moderate & Wet) |
| Kelo | 9.317 | 15.800 | 378 | 27.45 | 936.3 | 23 (Moderate & Wet) |
| Pala | 9.350 | 14.967 | 458 | 26.86 | 1,048.6 | 23 (Moderate & Wet) |
| Am Timan | 11.033 | 20.283 | 435 | 27.75 | 743.3 | 23 (Moderate & Wet) |
| Doba | 8.650 | 16.850 | 387 | 27.19 | 1,002.1 | 23 (Moderate & Wet) |
| Mongo | 12.184 | 18.700 | 412 | 27.85 | 664.5 | 23 (Moderate & Wet) |
| Ati | 13.217 | 18.333 | 333 | 28.85 | 343.5 | 32 (Hot & Moderate) |
| Laï | 9.395 | 16.305 | 360 | 27.75 | 973.2 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
