# Palestine (PSE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 6,220 km² (1,735,382 grid pixels; `8,931` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (31.9°N, 35.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Palestine Thermo-Pluviometric Map](../../outputs_web/pse/map_4x5.jpg)

![Palestine Climate-Topography Summary](../../outputs_web/pse/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `15.16°C` to `24.85°C` (median `18.90°C`, mean `19.21°C`, tertiles `T1 = 18.14°C`, `T2 = 19.86°C`).
- **Annual Precipitation (BIO12):** `204.1` to `856.0 mm/yr` (median `551.7 mm/yr`, mean `559.0 mm/yr`, tertiles `P1 = 464.8 mm/yr`, `P2 = 640.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-427 m` to `1,019 m` (median `341 m`, mean `316 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `28.94%` (1,800.1 km²).
- **Empirical Lapse Rate:** `-4.64°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.955` for BIO1 vs elevation, `r = 0.515` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 81.79 | 1.32% | 17.60 | 438.7 | 737.6 |
| 21 | Moderate & Dry | `#F2B980` | 191.41 | 3.08% | 19.01 | 437.6 | 512.1 |
| 31 | Hot & Dry | `#D95F02` | 1,800.06 | 28.94% | 21.74 | 400.7 | -82.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 862.03 | 13.86% | 17.29 | 572.8 | 721.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 967.78 | 15.56% | 18.94 | 540.7 | 358.0 |
| 32 | Hot & Moderate | `#994D32` | 243.46 | 3.91% | 20.22 | 510.0 | 83.6 |
| 13 | Cool & Wet | `#1C6BA0` | 1,129.45 | 18.16% | 17.04 | 708.6 | 626.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 914.07 | 14.70% | 18.91 | 738.1 | 281.1 |
| 33 | Hot & Wet | `#2E1E36` | 29.75 | 0.48% | 19.94 | 662.1 | 101.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.85 | 336.3 | -427 | 31.504 | 35.471 |
| Coldest pixel | 15.16 | 690.8 | 1,006 | 31.980 | 35.279 |
| Wettest pixel | 17.75 | 856.0 | 473 | 32.113 | 35.121 |
| Driest pixel | 20.25 | 204.1 | 86 | 31.224 | 34.268 |
| Highest pixel | 15.99 | 595.7 | 1,019 | 31.552 | 35.102 |
| Lowest pixel | 23.73 | 386.6 | -427 | 31.765 | 35.507 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Gaza City | 31.530 | 34.445 | 22 | 20.56 | 424.3 | 31 (Hot & Dry) |
| Al Khalil | 31.541 | 35.096 | 951 | 16.22 | 593.0 | 12 (Cool & Moderate) |
| Nablus | 32.221 | 35.254 | 547 | 17.07 | 692.9 | 13 (Cool & Wet) |
| Ramallah | 31.903 | 35.206 | 862 | 15.89 | 694.0 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
