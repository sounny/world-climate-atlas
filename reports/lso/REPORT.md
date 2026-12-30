# Lesotho (LSO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 30,548 km² (3,271,867 grid pixels; `41,674` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (29.6°S, 28.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Lesotho Thermo-Pluviometric Map](../../outputs_web/lso/map_4x5.jpg)

![Lesotho Climate-Topography Summary](../../outputs_web/lso/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.85°C` to `15.75°C` (median `10.70°C`, mean `10.70°C`, tertiles `T1 = 9.23°C`, `T2 = 12.47°C`).
- **Annual Precipitation (BIO12):** `428.0` to `1,947.6 mm/yr` (median `889.3 mm/yr`, mean `947.3 mm/yr`, tertiles `P1 = 769.5 mm/yr`, `P2 = 1020.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `1,384 m` to `3,470 m` (median `2,207 m`, mean `2,213 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `21.78%` (6,653.8 km²).
- **Empirical Lapse Rate:** `-5.06°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.987` for BIO1 vs elevation, `r = 0.687` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 213.84 | 0.70% | 8.88 | 733.8 | 2,525.5 |
| 21 | Moderate & Dry | `#F2B980` | 3,512.54 | 11.50% | 11.06 | 665.7 | 2,150.8 |
| 31 | Hot & Dry | `#D95F02` | 6,456.13 | 21.13% | 13.94 | 664.5 | 1,651.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 3,314.91 | 10.85% | 8.24 | 915.6 | 2,613.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,069.51 | 13.32% | 10.60 | 883.4 | 2,223.3 |
| 32 | Hot & Moderate | `#994D32` | 2,798.08 | 9.16% | 13.47 | 872.3 | 1,720.8 |
| 13 | Cool & Wet | `#1C6BA0` | 6,653.75 | 21.78% | 7.23 | 1,339.3 | 2,830.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,600.45 | 8.51% | 10.63 | 1,203.6 | 2,229.5 |
| 33 | Hot & Wet | `#2E1E36` | 928.30 | 3.04% | 13.04 | 1,121.2 | 1,813.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 15.75 | 625.4 | 1,422 | -29.638 | 27.028 |
| Coldest pixel | 3.85 | 1,841.6 | 3,398 | -29.197 | 29.354 |
| Wettest pixel | 6.47 | 1,947.6 | 3,034 | -28.805 | 28.579 |
| Driest pixel | 13.54 | 428.0 | 1,783 | -29.588 | 28.746 |
| Highest pixel | 4.76 | 1,577.6 | 3,470 | -29.468 | 29.269 |
| Lowest pixel | 14.83 | 637.7 | 1,384 | -30.330 | 27.382 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Maseru | -29.317 | 27.483 | 1,546 | 14.56 | 662.0 | 31 (Hot & Dry) |
| Mafetang | -29.817 | 27.250 | 1,647 | 13.95 | 693.2 | 31 (Hot & Dry) |
| Hlotse | -28.878 | 28.056 | 1,604 | 14.07 | 717.8 | 31 (Hot & Dry) |
| Qacha's Nek | -30.117 | 28.702 | 2,037 | 11.08 | 728.5 | 21 (Moderate & Dry) |
| Mohales Hoek | -30.159 | 27.480 | 1,700 | 13.40 | 923.9 | 32 (Hot & Moderate) |
| Moyeni | -30.411 | 27.716 | 1,613 | 14.26 | 667.7 | 31 (Hot & Dry) |
| Butha-Buthe | -28.750 | 28.250 | 1,660 | 13.88 | 745.5 | 31 (Hot & Dry) |
| Mokhotlong | -29.291 | 29.078 | 2,180 | 11.54 | 975.8 | 22 (Moderate & Moderate) |
| Teyateyaneng | -29.153 | 27.753 | 1,650 | 13.79 | 795.0 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
