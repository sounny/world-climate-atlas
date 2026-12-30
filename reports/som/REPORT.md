# Somalia (SOM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 633,531 km² (1,674,794 grid pixels; `750,717` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (6.1°N, 45.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Somalia Thermo-Pluviometric Map](../../outputs_web/som/map_4x5.jpg)

![Somalia Climate-Topography Summary](../../outputs_web/som/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `15.18°C` to `29.95°C` (median `26.85°C`, mean `26.37°C`, tertiles `T1 = 26.04°C`, `T2 = 27.45°C`).
- **Annual Precipitation (BIO12):** `78.2` to `898.0 mm/yr` (median `289.0 mm/yr`, mean `322.6 mm/yr`, tertiles `P1 = 207.0 mm/yr`, `P2 = 394.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `2,381 m` (median `303 m`, mean `420 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `18.64%` (118,105.4 km²).
- **Empirical Lapse Rate:** `-5.69°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.912` for BIO1 vs elevation, `r = -0.345` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 118,105.38 | 18.64% | 24.55 | 163.4 | 766.5 |
| 21 | Moderate & Dry | `#F2B980` | 58,022.65 | 9.16% | 26.67 | 159.7 | 373.4 |
| 31 | Hot & Dry | `#D95F02` | 35,048.95 | 5.53% | 27.83 | 176.8 | 181.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 57,779.80 | 9.12% | 23.64 | 258.9 | 935.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 53,064.99 | 8.38% | 26.84 | 314.3 | 285.7 |
| 32 | Hot & Moderate | `#994D32` | 100,331.81 | 15.84% | 28.18 | 302.6 | 202.8 |
| 13 | Cool & Wet | `#1C6BA0` | 35,291.80 | 5.57% | 23.71 | 511.3 | 850.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 83,977.15 | 13.26% | 26.82 | 531.3 | 195.9 |
| 33 | Hot & Wet | `#2E1E36` | 91,908.03 | 14.51% | 28.02 | 489.5 | 122.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.95 | 294.1 | 168 | 4.160 | 42.221 |
| Coldest pixel | 15.18 | 573.1 | 2,361 | 10.722 | 47.276 |
| Wettest pixel | 26.95 | 898.0 | 22 | -1.548 | 41.547 |
| Driest pixel | 26.95 | 78.2 | 360 | 10.406 | 49.936 |
| Highest pixel | 15.45 | 627.8 | 2,382 | 10.734 | 47.242 |
| Lowest pixel | 27.55 | 602.4 | -0 | 0.039 | 42.429 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Mogadishu | 2.069 | 45.365 | 49 | 26.25 | 561.6 | 23 (Moderate & Wet) |
| Hargeisa | 9.560 | 44.065 | 1,260 | 21.86 | 344.0 | 12 (Cool & Moderate) |
| Berbera | 10.435 | 45.016 | 17 | 28.85 | 197.0 | 31 (Hot & Dry) |
| Kismaayo | -0.357 | 42.518 | 40 | 26.95 | 627.3 | 23 (Moderate & Wet) |
| Jamaame | 0.072 | 42.751 | 13 | 26.75 | 644.9 | 23 (Moderate & Wet) |
| Ceerigaabo | 10.583 | 47.333 | 1,793 | 18.90 | 450.1 | 13 (Cool & Wet) |
| Baydhabo | 3.120 | 43.650 | 448 | 26.24 | 523.3 | 23 (Moderate & Wet) |
| Jawhar | 2.767 | 45.517 | 103 | 27.05 | 505.3 | 23 (Moderate & Wet) |
| Burco | 9.520 | 45.540 | 1,036 | 23.55 | 184.2 | 11 (Cool & Dry) |
| Boorama | 9.940 | 43.180 | 1,460 | 20.88 | 501.3 | 13 (Cool & Wet) |
| Beledweyne | 4.740 | 45.200 | 185 | 28.65 | 264.5 | 32 (Hot & Moderate) |
| Gaalkacyo | 6.770 | 47.430 | 289 | 27.45 | 193.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
