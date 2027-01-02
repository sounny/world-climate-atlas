# South Sudan (SSD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 628,094 km² (2,254,547 grid pixels; `744,462` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (7.3°N, 30.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![South Sudan Thermo-Pluviometric Map](../../outputs_web/ssd/map_4x5.jpg)

![South Sudan Climate-Topography Summary](../../outputs_web/ssd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.68°C` to `31.15°C` (median `27.75°C`, mean `27.32°C`, tertiles `T1 = 27.05°C`, `T2 = 27.95°C`).
- **Annual Precipitation (BIO12):** `249.3` to `3,853.7 mm/yr` (median `977.6 mm/yr`, mean `1,035.0 mm/yr`, tertiles `P1 = 933.6 mm/yr`, `P2 = 1067.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `367 m` to `3,083 m` (median `450 m`, mean `514 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `29.03%` (182,340.8 km²).
- **Empirical Lapse Rate:** `-6.28°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.865` for BIO1 vs elevation, `r = 0.633` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 8,128.42 | 1.29% | 25.75 | 783.4 | 893.6 |
| 21 | Moderate & Dry | `#F2B980` | 39,695.46 | 6.32% | 27.70 | 868.2 | 463.0 |
| 31 | Hot & Dry | `#D95F02` | 161,541.00 | 25.72% | 28.49 | 809.3 | 423.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 15,506.32 | 2.47% | 26.34 | 1,015.4 | 646.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 121,308.70 | 19.31% | 27.62 | 996.9 | 432.3 |
| 32 | Hot & Moderate | `#994D32` | 72,549.59 | 11.55% | 28.25 | 957.2 | 423.4 |
| 13 | Cool & Wet | `#1C6BA0` | 182,340.81 | 29.03% | 25.78 | 1,329.0 | 670.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 26,466.05 | 4.21% | 27.29 | 1,112.4 | 494.3 |
| 33 | Hot & Wet | `#2E1E36` | 558.02 | 0.09% | 28.02 | 1,086.2 | 429.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 31.15 | 284.9 | 379 | 5.034 | 35.783 |
| Coldest pixel | 10.68 | 2,745.0 | 3,083 | 3.945 | 32.912 |
| Wettest pixel | 17.81 | 3,853.7 | 1,876 | 3.960 | 32.770 |
| Driest pixel | 30.65 | 249.3 | 367 | 4.628 | 35.865 |
| Highest pixel | 10.68 | 2,745.0 | 3,083 | 3.945 | 32.912 |
| Lowest pixel | 30.65 | 249.3 | 367 | 4.628 | 35.865 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Yei | 4.090 | 30.680 | 824 | 24.62 | 1,421.8 | 13 (Cool & Wet) |
| Malakal | 9.537 | 31.656 | 393 | 27.95 | 822.3 | 31 (Hot & Dry) |
| Wau | 7.700 | 27.990 | 439 | 27.62 | 1,055.0 | 22 (Moderate & Moderate) |
| Juba | 4.830 | 31.580 | 505 | 27.35 | 1,045.0 | 22 (Moderate & Moderate) |
| Gogrial | 8.534 | 28.117 | 414 | 27.95 | 986.2 | 32 (Hot & Moderate) |
| Aweil | 8.767 | 27.400 | 424 | 27.95 | 955.2 | 32 (Hot & Moderate) |
| Yambio | 4.571 | 28.416 | 664 | 25.15 | 1,642.7 | 13 (Cool & Wet) |
| Rumbek | 6.800 | 29.683 | 425 | 27.45 | 1,047.6 | 22 (Moderate & Moderate) |
| Bor | 6.207 | 31.559 | 425 | 27.75 | 921.2 | 21 (Moderate & Dry) |
| Maridi | 4.915 | 29.477 | 722 | 25.05 | 1,503.8 | 13 (Cool & Wet) |
| Bentiu | 9.233 | 29.833 | 390 | 28.05 | 888.7 | 31 (Hot & Dry) |
| Kapoeta | 4.772 | 33.590 | 666 | 28.25 | 809.6 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
