# Suriname (SUR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 146,427 km² (4,115,753 grid pixels; `173,154` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (4.1°N, 55.9°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Suriname Thermo-Pluviometric Map](../../outputs_web/sur/map_4x5.jpg)

![Suriname Climate-Topography Summary](../../outputs_web/sur/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.18°C` to `26.65°C` (median `25.88°C`, mean `25.79°C`, tertiles `T1 = 25.75°C`, `T2 = 26.05°C`).
- **Annual Precipitation (BIO12):** `1457.5` to `2,959.1 mm/yr` (median `2,120.7 mm/yr`, mean `2,108.7 mm/yr`, tertiles `P1 = 1967.7 mm/yr`, `P2 = 2251.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-62 m` to `1,204 m` (median `138 m`, mean `156 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `13.72%` (20,095.8 km²).
- **Empirical Lapse Rate:** `-4.72°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.895` for BIO1 vs elevation, `r = 0.213` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 13,922.76 | 9.51% | 25.36 | 1,829.9 | 258.6 |
| 21 | Moderate & Dry | `#F2B980` | 20,095.79 | 13.72% | 25.89 | 1,778.8 | 104.1 |
| 31 | Hot & Dry | `#D95F02` | 14,790.35 | 10.10% | 26.19 | 1,791.7 | 31.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 18,475.32 | 12.62% | 25.32 | 2,109.1 | 285.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 10,468.47 | 7.15% | 25.86 | 2,122.7 | 158.0 |
| 32 | Hot & Moderate | `#994D32` | 19,865.14 | 13.57% | 26.24 | 2,121.2 | 60.7 |
| 13 | Cool & Wet | `#1C6BA0` | 14,607.52 | 9.98% | 25.06 | 2,444.4 | 314.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 19,923.03 | 13.61% | 25.89 | 2,421.4 | 142.0 |
| 33 | Hot & Wet | `#2E1E36` | 14,278.39 | 9.75% | 26.19 | 2,364.9 | 80.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.65 | 2,308.1 | 45 | 4.654 | -55.120 |
| Coldest pixel | 20.18 | 2,187.4 | 1,105 | 3.689 | -56.537 |
| Wettest pixel | 24.42 | 2,959.1 | 390 | 4.271 | -54.672 |
| Driest pixel | 25.94 | 1,457.5 | 142 | 4.047 | -56.862 |
| Highest pixel | 20.67 | 2,196.1 | 1,204 | 3.684 | -56.535 |
| Lowest pixel | 26.28 | 1,921.7 | -62 | 5.082 | -55.232 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Paramaribo | 5.835 | -55.167 | 4 | 26.25 | 2,150.1 | 32 (Hot & Moderate) |
| Cottica | 3.850 | -54.233 | 105 | 26.17 | 2,103.0 | 32 (Hot & Moderate) |
| Nieuw Nickerie | 5.950 | -56.990 | 11 | 26.15 | 1,675.5 | 31 (Hot & Dry) |
| Brokopondo | 5.040 | -55.020 | 44 | 26.35 | 2,151.7 | 32 (Hot & Moderate) |
| Moengo | 5.630 | -54.410 | 3 | 26.05 | 2,517.1 | 33 (Hot & Wet) |
| Nieuw Amsterdam | 5.910 | -55.070 | 0 | 26.15 | 2,099.9 | 32 (Hot & Moderate) |
| Brownsweg | 5.020 | -55.170 | 42 | 26.35 | 2,085.0 | 32 (Hot & Moderate) |
| Groningen | 5.797 | -55.481 | 6 | 26.25 | 2,201.6 | 32 (Hot & Moderate) |
| Onverwacht | 5.600 | -55.200 | 10 | 26.25 | 2,332.1 | 33 (Hot & Wet) |
| Totness | 5.890 | -56.320 | 0 | 26.35 | 1,676.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
