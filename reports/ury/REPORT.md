# Uruguay (URY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 177,612 km² (3,635,667 grid pixels; `247,910` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (32.8°S, 56.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Uruguay Thermo-Pluviometric Map](../../outputs_web/ury/map_4x5.jpg)

![Uruguay Climate-Topography Summary](../../outputs_web/ury/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `14.37°C` to `19.75°C` (median `17.45°C`, mean `17.39°C`, tertiles `T1 = 16.95°C`, `T2 = 17.75°C`).
- **Annual Precipitation (BIO12):** `970.5` to `1,707.0 mm/yr` (median `1,292.1 mm/yr`, mean `1,300.9 mm/yr`, tertiles `P1 = 1254.8 mm/yr`, `P2 = 1333.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `490 m` (median `103 m`, mean `109 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `14.82%` (26,314.1 km²).
- **Empirical Lapse Rate:** `-7.17°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.142` for BIO1 vs elevation, `r = 0.312` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 26,314.11 | 14.82% | 16.47 | 1,201.4 | 82.4 |
| 21 | Moderate & Dry | `#F2B980` | 15,930.88 | 8.97% | 17.39 | 1,204.5 | 103.3 |
| 31 | Hot & Dry | `#D95F02` | 16,958.84 | 9.55% | 18.14 | 1,204.6 | 95.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 18,792.77 | 10.58% | 16.45 | 1,290.6 | 122.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 20,081.40 | 11.31% | 17.37 | 1,295.4 | 100.9 |
| 32 | Hot & Moderate | `#994D32` | 20,329.82 | 11.45% | 18.19 | 1,291.8 | 94.3 |
| 13 | Cool & Wet | `#1C6BA0` | 12,762.01 | 7.19% | 16.29 | 1,409.2 | 175.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 21,392.21 | 12.04% | 17.41 | 1,399.2 | 108.5 |
| 33 | Hot & Wet | `#2E1E36` | 25,049.76 | 14.10% | 18.49 | 1,412.6 | 125.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.75 | 1,419.6 | 61 | -30.087 | -57.070 |
| Coldest pixel | 14.37 | 1,498.4 | 470 | -34.380 | -54.672 |
| Wettest pixel | 16.75 | 1,707.0 | 162 | -32.914 | -54.262 |
| Driest pixel | 16.45 | 970.5 | 2 | -34.947 | -55.933 |
| Highest pixel | 14.47 | 1,495.8 | 490 | -34.384 | -54.675 |
| Lowest pixel | 17.95 | 1,191.1 | 0 | -33.090 | -58.224 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Montevideo | -34.905 | -56.187 | 41 | 16.35 | 1,073.6 | 11 (Cool & Dry) |
| Rivera | -30.900 | -55.560 | 202 | 18.19 | 1,468.9 | 33 (Hot & Wet) |
| Punta del Este | -34.970 | -54.950 | 8 | 16.39 | 1,174.7 | 11 (Cool & Dry) |
| Salto | -31.390 | -57.969 | 26 | 18.97 | 1,290.7 | 32 (Hot & Moderate) |
| Paysandú | -32.330 | -58.080 | 35 | 18.24 | 1,215.8 | 31 (Hot & Dry) |
| Melo | -32.359 | -54.180 | 102 | 17.45 | 1,299.0 | 22 (Moderate & Moderate) |
| Maldonado | -34.910 | -54.960 | 35 | 16.32 | 1,208.5 | 11 (Cool & Dry) |
| Tacuarembó | -31.710 | -55.980 | 134 | 17.85 | 1,278.6 | 32 (Hot & Moderate) |
| Mercedes | -33.260 | -58.030 | 32 | 17.65 | 1,231.6 | 21 (Moderate & Dry) |
| Artigas | -30.416 | -56.486 | 127 | 19.18 | 1,366.9 | 33 (Hot & Wet) |
| Minas | -34.370 | -55.230 | 140 | 15.84 | 1,196.0 | 11 (Cool & Dry) |
| San José de Mayo | -34.350 | -56.710 | 34 | 16.71 | 1,244.7 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
