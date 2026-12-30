# Guinea-Bissau (GNB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 33,900 km² (1,820,289 grid pixels; `42,678` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.0°N, 15.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Guinea-Bissau Thermo-Pluviometric Map](../../outputs_web/gnb/map_4x5.jpg)

![Guinea-Bissau Climate-Topography Summary](../../outputs_web/gnb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `25.45°C` to `28.64°C` (median `27.58°C`, mean `27.48°C`, tertiles `T1 = 27.36°C`, `T2 = 27.78°C`).
- **Annual Precipitation (BIO12):** `1075.0` to `2,225.3 mm/yr` (median `1,451.8 mm/yr`, mean `1,500.7 mm/yr`, tertiles `P1 = 1348.8 mm/yr`, `P2 = 1581.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `272 m` (median `29 m`, mean `35 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.56%` (8,663.3 km²).
- **Empirical Lapse Rate:** `-1.76°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = 0.363` for BIO1 vs elevation, `r = -0.200` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 59.09 | 0.17% | 26.28 | 1,312.6 | 16.0 |
| 21 | Moderate & Dry | `#F2B980` | 2,577.62 | 7.60% | 27.62 | 1,269.2 | 29.3 |
| 31 | Hot & Dry | `#D95F02` | 8,663.32 | 25.56% | 28.02 | 1,221.3 | 47.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,015.05 | 11.84% | 26.91 | 1,470.6 | 12.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,664.13 | 13.76% | 27.62 | 1,449.7 | 38.3 |
| 32 | Hot & Moderate | `#994D32` | 2,620.84 | 7.73% | 27.87 | 1,421.6 | 38.6 |
| 13 | Cool & Wet | `#1C6BA0` | 7,225.85 | 21.32% | 26.87 | 1,900.9 | 28.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,058.31 | 11.97% | 27.54 | 1,673.1 | 44.4 |
| 33 | Hot & Wet | `#2E1E36` | 15.87 | 0.05% | 27.81 | 1,591.9 | 19.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.64 | 1,086.5 | 33 | 12.671 | -14.012 |
| Coldest pixel | 25.45 | 1,284.2 | 1 | 12.341 | -16.714 |
| Wettest pixel | 26.65 | 2,225.3 | 1 | 10.935 | -15.028 |
| Driest pixel | 28.26 | 1,075.0 | 36 | 12.681 | -14.422 |
| Highest pixel | 26.48 | 1,937.6 | 272 | 11.683 | -13.893 |
| Lowest pixel | 27.45 | 1,474.0 | -2 | 12.123 | -15.852 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bissau | 11.865 | -15.598 | 15 | 27.06 | 1,606.6 | 13 (Cool & Wet) |
| Bafatá | 12.167 | -14.666 | 2 | 28.02 | 1,288.7 | 31 (Hot & Dry) |
| Gabú | 12.280 | -14.234 | 61 | 27.85 | 1,324.2 | 31 (Hot & Dry) |
| Bolama | 11.583 | -15.483 | 18 | 26.96 | 1,827.1 | 13 (Cool & Wet) |
| Cacheu | 12.269 | -16.165 | 16 | 27.17 | 1,399.1 | 12 (Cool & Moderate) |
| Catió | 11.273 | -15.254 | 2 | 26.95 | 2,059.1 | 13 (Cool & Wet) |
| Farim | 12.493 | -15.227 | 19 | 27.79 | 1,163.3 | 31 (Hot & Dry) |
| Fulacunda | 11.773 | -15.195 | 14 | 27.61 | 1,739.4 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
