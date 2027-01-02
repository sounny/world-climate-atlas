# New Zealand (NZL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 269,221 km² (250,624 grid pixels; `430,758` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 171.5°E, parallels -49°/-33°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![New Zealand Thermo-Pluviometric Map](../../outputs_web/nzl/map_4x5.jpg)

![New Zealand Climate-Topography Summary](../../outputs_web/nzl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-7.07°C` to `19.47°C` (median `10.34°C`, mean `9.99°C`, tertiles `T1 = 8.84°C`, `T2 = 11.88°C`).
- **Annual Precipitation (BIO12):** `394.7` to `6,517.9 mm/yr` (median `1,468.4 mm/yr`, mean `1,782.1 mm/yr`, tertiles `P1 = 1255.5 mm/yr`, `P2 = 1750.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `3,313 m` (median `355 m`, mean `485 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `17.94%` (48,304.7 km²).
- **Empirical Lapse Rate:** `-6.48°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.881` for BIO1 vs elevation, `r = 0.421` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 2,405 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 27,589.79 | 10.25% | 6.99 | 929.2 | 736.7 |
| 21 | Moderate & Dry | `#F2B980` | 39,041.85 | 14.50% | 10.23 | 879.5 | 247.9 |
| 31 | Hot & Dry | `#D95F02` | 23,108.22 | 8.58% | 13.25 | 1,057.3 | 111.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 15,473.87 | 5.75% | 6.58 | 1,486.1 | 885.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 25,962.37 | 9.64% | 10.52 | 1,498.0 | 458.0 |
| 32 | Hot & Moderate | `#994D32` | 48,304.69 | 17.94% | 13.89 | 1,469.6 | 162.3 |
| 13 | Cool & Wet | `#1C6BA0` | 46,676.20 | 17.34% | 5.27 | 3,325.0 | 1,086.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 24,734.56 | 9.19% | 10.41 | 2,760.1 | 408.0 |
| 33 | Hot & Wet | `#2E1E36` | 18,329.10 | 6.81% | 13.21 | 2,129.5 | 209.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.47 | 1,804.2 | 35 | -29.251 | -177.914 |
| Coldest pixel | -7.07 | 6,510.4 | 3,137 | -43.610 | 170.141 |
| Wettest pixel | 3.90 | 6,517.9 | 1,315 | -44.674 | 167.813 |
| Driest pixel | 9.76 | 394.7 | 180 | -45.201 | 169.349 |
| Highest pixel | -6.38 | 6,510.4 | 3,313 | -43.601 | 170.141 |
| Lowest pixel | 10.44 | 821.4 | -1 | -45.934 | 170.130 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Wellington | -41.292 | 174.777 | 37 | 13.01 | 1,233.5 | 31 (Hot & Dry) |
| Auckland | -36.848 | 174.763 | 25 | 15.71 | 1,196.4 | 31 (Hot & Dry) |
| Manukau | -37.000 | 174.885 | 31 | 15.55 | 1,219.1 | 31 (Hot & Dry) |
| Christchurch | -43.535 | 172.630 | 10 | 11.99 | 667.9 | 31 (Hot & Dry) |
| Waitakere | -36.852 | 174.554 | 97 | 15.36 | 1,350.1 | 32 (Hot & Moderate) |
| Hamilton | -37.778 | 175.290 | 40 | 14.26 | 1,343.9 | 32 (Hot & Moderate) |
| Tauranga | -37.696 | 176.154 | 16 | 14.98 | 1,693.9 | 32 (Hot & Moderate) |
| Dunedin | -45.885 | 170.491 | 43 | 10.26 | 873.2 | 21 (Moderate & Dry) |
| Lower Hutt | -41.204 | 174.912 | 23 | 13.06 | 1,349.7 | 32 (Hot & Moderate) |
| Palmerston North | -40.353 | 175.607 | 34 | 13.25 | 1,081.7 | 31 (Hot & Dry) |
| Hastings | -39.638 | 176.837 | 12 | 14.55 | 798.8 | 31 (Hot & Dry) |
| Nelson | -41.293 | 173.247 | 63 | 12.81 | 1,140.2 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
