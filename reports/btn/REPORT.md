# Bhutan (BTN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 38,762 km² (2,078,924 grid pixels; `51,720` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (27.4°N, 90.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bhutan Thermo-Pluviometric Map](../../outputs_web/btn/map_4x5.jpg)

![Bhutan Climate-Topography Summary](../../outputs_web/btn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-17.08°C` to `24.55°C` (median `9.25°C`, mean `8.93°C`, tertiles `T1 = 5.42°C`, `T2 = 13.09°C`).
- **Annual Precipitation (BIO12):** `462.6` to `5,099.2 mm/yr` (median `2,325.4 mm/yr`, mean `2,316.8 mm/yr`, tertiles `P1 = 1786.7 mm/yr`, `P2 = 2766.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `93 m` to `7,473 m` (median `2,719 m`, mean `2,747 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `20.23%` (7,839.9 km²).
- **Empirical Lapse Rate:** `-5.63°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.996` for BIO1 vs elevation, `r = -0.568` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 7,839.85 | 20.23% | -1.45 | 1,171.1 | 4,530.3 |
| 21 | Moderate & Dry | `#F2B980` | 3,710.49 | 9.57% | 9.05 | 1,329.8 | 2,783.4 |
| 31 | Hot & Dry | `#D95F02` | 1,370.31 | 3.54% | 16.10 | 1,427.6 | 1,532.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 3,656.55 | 9.43% | 1.36 | 2,193.2 | 4,053.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,861.85 | 12.54% | 9.10 | 2,323.4 | 2,733.3 |
| 32 | Hot & Moderate | `#994D32` | 4,402.24 | 11.36% | 17.68 | 2,381.6 | 1,205.5 |
| 13 | Cool & Wet | `#1C6BA0` | 1,424.25 | 3.67% | 2.93 | 3,069.7 | 3,813.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,348.30 | 11.22% | 9.64 | 3,321.7 | 2,628.3 |
| 33 | Hot & Wet | `#2E1E36` | 7,148.10 | 18.44% | 18.02 | 3,513.6 | 1,155.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.55 | 3,240.0 | 119 | 26.704 | 89.769 |
| Coldest pixel | -17.08 | 1,522.1 | 7,356 | 28.061 | 90.446 |
| Wettest pixel | 13.93 | 5,099.2 | 1,719 | 27.136 | 88.779 |
| Driest pixel | 5.13 | 462.6 | 3,233 | 27.658 | 89.263 |
| Highest pixel | -16.21 | 1,529.1 | 7,473 | 28.047 | 90.454 |
| Lowest pixel | 23.79 | 2,701.3 | 93 | 26.791 | 90.965 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Thimphu | 27.473 | 89.639 | 2,317 | 11.88 | 891.1 | 21 (Moderate & Dry) |
| Paro | 27.429 | 89.417 | 2,266 | 12.13 | 680.0 | 21 (Moderate & Dry) |
| Punakha | 27.584 | 89.864 | 1,227 | 17.72 | 1,006.5 | 31 (Hot & Dry) |
| Wangdue Prodrang | 27.433 | 89.917 | 1,715 | 15.74 | 1,196.9 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
