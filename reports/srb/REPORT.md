# Serbia (SRB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 78,232 km² (2,427,452 grid pixels; `128,633` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (44.2°N, 20.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Serbia Thermo-Pluviometric Map](../../outputs_web/srb/map_4x5.jpg)

![Serbia Climate-Topography Summary](../../outputs_web/srb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.88°C` to `13.04°C` (median `11.54°C`, mean `10.77°C`, tertiles `T1 = 10.49°C`, `T2 = 11.94°C`).
- **Annual Precipitation (BIO12):** `480.3` to `1,505.1 mm/yr` (median `707.2 mm/yr`, mean `758.1 mm/yr`, tertiles `P1 = 661.9 mm/yr`, `P2 = 785.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-5 m` to `2,118 m` (median `277 m`, mean `415 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.86%` (20,228.5 km²).
- **Empirical Lapse Rate:** `-5.15°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.964` for BIO1 vs elevation, `r = 0.750` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 580.20 | 0.74% | 9.98 | 635.4 | 678.2 |
| 21 | Moderate & Dry | `#F2B980` | 11,346.78 | 14.50% | 11.58 | 618.6 | 181.4 |
| 31 | Hot & Dry | `#D95F02` | 14,150.51 | 18.09% | 12.25 | 625.9 | 122.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 5,268.80 | 6.73% | 9.51 | 734.6 | 704.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 9,795.76 | 12.52% | 11.32 | 716.3 | 318.0 |
| 32 | Hot & Moderate | `#994D32` | 11,012.90 | 14.08% | 12.29 | 699.6 | 122.4 |
| 13 | Cool & Wet | `#1C6BA0` | 20,228.49 | 25.86% | 8.37 | 960.2 | 898.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,934.91 | 6.31% | 11.15 | 870.1 | 366.2 |
| 33 | Hot & Wet | `#2E1E36` | 914.09 | 1.17% | 12.16 | 824.6 | 155.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 13.05 | 502.5 | 394 | 42.229 | 21.695 |
| Coldest pixel | 1.88 | 1,501.0 | 2,118 | 42.832 | 20.363 |
| Wettest pixel | 1.91 | 1,505.1 | 2,066 | 42.830 | 20.354 |
| Driest pixel | 12.35 | 480.3 | 398 | 42.455 | 21.762 |
| Highest pixel | 1.88 | 1,501.0 | 2,118 | 42.832 | 20.363 |
| Lowest pixel | 12.45 | 628.4 | -5 | 44.732 | 21.242 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Belgrade | 44.821 | 20.466 | 86 | 12.50 | 689.3 | 32 (Hot & Moderate) |
| Niš | 43.330 | 21.900 | 202 | 12.63 | 660.2 | 31 (Hot & Dry) |
| Novi Sad | 45.250 | 19.850 | 83 | 12.15 | 619.9 | 31 (Hot & Dry) |
| Kragujevac | 44.020 | 20.920 | 179 | 11.96 | 641.6 | 31 (Hot & Dry) |
| Čačak | 43.890 | 20.330 | 244 | 11.75 | 689.8 | 22 (Moderate & Moderate) |
| Subotica | 46.070 | 19.680 | 111 | 11.45 | 612.7 | 21 (Moderate & Dry) |
| Zrenjanin | 45.379 | 20.399 | 83 | 12.05 | 618.2 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
