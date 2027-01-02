# Rwanda (RWA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 25,280 km² (2,961,659 grid pixels; `30,242` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (2.0°S, 29.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Rwanda Thermo-Pluviometric Map](../../outputs_web/rwa/map_4x5.jpg)

![Rwanda Climate-Topography Summary](../../outputs_web/rwa/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.53°C` to `24.47°C` (median `19.85°C`, mean `19.20°C`, tertiles `T1 = 18.61°C`, `T2 = 20.77°C`).
- **Annual Precipitation (BIO12):** `638.1` to `2,774.0 mm/yr` (median `1,075.4 mm/yr`, mean `1,221.9 mm/yr`, tertiles `P1 = 998.2 mm/yr`, `P2 = 1212.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `924 m` to `4,479 m` (median `1,592 m`, mean `1,691 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.96%` (6,562.5 km²).
- **Empirical Lapse Rate:** `-5.89°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.989` for BIO1 vs elevation, `r = 0.789` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 88.30 | 0.35% | 18.35 | 970.4 | 1,795.4 |
| 21 | Moderate & Dry | `#F2B980` | 2,526.86 | 10.00% | 20.03 | 952.7 | 1,555.5 |
| 31 | Hot & Dry | `#D95F02` | 5,811.35 | 22.99% | 21.47 | 913.7 | 1,367.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,775.70 | 7.02% | 17.93 | 1,141.2 | 1,860.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,570.55 | 18.08% | 19.74 | 1,076.9 | 1,605.4 |
| 32 | Hot & Moderate | `#994D32` | 2,080.26 | 8.23% | 21.23 | 1,062.0 | 1,422.7 |
| 13 | Cool & Wet | `#1C6BA0` | 6,562.53 | 25.96% | 15.97 | 1,701.5 | 2,159.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,329.10 | 5.26% | 19.57 | 1,532.4 | 1,628.2 |
| 33 | Hot & Wet | `#2E1E36` | 534.91 | 2.12% | 20.96 | 1,355.1 | 1,460.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.47 | 638.2 | 924 | -2.740 | 29.038 |
| Coldest pixel | 4.53 | 2,446.8 | 4,367 | -1.507 | 29.453 |
| Wettest pixel | 16.15 | 2,774.0 | 2,119 | -1.604 | 29.346 |
| Driest pixel | 24.37 | 638.1 | 924 | -2.743 | 29.040 |
| Highest pixel | 4.56 | 2,456.1 | 4,480 | -1.506 | 29.450 |
| Lowest pixel | 24.41 | 638.1 | 924 | -2.742 | 29.039 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kigali | -1.952 | 30.059 | 1,542 | 20.21 | 1,084.2 | 22 (Moderate & Moderate) |
| Nyanza | -2.350 | 29.740 | 1,768 | 18.48 | 983.4 | 11 (Cool & Dry) |
| Gitarama | -2.070 | 29.760 | 1,824 | 18.09 | 1,176.8 | 12 (Cool & Moderate) |
| Ruhengeri | -1.500 | 29.630 | 1,855 | 17.71 | 1,431.0 | 13 (Cool & Wet) |
| Gisenyi | -1.685 | 29.263 | 1,534 | 19.91 | 2,047.7 | 23 (Moderate & Wet) |
| Butare | -2.590 | 29.730 | 1,676 | 19.02 | 1,047.2 | 22 (Moderate & Moderate) |
| Byumba | -1.580 | 30.060 | 2,162 | 15.78 | 1,328.7 | 13 (Cool & Wet) |
| Kibuye | -2.050 | 29.350 | 1,486 | 20.77 | 1,316.3 | 33 (Hot & Wet) |
| Kibungo | -2.167 | 30.533 | 1,461 | 20.60 | 1,042.2 | 22 (Moderate & Moderate) |
| Cyangugu | -2.480 | 28.900 | 1,490 | 20.64 | 1,080.8 | 22 (Moderate & Moderate) |
| Gikongoro | -2.483 | 29.567 | 1,834 | 18.01 | 1,198.0 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
