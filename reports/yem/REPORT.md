# Yemen (YEM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 452,200 km² (1,441,818 grid pixels; `553,090` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.9°N, 47.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Yemen Thermo-Pluviometric Map](../../outputs_web/yem/map_4x5.jpg)

![Yemen Climate-Topography Summary](../../outputs_web/yem/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.93°C` to `30.55°C` (median `26.18°C`, mean `25.40°C`, tertiles `T1 = 25.04°C`, `T2 = 26.85°C`).
- **Annual Precipitation (BIO12):** `36.6` to `1,624.2 mm/yr` (median `71.2 mm/yr`, mean `156.1 mm/yr`, tertiles `P1 = 55.4 mm/yr`, `P2 = 118.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `3,539 m` (median `876 m`, mean `934 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.02%` (99,555.3 km²).
- **Empirical Lapse Rate:** `-5.47°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.908` for BIO1 vs elevation, `r = 0.394` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,903.46 | 0.86% | 24.41 | 49.1 | 893.3 |
| 21 | Moderate & Dry | `#F2B980` | 52,638.12 | 11.64% | 26.26 | 49.1 | 924.0 |
| 31 | Hot & Dry | `#D95F02` | 94,191.86 | 20.83% | 28.00 | 45.9 | 594.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 47,274.70 | 10.45% | 23.75 | 86.5 | 1,214.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 76,480.43 | 16.91% | 26.03 | 70.4 | 822.2 |
| 32 | Hot & Moderate | `#994D32` | 26,978.31 | 5.97% | 27.69 | 77.1 | 433.9 |
| 13 | Cool & Wet | `#1C6BA0` | 99,555.28 | 22.02% | 20.96 | 371.5 | 1,650.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 17,938.81 | 3.97% | 25.89 | 307.9 | 598.2 |
| 33 | Hot & Wet | `#2E1E36` | 33,239.35 | 7.35% | 28.90 | 283.2 | 214.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.55 | 162.0 | 25 | 15.495 | 42.908 |
| Coldest pixel | 10.93 | 679.7 | 3,540 | 15.278 | 43.972 |
| Wettest pixel | 20.75 | 1,624.2 | 1,510 | 17.000 | 43.257 |
| Driest pixel | 28.85 | 36.6 | 468 | 17.818 | 49.620 |
| Highest pixel | 10.93 | 679.7 | 3,540 | 15.278 | 43.972 |
| Lowest pixel | 29.35 | 113.8 | -0 | 15.914 | 42.830 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Sanaa | 15.357 | 44.205 | 2,251 | 18.15 | 229.1 | 13 (Cool & Wet) |
| Aden | 12.780 | 45.010 | 276 | 26.81 | 83.5 | 22 (Moderate & Moderate) |
| Al Hudaydah | 14.800 | 42.951 | 8 | 30.06 | 114.1 | 32 (Hot & Moderate) |
| Taizz | 13.606 | 44.038 | 1,251 | 22.98 | 560.9 | 13 (Cool & Wet) |
| Al Mukalla | 14.541 | 49.126 | 27 | 27.72 | 107.3 | 32 (Hot & Moderate) |
| Ibb | 13.976 | 44.171 | 1,974 | 18.40 | 905.5 | 13 (Cool & Wet) |
| Hajjah | 15.692 | 43.602 | 1,740 | 19.89 | 963.5 | 13 (Cool & Wet) |
| Dhamar | 14.557 | 44.388 | 2,426 | 16.75 | 650.9 | 13 (Cool & Wet) |
| Zabīd | 14.195 | 43.316 | 104 | 29.85 | 247.2 | 33 (Hot & Wet) |
| Sadah | 16.940 | 43.850 | 1,937 | 20.35 | 247.5 | 13 (Cool & Wet) |
| Saywun | 15.943 | 48.787 | 651 | 28.40 | 50.2 | 31 (Hot & Dry) |
| Lahij | 13.058 | 44.884 | 132 | 28.54 | 129.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
