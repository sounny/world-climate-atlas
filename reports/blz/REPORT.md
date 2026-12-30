# Belize (BLZ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 22,042 km² (1,597,382 grid pixels; `28,360` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (17.2°N, 88.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Belize Thermo-Pluviometric Map](../../outputs_web/blz/map_4x5.jpg)

![Belize Climate-Topography Summary](../../outputs_web/blz/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.29°C` to `26.45°C` (median `25.75°C`, mean `25.20°C`, tertiles `T1 = 25.42°C`, `T2 = 25.95°C`).
- **Annual Precipitation (BIO12):** `1205.4` to `3,961.9 mm/yr` (median `1,974.7 mm/yr`, mean `2,168.8 mm/yr`, tertiles `P1 = 1697.4 mm/yr`, `P2 = 2464.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `1,119 m` (median `35 m`, mean `160 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.03%` (4,414.3 km²).
- **Empirical Lapse Rate:** `-4.92°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.985` for BIO1 vs elevation, `r = 0.343` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 587.71 | 2.67% | 25.23 | 1,592.2 | 192.7 |
| 21 | Moderate & Dry | `#F2B980` | 2,345.43 | 10.64% | 25.71 | 1,554.7 | 83.6 |
| 31 | Hot & Dry | `#D95F02` | 4,414.29 | 20.03% | 26.10 | 1,514.0 | 14.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,935.42 | 13.32% | 23.70 | 2,110.9 | 448.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,660.34 | 7.53% | 25.73 | 1,922.8 | 43.6 |
| 32 | Hot & Moderate | `#994D32` | 2,751.66 | 12.48% | 26.16 | 1,936.7 | 8.7 |
| 13 | Cool & Wet | `#1C6BA0` | 3,824.30 | 17.35% | 23.55 | 2,991.6 | 434.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,539.02 | 11.52% | 25.72 | 2,965.2 | 27.8 |
| 33 | Hot & Wet | `#2E1E36` | 984.12 | 4.46% | 26.04 | 2,899.0 | 8.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.45 | 1,621.6 | 2 | 18.146 | -87.837 |
| Coldest pixel | 20.29 | 2,947.7 | 1,090 | 16.497 | -89.046 |
| Wettest pixel | 23.45 | 3,961.9 | 485 | 16.430 | -88.895 |
| Driest pixel | 26.05 | 1,205.4 | 55 | 17.991 | -89.082 |
| Highest pixel | 20.36 | 2,961.8 | 1,119 | 16.494 | -89.046 |
| Lowest pixel | 26.24 | 2,677.6 | -3 | 16.686 | -88.189 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Belmopan | 17.252 | -88.767 | 72 | 25.62 | 1,774.2 | 22 (Moderate & Moderate) |
| Belize City | 17.499 | -88.188 | 3 | 26.45 | 2,097.1 | 32 (Hot & Moderate) |
| Orange Walk | 18.090 | -88.560 | 4 | 26.08 | 1,465.7 | 31 (Hot & Dry) |
| El Cayo | 17.156 | -89.061 | 128 | 25.84 | 1,489.7 | 21 (Moderate & Dry) |
| Dangriga | 16.970 | -88.220 | 0 | 26.35 | 2,499.7 | 33 (Hot & Wet) |
| Corozal | 18.398 | -88.388 | 4 | 26.15 | 1,371.7 | 31 (Hot & Dry) |
| Punta Gorda | 16.100 | -88.810 | 8 | 25.86 | 3,582.4 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
