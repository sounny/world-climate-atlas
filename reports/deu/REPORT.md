# Germany (DEU) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 357,870 km² (2,860,081 grid pixels; `667,741` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (51.1°N, 10.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Germany Thermo-Pluviometric Map](../../outputs_web/deu/map_4x5.jpg)

![Germany Climate-Topography Summary](../../outputs_web/deu/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-4.42°C` to `11.71°C` (median `9.05°C`, mean `8.93°C`, tertiles `T1 = 8.75°C`, `T2 = 9.35°C`).
- **Annual Precipitation (BIO12):** `507.1` to `3,091.6 mm/yr` (median `817.7 mm/yr`, mean `842.9 mm/yr`, tertiles `P1 = 734.9 mm/yr`, `P2 = 875.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-269 m` to `2,776 m` (median `206 m`, mean `265 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.68%` (66,858.6 km²).
- **Empirical Lapse Rate:** `-5.05°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.759` for BIO1 vs elevation, `r = 0.712` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 16,095.18 | 4.50% | 8.48 | 657.6 | 223.7 |
| 21 | Moderate & Dry | `#F2B980` | 51,035.55 | 14.26% | 9.02 | 643.1 | 113.0 |
| 31 | Hot & Dry | `#D95F02` | 52,159.18 | 14.57% | 9.62 | 621.4 | 91.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 29,779.06 | 8.32% | 8.25 | 814.7 | 408.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 39,386.97 | 11.01% | 9.04 | 806.7 | 232.1 |
| 32 | Hot & Moderate | `#994D32` | 50,123.88 | 14.01% | 9.78 | 814.6 | 103.5 |
| 13 | Cool & Wet | `#1C6BA0` | 66,858.58 | 18.68% | 7.66 | 1,150.0 | 593.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 28,545.07 | 7.98% | 9.03 | 997.8 | 322.2 |
| 33 | Hot & Wet | `#2E1E36` | 23,886.38 | 6.67% | 9.85 | 987.5 | 217.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.71 | 773.5 | 25 | 50.922 | 6.504 |
| Coldest pixel | -4.42 | 2,088.2 | 2,649 | 47.406 | 10.971 |
| Wettest pixel | -1.69 | 3,091.6 | 2,171 | 47.513 | 12.911 |
| Driest pixel | 9.75 | 507.1 | 65 | 51.720 | 11.721 |
| Highest pixel | -4.07 | 2,224.4 | 2,776 | 47.422 | 10.985 |
| Lowest pixel | 10.37 | 747.2 | -269 | 50.920 | 6.545 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Berlin | 52.524 | 13.400 | 40 | 9.45 | 590.9 | 31 (Hot & Dry) |
| Stuttgart | 48.780 | 9.200 | 306 | 9.79 | 780.4 | 32 (Hot & Moderate) |
| Frankfurt | 50.100 | 8.675 | 102 | 10.35 | 726.4 | 31 (Hot & Dry) |
| Mannheim | 49.500 | 8.470 | 99 | 10.65 | 730.8 | 31 (Hot & Dry) |
| Hamburg | 53.552 | 9.998 | 23 | 9.15 | 809.6 | 22 (Moderate & Moderate) |
| Essen | 51.450 | 7.017 | 90 | 10.00 | 941.3 | 33 (Hot & Wet) |
| Duisburg | 51.430 | 6.750 | 33 | 10.38 | 842.1 | 32 (Hot & Moderate) |
| Munich | 48.132 | 11.573 | 523 | 8.95 | 1,007.6 | 23 (Moderate & Wet) |
| Düsseldorf | 51.220 | 6.780 | 44 | 10.45 | 867.0 | 32 (Hot & Moderate) |
| Cologne | 50.932 | 6.948 | 57 | 10.46 | 804.7 | 32 (Hot & Moderate) |
| Wuppertal | 51.250 | 7.170 | 284 | 9.20 | 1,241.3 | 23 (Moderate & Wet) |
| Saarbrücken | 49.250 | 6.970 | 239 | 10.04 | 876.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
