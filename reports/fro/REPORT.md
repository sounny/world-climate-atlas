# Faroe Islands (FRO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 1,439 km² (699,558 grid pixels; `4,447` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (62.1°N, 6.9°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Faroe Islands Thermo-Pluviometric Map](../../outputs_web/fro/map_4x5.jpg)

![Faroe Islands Climate-Topography Summary](../../outputs_web/fro/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.28°C` to `7.55°C` (median `6.07°C`, mean `5.96°C`, tertiles `T1 = 5.61°C`, `T2 = 6.46°C`).
- **Annual Precipitation (BIO12):** `1237.1` to `3,905.8 mm/yr` (median `2,544.7 mm/yr`, mean `2,509.6 mm/yr`, tertiles `P1 = 2311.8 mm/yr`, `P2 = 2817.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-11 m` to `851 m` (median `222 m`, mean `235 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.60%` (325.3 km²).
- **Empirical Lapse Rate:** `-3.19°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.734` for BIO1 vs elevation, `r = 0.468` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 25.37 | 1.76% | 5.44 | 1,966.1 | 307.0 |
| 21 | Moderate & Dry | `#F2B980` | 173.82 | 12.08% | 6.11 | 1,898.8 | 212.0 |
| 31 | Hot & Dry | `#D95F02` | 280.49 | 19.49% | 6.90 | 1,799.0 | 112.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 129.03 | 8.97% | 5.18 | 2,592.3 | 327.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 200.45 | 13.93% | 6.05 | 2,548.2 | 207.7 |
| 32 | Hot & Moderate | `#994D32` | 150.20 | 10.44% | 6.78 | 2,533.3 | 117.1 |
| 13 | Cool & Wet | `#1C6BA0` | 325.29 | 22.60% | 4.87 | 3,189.0 | 399.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 105.40 | 7.32% | 6.00 | 3,022.3 | 239.8 |
| 33 | Hot & Wet | `#2E1E36` | 48.99 | 3.40% | 6.78 | 2,964.9 | 102.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 7.55 | 1,431.1 | 10 | 61.491 | -6.729 |
| Coldest pixel | 3.28 | 3,599.3 | 752 | 62.288 | -6.638 |
| Wettest pixel | 3.47 | 3,905.8 | 518 | 62.304 | -6.996 |
| Driest pixel | 7.33 | 1,237.1 | 0 | 61.632 | -6.697 |
| Highest pixel | 3.87 | 3,567.1 | 851 | 62.297 | -7.014 |
| Lowest pixel | 7.09 | 2,373.2 | -11 | 62.347 | -6.332 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tórshavn | 62.030 | -6.820 | 268 | 5.60 | 2,407.0 | 12 (Cool & Moderate) |
| Klaksvík | 62.237 | -6.539 | 264 | 5.62 | 3,186.0 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
