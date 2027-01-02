# Chile (CHL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 752,324 km² (244,805 grid pixels; `1,192,929` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 71.4°W, parallels -50°/-24°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Chile Thermo-Pluviometric Map](../../outputs_web/chl/map_4x5.jpg)

![Chile Climate-Topography Summary](../../outputs_web/chl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-15.64°C` to `22.76°C` (median `8.14°C`, mean `8.63°C`, tertiles `T1 = 5.49°C`, `T2 = 11.69°C`).
- **Annual Precipitation (BIO12):** `2.9` to `6,537.0 mm/yr` (median `933.0 mm/yr`, mean `1,733.2 mm/yr`, tertiles `P1 = 355.0 mm/yr`, `P2 = 1978.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `6,419 m` (median `839 m`, mean `1,334 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `22.19%` (166,967.7 km²).
- **Empirical Lapse Rate:** `-3.18°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.341` for BIO1 vs elevation, `r = -0.383` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 65,585 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 39,640.65 | 5.27% | 1.30 | 223.6 | 4,262.7 |
| 21 | Moderate & Dry | `#F2B980` | 44,167.41 | 5.87% | 8.63 | 189.5 | 2,876.1 |
| 31 | Hot & Dry | `#D95F02` | 166,967.67 | 22.19% | 16.22 | 64.4 | 1,396.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 95,292.44 | 12.67% | 2.22 | 1,016.8 | 2,245.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 82,219.23 | 10.93% | 8.55 | 1,086.5 | 792.5 |
| 32 | Hot & Moderate | `#994D32` | 73,260.98 | 9.74% | 13.73 | 933.5 | 347.6 |
| 13 | Cool & Wet | `#1C6BA0` | 115,842.63 | 15.40% | 2.49 | 4,377.0 | 954.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 124,386.01 | 16.53% | 8.16 | 3,936.5 | 452.8 |
| 33 | Hot & Wet | `#2E1E36` | 10,547.07 | 1.40% | 12.41 | 2,335.8 | 282.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 22.76 | 47.1 | 884 | -18.994 | -69.844 |
| Coldest pixel | -15.64 | 1,239.6 | 6,076 | -33.365 | -69.779 |
| Wettest pixel | 2.11 | 6,537.0 | 716 | -48.185 | -73.937 |
| Driest pixel | 19.16 | 2.9 | 680 | -23.743 | -69.901 |
| Highest pixel | -12.16 | 290.6 | 6,419 | -27.120 | -68.575 |
| Lowest pixel | 8.56 | 4,776.6 | -0 | -46.592 | -73.853 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Santiago | -33.440 | -70.650 | 589 | 15.66 | 621.8 | 32 (Hot & Moderate) |
| Concepción | -36.830 | -73.050 | 92 | 13.12 | 1,607.7 | 32 (Hot & Moderate) |
| Valparaíso | -33.048 | -71.617 | 74 | 13.89 | 595.6 | 32 (Hot & Moderate) |
| Antofagasta | -23.650 | -70.400 | 77 | 16.13 | 35.8 | 31 (Hot & Dry) |
| Temuco | -38.730 | -72.580 | 107 | 11.77 | 1,624.2 | 32 (Hot & Moderate) |
| San Bernardo | -33.600 | -70.700 | 576 | 15.29 | 557.6 | 32 (Hot & Moderate) |
| Rancagua | -34.170 | -70.740 | 517 | 15.42 | 734.3 | 32 (Hot & Moderate) |
| Talca | -35.430 | -71.666 | 94 | 14.45 | 821.6 | 32 (Hot & Moderate) |
| Arica | -18.500 | -70.290 | 84 | 18.93 | 30.5 | 31 (Hot & Dry) |
| Coquimbo | -29.953 | -71.344 | 13 | 15.33 | 108.3 | 31 (Hot & Dry) |
| La Serena | -29.900 | -71.250 | 39 | 15.47 | 118.2 | 31 (Hot & Dry) |
| Osorno | -40.579 | -73.131 | 40 | 11.41 | 1,197.9 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
