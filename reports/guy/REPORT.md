# Guyana (GUY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 209,754 km² (1,908,968 grid pixels; `248,772` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (4.8°N, 59.0°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Guyana Thermo-Pluviometric Map](../../outputs_web/guy/map_4x5.jpg)

![Guyana Climate-Topography Summary](../../outputs_web/guy/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.44°C` to `28.05°C` (median `25.33°C`, mean `25.09°C`, tertiles `T1 = 25.10°C`, `T2 = 25.59°C`).
- **Annual Precipitation (BIO12):** `839.4` to `3,987.4 mm/yr` (median `2,313.9 mm/yr`, mean `2,269.9 mm/yr`, tertiles `P1 = 2113.3 mm/yr`, `P2 = 2451.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-9 m` to `2,311 m` (median `132 m`, mean `215 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `23.98%` (50,303.7 km²).
- **Empirical Lapse Rate:** `-5.70°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.883` for BIO1 vs elevation, `r = 0.102` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 11,122.08 | 5.30% | 23.69 | 1,727.5 | 540.0 |
| 21 | Moderate & Dry | `#F2B980` | 8,492.15 | 4.05% | 25.31 | 1,933.2 | 240.0 |
| 31 | Hot & Dry | `#D95F02` | 50,303.74 | 23.98% | 26.15 | 1,783.7 | 103.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 20,534.68 | 9.79% | 24.07 | 2,317.1 | 358.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 33,924.32 | 16.17% | 25.35 | 2,317.4 | 184.9 |
| 32 | Hot & Moderate | `#994D32` | 15,458.86 | 7.37% | 25.78 | 2,246.2 | 94.3 |
| 13 | Cool & Wet | `#1C6BA0` | 38,261.21 | 18.24% | 23.85 | 2,778.7 | 350.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 27,501.17 | 13.11% | 25.31 | 2,635.3 | 116.1 |
| 33 | Hot & Wet | `#2E1E36` | 4,155.59 | 1.98% | 25.76 | 2,657.7 | 22.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.05 | 1,105.0 | 81 | 3.614 | -59.815 |
| Coldest pixel | 12.44 | 2,879.3 | 2,308 | 5.210 | -60.744 |
| Wettest pixel | 22.02 | 3,987.4 | 652 | 5.330 | -59.386 |
| Driest pixel | 26.82 | 839.4 | 196 | 4.262 | -59.687 |
| Highest pixel | 12.51 | 2,902.1 | 2,311 | 5.213 | -60.747 |
| Lowest pixel | 25.61 | 2,334.7 | -9 | 5.929 | -58.276 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Georgetown | 6.802 | -58.167 | 4 | 26.15 | 2,203.5 | 32 (Hot & Moderate) |
| New Amsterdam | 6.250 | -57.530 | 0 | 26.15 | 1,879.3 | 31 (Hot & Dry) |
| Linden | 5.990 | -58.270 | 18 | 25.65 | 2,210.0 | 32 (Hot & Moderate) |
| Corriverton | 5.900 | -57.170 | 1 | 26.05 | 1,731.4 | 31 (Hot & Dry) |
| Anna Regina | 7.270 | -58.500 | 1 | 26.35 | 2,090.0 | 31 (Hot & Dry) |
| Mabaruma | 8.200 | -59.780 | 28 | 25.65 | 2,685.0 | 33 (Hot & Wet) |
| Kumaka | 3.900 | -58.380 | 89 | 26.01 | 1,881.5 | 31 (Hot & Dry) |
| Lethem | 3.390 | -59.800 | 87 | 27.50 | 1,599.4 | 31 (Hot & Dry) |
| Ituni | 5.430 | -58.250 | 74 | 25.50 | 2,413.1 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
