# Solomon Islands (SLB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 28,597 km² (65,788 grid pixels; `39,819` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.9°S, 159.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Solomon Islands Thermo-Pluviometric Map](../../outputs_web/slb/map_4x5.jpg)

![Solomon Islands Climate-Topography Summary](../../outputs_web/slb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `14.55°C` to `27.15°C` (median `25.78°C`, mean `25.39°C`, tertiles `T1 = 25.23°C`, `T2 = 26.20°C`).
- **Annual Precipitation (BIO12):** `2206.8` to `5,583.5 mm/yr` (median `3,815.5 mm/yr`, mean `3,783.9 mm/yr`, tertiles `P1 = 3553.0 mm/yr`, `P2 = 4097.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `2,201 m` (median `156 m`, mean `236 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `16.47%` (4,710.7 km²).
- **Empirical Lapse Rate:** `-5.55°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.976` for BIO1 vs elevation, `r = 0.351` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,592.70 | 5.57% | 24.38 | 3,274.6 | 384.9 |
| 21 | Moderate & Dry | `#F2B980` | 3,336.68 | 11.67% | 25.81 | 3,161.8 | 135.8 |
| 31 | Hot & Dry | `#D95F02` | 4,602.93 | 16.10% | 26.52 | 2,997.9 | 41.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 3,228.87 | 11.29% | 23.61 | 3,839.4 | 543.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 2,985.88 | 10.44% | 25.76 | 3,818.9 | 156.3 |
| 32 | Hot & Moderate | `#994D32` | 3,317.99 | 11.60% | 26.55 | 3,800.0 | 41.7 |
| 13 | Cool & Wet | `#1C6BA0` | 4,710.73 | 16.47% | 23.89 | 4,468.4 | 516.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 3,209.75 | 11.22% | 25.72 | 4,409.6 | 186.5 |
| 33 | Hot & Wet | `#2E1E36` | 1,611.83 | 5.64% | 26.50 | 4,363.4 | 62.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.15 | 3,400.2 | 0 | -4.465 | 159.409 |
| Coldest pixel | 14.55 | 4,149.3 | 2,200 | -9.706 | 160.062 |
| Wettest pixel | 24.24 | 5,583.5 | 505 | -11.638 | 166.901 |
| Driest pixel | 26.47 | 2,206.8 | 2 | -9.408 | 160.032 |
| Highest pixel | 14.55 | 4,149.3 | 2,200 | -9.706 | 160.062 |
| Lowest pixel | 26.95 | 3,930.2 | -0 | -7.415 | 158.286 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Honiara | -9.438 | 159.950 | 63 | 26.09 | 2,500.6 | 21 (Moderate & Dry) |
| Gizo | -8.100 | 156.835 | 10 | 26.79 | 3,724.6 | 32 (Hot & Moderate) |
| Lata | -10.738 | 165.857 | 136 | 26.16 | 4,221.2 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
