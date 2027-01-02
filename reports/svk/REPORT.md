# Slovakia (SVK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 49,100 km² (1,664,328 grid pixels; `87,647` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (48.7°N, 19.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Slovakia Thermo-Pluviometric Map](../../outputs_web/svk/map_4x5.jpg)

![Slovakia Climate-Topography Summary](../../outputs_web/svk/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-3.28°C` to `11.15°C` (median `8.38°C`, mean `8.21°C`, tertiles `T1 = 7.42°C`, `T2 = 9.42°C`).
- **Annual Precipitation (BIO12):** `528.2` to `2,355.4 mm/yr` (median `716.9 mm/yr`, mean `774.1 mm/yr`, tertiles `P1 = 652.4 mm/yr`, `P2 = 805.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `95 m` to `2,563 m` (median `388 m`, mean `457 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `28.35%` (13,920.3 km²).
- **Empty Matrix Cells (`0.00%`):** 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-5.64°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.978` for BIO1 vs elevation, `r = 0.852` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 83.08 | 0.17% | 7.18 | 638.6 | 574.5 |
| 21 | Moderate & Dry | `#F2B980` | 2,363.10 | 4.81% | 8.82 | 629.2 | 325.5 |
| 31 | Hot & Dry | `#D95F02` | 13,920.33 | 28.35% | 10.42 | 596.1 | 161.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,910.67 | 5.93% | 6.76 | 749.5 | 678.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 11,009.67 | 22.42% | 8.46 | 722.9 | 386.1 |
| 32 | Hot & Moderate | `#994D32` | 2,446.17 | 4.98% | 9.83 | 677.6 | 180.3 |
| 13 | Cool & Wet | `#1C6BA0` | 13,372.76 | 27.24% | 5.68 | 1,029.7 | 846.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,993.74 | 6.10% | 7.87 | 869.0 | 458.9 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.15 | 559.0 | 113 | 48.121 | 17.930 |
| Coldest pixel | -3.28 | 2,252.9 | 2,459 | 49.196 | 20.212 |
| Wettest pixel | -2.01 | 2,355.4 | 2,263 | 49.188 | 20.054 |
| Driest pixel | 10.75 | 528.2 | 106 | 47.771 | 18.596 |
| Highest pixel | -3.06 | 2,301.2 | 2,563 | 49.164 | 20.134 |
| Lowest pixel | 10.65 | 605.9 | 95 | 48.357 | 21.767 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bratislava | 48.150 | 17.117 | 146 | 10.63 | 630.0 | 31 (Hot & Dry) |
| Košice | 48.730 | 21.250 | 216 | 9.24 | 688.7 | 22 (Moderate & Moderate) |
| Prešov | 49.000 | 21.239 | 261 | 8.85 | 606.9 | 21 (Moderate & Dry) |
| Žilina | 49.220 | 18.749 | 341 | 8.43 | 776.7 | 22 (Moderate & Moderate) |
| Banská Bystrica | 48.733 | 19.150 | 344 | 8.28 | 701.0 | 22 (Moderate & Moderate) |
| Trnava | 48.367 | 17.600 | 154 | 10.65 | 580.3 | 31 (Hot & Dry) |
| Zvolen | 48.584 | 19.133 | 324 | 8.72 | 698.5 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
