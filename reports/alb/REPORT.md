# Albania (ALB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 28,728 km² (1,548,339 grid pixels; `45,224` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (41.1°N, 20.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Albania Thermo-Pluviometric Map](../../outputs_web/alb/map_4x5.jpg)

![Albania Climate-Topography Summary](../../outputs_web/alb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-0.78°C` to `17.79°C` (median `12.41°C`, mean `12.08°C`, tertiles `T1 = 10.60°C`, `T2 = 14.27°C`).
- **Annual Precipitation (BIO12):** `559.6` to `3,262.7 mm/yr` (median `1,319.1 mm/yr`, mean `1,408.0 mm/yr`, tertiles `P1 = 1154.8 mm/yr`, `P2 = 1511.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `2,705 m` (median `623 m`, mean `690 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `15.11%` (4,342.0 km²).
- **Empirical Lapse Rate:** `-6.42°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.982` for BIO1 vs elevation, `r = 0.290` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,248.06 | 7.83% | 8.93 | 969.7 | 1,212.9 |
| 21 | Moderate & Dry | `#F2B980` | 2,986.06 | 10.39% | 12.13 | 925.6 | 675.5 |
| 31 | Hot & Dry | `#D95F02` | 4,342.01 | 15.11% | 16.27 | 976.9 | 94.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 3,087.66 | 10.75% | 7.96 | 1,331.6 | 1,327.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 3,234.67 | 11.26% | 12.59 | 1,324.4 | 606.5 |
| 32 | Hot & Moderate | `#994D32` | 3,253.80 | 11.33% | 15.61 | 1,319.9 | 175.1 |
| 13 | Cool & Wet | `#1C6BA0` | 4,240.41 | 14.76% | 7.40 | 2,057.3 | 1,345.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 3,355.40 | 11.68% | 12.43 | 1,885.6 | 605.2 |
| 33 | Hot & Wet | `#2E1E36` | 1,980.32 | 6.89% | 15.60 | 1,778.6 | 160.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 17.79 | 1,135.3 | 0 | 39.741 | 19.990 |
| Coldest pixel | -0.78 | 1,842.7 | 2,691 | 41.789 | 20.547 |
| Wettest pixel | 2.04 | 3,262.7 | 2,373 | 42.430 | 19.729 |
| Driest pixel | 11.05 | 559.6 | 871 | 40.621 | 20.979 |
| Highest pixel | -0.74 | 1,840.7 | 2,705 | 41.790 | 20.547 |
| Lowest pixel | 17.45 | 894.1 | -2 | 40.583 | 19.423 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tirana | 41.328 | 19.819 | 114 | 15.66 | 1,309.2 | 32 (Hot & Moderate) |
| Elbasan | 41.121 | 20.084 | 142 | 15.49 | 1,243.6 | 32 (Hot & Moderate) |
| Shkodër | 42.069 | 19.519 | 17 | 16.25 | 1,810.0 | 33 (Hot & Wet) |
| Durrës | 41.318 | 19.448 | 8 | 16.68 | 941.0 | 31 (Hot & Dry) |
| Vlorë | 40.477 | 19.498 | 20 | 17.14 | 998.5 | 31 (Hot & Dry) |
| Fier | 40.730 | 19.573 | 16 | 17.05 | 880.8 | 31 (Hot & Dry) |
| Korçë | 40.617 | 20.767 | 856 | 11.17 | 617.7 | 21 (Moderate & Dry) |
| Berat | 40.710 | 19.972 | 138 | 15.80 | 1,045.4 | 31 (Hot & Dry) |
| Lushnjë | 40.940 | 19.716 | 122 | 16.05 | 865.8 | 31 (Hot & Dry) |
| Pogradec | 40.900 | 20.664 | 698 | 12.41 | 733.9 | 21 (Moderate & Dry) |
| Gjirokastër | 40.079 | 20.149 | 211 | 15.63 | 1,488.6 | 32 (Hot & Moderate) |
| Krujë | 41.519 | 19.797 | 837 | 11.17 | 1,599.8 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
