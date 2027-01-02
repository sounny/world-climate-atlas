# Falkland Islands (FLK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 12,399 km² (1,077,909 grid pixels; `27,882` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (51.7°S, 59.4°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Falkland Islands Thermo-Pluviometric Map](../../outputs_web/flk/map_4x5.jpg)

![Falkland Islands Climate-Topography Summary](../../outputs_web/flk/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.37°C` to `7.55°C` (median `6.64°C`, mean `6.49°C`, tertiles `T1 = 6.49°C`, `T2 = 6.75°C`).
- **Annual Precipitation (BIO12):** `494.9` to `1,026.4 mm/yr` (median `623.8 mm/yr`, mean `638.6 mm/yr`, tertiles `P1 = 600.3 mm/yr`, `P2 = 652.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `700 m` (median `42 m`, mean `74 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.14%` (2,744.9 km²).
- **Empirical Lapse Rate:** `-4.75°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.946` for BIO1 vs elevation, `r = 0.751` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 270.60 | 2.18% | 6.38 | 578.3 | 74.0 |
| 21 | Moderate & Dry | `#F2B980` | 1,522.61 | 12.28% | 6.64 | 575.2 | 38.3 |
| 31 | Hot & Dry | `#D95F02` | 2,339.78 | 18.87% | 6.87 | 569.7 | 19.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,117.46 | 9.01% | 6.32 | 629.6 | 94.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,694.90 | 13.67% | 6.62 | 623.1 | 44.9 |
| 32 | Hot & Moderate | `#994D32` | 1,320.66 | 10.65% | 6.86 | 621.6 | 22.7 |
| 13 | Cool & Wet | `#1C6BA0` | 2,744.95 | 22.14% | 5.82 | 738.8 | 192.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 915.49 | 7.38% | 6.61 | 683.1 | 46.5 |
| 33 | Hot & Wet | `#2E1E36` | 472.57 | 3.81% | 6.82 | 675.6 | 18.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 7.55 | 494.9 | 0 | -50.996 | -61.459 |
| Coldest pixel | 3.37 | 895.7 | 656 | -51.697 | -58.830 |
| Wettest pixel | 3.97 | 1,026.4 | 572 | -51.696 | -59.680 |
| Driest pixel | 7.55 | 494.9 | 0 | -50.996 | -61.459 |
| Highest pixel | 3.69 | 870.3 | 700 | -51.692 | -58.834 |
| Lowest pixel | 7.55 | 494.9 | 0 | -50.996 | -61.459 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Stanley | -51.700 | -57.850 | 39 | 6.65 | 718.8 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
