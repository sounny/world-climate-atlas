# Croatia (HRV) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 57,088 km² (1,583,484 grid pixels; `99,221` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (45.0°N, 16.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Croatia Thermo-Pluviometric Map](../../outputs_web/hrv/map_4x5.jpg)

![Croatia Climate-Topography Summary](../../outputs_web/hrv/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.00°C` to `17.05°C` (median `11.65°C`, mean `11.70°C`, tertiles `T1 = 11.26°C`, `T2 = 12.05°C`).
- **Annual Precipitation (BIO12):** `421.3` to `2,701.9 mm/yr` (median `1,051.9 mm/yr`, mean `1,161.9 mm/yr`, tertiles `P1 = 916.2 mm/yr`, `P2 = 1246.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `1,860 m` (median `190 m`, mean `314 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `20.89%` (11,924.3 km²).
- **Empirical Lapse Rate:** `-5.17°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.744` for BIO1 vs elevation, `r = 0.765` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,812.42 | 3.17% | 11.14 | 857.7 | 194.2 |
| 21 | Moderate & Dry | `#F2B980` | 11,642.01 | 20.39% | 11.68 | 794.0 | 123.8 |
| 31 | Hot & Dry | `#D95F02` | 5,574.93 | 9.77% | 12.84 | 816.4 | 89.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 5,292.61 | 9.27% | 10.56 | 1,050.8 | 347.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 5,994.79 | 10.50% | 11.62 | 1,030.6 | 177.1 |
| 32 | Hot & Moderate | `#994D32` | 7,741.92 | 13.56% | 14.33 | 1,095.5 | 192.0 |
| 13 | Cool & Wet | `#1C6BA0` | 11,924.34 | 20.89% | 9.19 | 1,692.4 | 763.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,307.97 | 2.29% | 11.60 | 1,486.7 | 482.0 |
| 33 | Hot & Wet | `#2E1E36` | 5,797.08 | 10.15% | 13.64 | 1,489.4 | 258.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 17.05 | 430.3 | 0 | 42.403 | 16.260 |
| Coldest pixel | 4.00 | 1,656.7 | 1,856 | 43.946 | 16.595 |
| Wettest pixel | 10.07 | 2,701.9 | 1,017 | 42.572 | 18.362 |
| Driest pixel | 17.05 | 421.3 | 0 | 42.391 | 16.232 |
| Highest pixel | 4.05 | 1,659.0 | 1,860 | 43.946 | 16.597 |
| Lowest pixel | 14.91 | 1,410.7 | -3 | 44.362 | 15.174 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Zagreb | 45.800 | 16.000 | 116 | 11.85 | 920.0 | 22 (Moderate & Moderate) |
| Split | 43.520 | 16.470 | 43 | 15.66 | 1,060.7 | 32 (Hot & Moderate) |
| Rijeka | 45.330 | 14.450 | 28 | 13.34 | 1,591.3 | 33 (Hot & Wet) |
| Slavonski Brod | 45.160 | 18.016 | 94 | 12.05 | 774.3 | 31 (Hot & Dry) |
| Osijek | 45.550 | 18.680 | 92 | 11.85 | 711.6 | 21 (Moderate & Dry) |
| Zadar | 44.120 | 15.262 | 58 | 15.20 | 937.9 | 32 (Hot & Moderate) |
| Pula | 44.869 | 13.848 | 10 | 15.40 | 897.8 | 31 (Hot & Dry) |
| Karlovac | 45.487 | 15.548 | 114 | 11.85 | 1,120.8 | 22 (Moderate & Moderate) |
| Šibenik | 43.727 | 15.906 | 41 | 15.60 | 977.3 | 32 (Hot & Moderate) |
| Dubrovnik | 42.661 | 18.091 | 80 | 15.72 | 1,661.0 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
