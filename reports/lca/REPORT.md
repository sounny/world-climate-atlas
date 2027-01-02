# Saint Lucia (LCA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 614 km² (1,856,781 grid pixels; `850` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.9°N, 61.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saint Lucia Thermo-Pluviometric Map](../../outputs_web/lca/map_4x5.jpg)

![Saint Lucia Climate-Topography Summary](../../outputs_web/lca/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.05°C` to `26.71°C` (median `25.91°C`, mean `25.77°C`, tertiles `T1 = 25.61°C`, `T2 = 26.14°C`).
- **Annual Precipitation (BIO12):** `1598.1` to `2,481.8 mm/yr` (median `2,204.5 mm/yr`, mean `2,154.2 mm/yr`, tertiles `P1 = 2058.3 mm/yr`, `P2 = 2326.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `897 m` (median `134 m`, mean `164 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `16.05%` (98.6 km²).
- **Empirical Lapse Rate:** `-3.40°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.951` for BIO1 vs elevation, `r = 0.192` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 47.38 | 7.71% | 25.09 | 1,871.2 | 317.0 |
| 21 | Moderate & Dry | `#F2B980` | 58.82 | 9.57% | 25.91 | 1,855.5 | 144.9 |
| 31 | Hot & Dry | `#D95F02` | 98.58 | 16.05% | 26.38 | 1,858.0 | 43.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 65.29 | 10.63% | 24.97 | 2,211.1 | 338.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 64.34 | 10.47% | 25.91 | 2,212.6 | 131.3 |
| 32 | Hot & Moderate | `#994D32` | 75.16 | 12.23% | 26.30 | 2,181.2 | 42.2 |
| 13 | Cool & Wet | `#1C6BA0` | 92.12 | 14.99% | 25.12 | 2,417.7 | 300.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 81.63 | 13.29% | 25.88 | 2,393.8 | 125.3 |
| 33 | Hot & Wet | `#2E1E36` | 31.04 | 5.05% | 26.28 | 2,375.2 | 38.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.71 | 1,849.4 | 2 | 13.986 | -61.027 |
| Coldest pixel | 23.05 | 2,294.5 | 767 | 13.862 | -61.013 |
| Wettest pixel | 25.65 | 2,481.8 | 197 | 13.987 | -60.896 |
| Driest pixel | 26.58 | 1,598.1 | 0 | 13.789 | -61.068 |
| Highest pixel | 23.35 | 2,310.8 | 897 | 13.863 | -61.011 |
| Lowest pixel | 26.34 | 2,082.1 | 0 | 14.109 | -60.943 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Castries | 14.008 | -60.993 | 12 | 26.40 | 1,932.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
