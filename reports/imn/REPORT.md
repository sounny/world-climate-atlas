# Isle of Man (IMN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 579 km² (1,937,295 grid pixels; `1,283` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (54.2°N, 4.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Isle of Man Thermo-Pluviometric Map](../../outputs_web/imn/map_4x5.jpg)

![Isle of Man Climate-Topography Summary](../../outputs_web/imn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `7.35°C` to `10.25°C` (median `9.69°C`, mean `9.54°C`, tertiles `T1 = 9.38°C`, `T2 = 9.94°C`).
- **Annual Precipitation (BIO12):** `918.2` to `1,246.3 mm/yr` (median `1,052.9 mm/yr`, mean `1,068.3 mm/yr`, tertiles `P1 = 1016.8 mm/yr`, `P2 = 1099.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `615 m` (median `106 m`, mean `136 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `26.09%` (151.2 km²).
- **Empirical Lapse Rate:** `-3.94°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.982` for BIO1 vs elevation, `r = 0.794` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2.51 | 0.43% | 9.26 | 1,009.6 | 217.0 |
| 21 | Moderate & Dry | `#F2B980` | 39.43 | 6.81% | 9.74 | 995.4 | 100.5 |
| 31 | Hot & Dry | `#D95F02` | 151.21 | 26.09% | 10.11 | 982.1 | 23.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 42.70 | 7.37% | 9.12 | 1,064.6 | 220.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 111.06 | 19.17% | 9.69 | 1,057.8 | 103.1 |
| 32 | Hot & Moderate | `#994D32` | 39.40 | 6.80% | 10.05 | 1,036.6 | 33.5 |
| 13 | Cool & Wet | `#1C6BA0` | 147.94 | 25.53% | 8.74 | 1,173.0 | 290.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 42.66 | 7.36% | 9.60 | 1,138.9 | 123.4 |
| 33 | Hot & Wet | `#2E1E36` | 2.55 | 0.44% | 10.00 | 1,121.2 | 47.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 10.25 | 970.4 | 2 | 54.418 | -4.364 |
| Coldest pixel | 7.35 | 1,229.9 | 608 | 54.263 | -4.463 |
| Wettest pixel | 8.15 | 1,246.3 | 416 | 54.246 | -4.454 |
| Driest pixel | 10.25 | 918.2 | 0 | 54.037 | -4.841 |
| Highest pixel | 7.47 | 1,226.8 | 615 | 54.263 | -4.461 |
| Lowest pixel | 10.24 | 960.8 | -1 | 54.077 | -4.686 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Douglas | 54.149 | -4.480 | 14 | 10.08 | 1,001.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
