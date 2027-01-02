# Latvia (LVA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 64,714 km² (1,925,544 grid pixels; `138,745` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (56.9°N, 24.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Latvia Thermo-Pluviometric Map](../../outputs_web/lva/map_4x5.jpg)

![Latvia Climate-Topography Summary](../../outputs_web/lva/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `5.06°C` to `7.70°C` (median `6.31°C`, mean `6.35°C`, tertiles `T1 = 6.05°C`, `T2 = 6.58°C`).
- **Annual Precipitation (BIO12):** `600.6` to `931.2 mm/yr` (median `719.4 mm/yr`, mean `728.9 mm/yr`, tertiles `P1 = 697.5 mm/yr`, `P2 = 747.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-13 m` to `308 m` (median `91 m`, mean `92 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `13.11%` (8,485.7 km²).
- **Empirical Lapse Rate:** `-4.25°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.830` for BIO1 vs elevation, `r = -0.015` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 6,486.63 | 10.02% | 5.91 | 680.4 | 134.2 |
| 21 | Moderate & Dry | `#F2B980` | 8,462.62 | 13.08% | 6.22 | 673.0 | 118.3 |
| 31 | Hot & Dry | `#D95F02` | 6,622.13 | 10.23% | 6.94 | 663.2 | 33.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 6,853.53 | 10.59% | 5.81 | 717.5 | 132.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 8,254.32 | 12.76% | 6.31 | 722.1 | 99.3 |
| 32 | Hot & Moderate | `#994D32` | 6,463.50 | 9.99% | 6.86 | 721.5 | 39.1 |
| 13 | Cool & Wet | `#1C6BA0` | 6,381.77 | 9.86% | 5.68 | 796.3 | 149.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 6,703.90 | 10.36% | 6.30 | 789.5 | 80.3 |
| 33 | Hot & Wet | `#2E1E36` | 8,485.74 | 13.11% | 7.00 | 795.6 | 42.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 7.70 | 818.6 | 6 | 56.208 | 20.989 |
| Coldest pixel | 5.06 | 825.4 | 242 | 57.562 | 26.930 |
| Wettest pixel | 6.28 | 931.2 | 181 | 56.471 | 21.790 |
| Driest pixel | 7.05 | 600.6 | 30 | 56.331 | 24.111 |
| Highest pixel | 5.18 | 819.1 | 308 | 56.871 | 25.960 |
| Lowest pixel | 7.05 | 653.5 | -14 | 56.583 | 23.759 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Riga | 56.950 | 24.100 | 5 | 7.05 | 728.0 | 32 (Hot & Moderate) |
| Daugavpils | 55.880 | 26.510 | 91 | 6.55 | 620.6 | 21 (Moderate & Dry) |
| Liepaga | 56.510 | 21.010 | 8 | 7.56 | 811.2 | 33 (Hot & Wet) |
| Jelgava | 56.653 | 23.713 | 7 | 7.05 | 656.7 | 31 (Hot & Dry) |
| Ventspils | 57.390 | 21.561 | 8 | 7.45 | 748.9 | 33 (Hot & Wet) |
| Rēzekne | 56.500 | 27.317 | 138 | 6.00 | 666.1 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
