# Greenland (GRL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 2,159,336 km² (1,810,106 grid pixels; `9,560,868` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 41.5°W, parallels 64°/80°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Greenland Thermo-Pluviometric Map](../../outputs_web/grl/map_4x5.jpg)

![Greenland Climate-Topography Summary](../../outputs_web/grl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-28.25°C` to `0.85°C` (median `-19.42°C`, mean `-18.69°C`, tertiles `T1 = -22.55°C`, `T2 = -16.75°C`).
- **Annual Precipitation (BIO12):** `90.3` to `3,766.1 mm/yr` (median `369.0 mm/yr`, mean `539.0 mm/yr`, tertiles `P1 = 227.6 mm/yr`, `P2 = 571.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `3,409 m` (median `1,970 m`, mean `1,795 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `21.34%` (460,817.1 km²).
- **Empirical Lapse Rate:** `-5.72°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.762` for BIO1 vs elevation, `r = -0.203` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 453,579.56 | 21.01% | -26.11 | 142.1 | 2,420.7 |
| 21 | Moderate & Dry | `#F2B980` | 231,207.21 | 10.71% | -19.83 | 181.2 | 1,236.0 |
| 31 | Hot & Dry | `#D95F02` | 34,992.32 | 1.62% | -14.57 | 192.3 | 658.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 258,190.18 | 11.96% | -24.92 | 369.0 | 2,817.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 237,618.04 | 11.00% | -19.69 | 377.8 | 1,608.2 |
| 32 | Hot & Moderate | `#994D32` | 223,969.69 | 10.37% | -11.73 | 405.6 | 670.0 |
| 13 | Cool & Wet | `#1C6BA0` | 8,009.36 | 0.37% | -23.03 | 623.1 | 2,830.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 250,952.65 | 11.62% | -19.16 | 760.2 | 2,446.3 |
| 33 | Hot & Wet | `#2E1E36` | 460,817.09 | 21.34% | -10.17 | 1,257.0 | 1,245.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 0.85 | 1,470.3 | 0 | 59.763 | -43.912 |
| Coldest pixel | -28.25 | 108.9 | 2,787 | 75.569 | -38.983 |
| Wettest pixel | -9.76 | 3,766.1 | 760 | 67.288 | -33.768 |
| Driest pixel | -27.85 | 90.3 | 2,506 | 77.688 | -41.107 |
| Highest pixel | -24.97 | 1,276.7 | 3,409 | 68.837 | -29.924 |
| Lowest pixel | -18.93 | 200.7 | -0 | 79.728 | -20.564 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Sisimiut | 66.950 | -53.667 | 38 | -4.96 | 646.2 | 33 (Hot & Wet) |
| Ilulissat | 69.217 | -51.100 | 50 | -5.62 | 453.1 | 32 (Hot & Moderate) |
| Qaqortoq | 60.729 | -46.036 | 192 | -0.76 | 1,287.8 | 33 (Hot & Wet) |
| Paamiut | 62.004 | -49.635 | 64 | -0.79 | 1,180.8 | 33 (Hot & Wet) |
| Qasigiannguit | 68.819 | -51.178 | 38 | -5.34 | 485.6 | 32 (Hot & Moderate) |
| Qaanaaq | 77.466 | -69.230 | 46 | -10.31 | 230.7 | 32 (Hot & Moderate) |
| Kangerlussuaq | 67.014 | -50.710 | 42 | -5.03 | 234.4 | 32 (Hot & Moderate) |
| Ittoqqortoormiit | 70.483 | -21.967 | 18 | -6.94 | 711.4 | 33 (Hot & Wet) |
| Kulusuk | 65.567 | -37.183 | 25 | -2.13 | 1,593.2 | 33 (Hot & Wet) |
| Tasiusaq | 73.369 | -56.060 | 20 | -8.75 | 402.8 | 32 (Hot & Moderate) |
| Nuussuaq | 74.121 | -57.067 | 119 | -9.99 | 403.1 | 32 (Hot & Moderate) |
| Narsarsuaq | 61.167 | -45.417 | 33 | 0.40 | 933.4 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
