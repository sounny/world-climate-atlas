# United Arab Emirates (ARE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 71,143 km² (1,756,579 grid pixels; `93,462` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (23.9°N, 54.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![United Arab Emirates Thermo-Pluviometric Map](../../outputs_web/are/map_4x5.jpg)

![United Arab Emirates Climate-Topography Summary](../../outputs_web/are/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.66°C` to `28.95°C` (median `27.55°C`, mean `27.54°C`, tertiles `T1 = 27.35°C`, `T2 = 27.70°C`).
- **Annual Precipitation (BIO12):** `49.1` to `249.9 mm/yr` (median `64.6 mm/yr`, mean `78.0 mm/yr`, tertiles `P1 = 61.0 mm/yr`, `P2 = 76.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-11 m` to `1,866 m` (median `110 m`, mean `116 m`).
- **Dominant Bivariate Class:** **Moderate & Wet (Class 23)** covers `17.88%` (12,717.0 km²).
- **Empirical Lapse Rate:** `-4.31°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.384` for BIO1 vs elevation, `r = 0.452` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 5,442.21 | 7.65% | 27.15 | 58.2 | 117.4 |
| 21 | Moderate & Dry | `#F2B980` | 8,684.36 | 12.21% | 27.50 | 55.6 | 104.2 |
| 31 | Hot & Dry | `#D95F02` | 9,587.82 | 13.48% | 28.19 | 56.0 | 115.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 9,783.60 | 13.75% | 27.03 | 63.6 | 53.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 5,787.73 | 8.14% | 27.53 | 67.1 | 65.1 |
| 32 | Hot & Moderate | `#994D32` | 8,143.15 | 11.45% | 27.98 | 67.9 | 105.0 |
| 13 | Cool & Wet | `#1C6BA0` | 5,013.99 | 7.05% | 26.65 | 136.8 | 277.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 12,716.97 | 17.88% | 27.49 | 105.9 | 113.7 |
| 33 | Hot & Wet | `#2E1E36` | 5,983.51 | 8.41% | 27.94 | 102.8 | 164.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.95 | 181.1 | 0 | 26.011 | 56.077 |
| Coldest pixel | 19.66 | 235.3 | 1,834 | 25.955 | 56.179 |
| Wettest pixel | 20.97 | 249.9 | 1,612 | 26.019 | 56.180 |
| Driest pixel | 27.85 | 49.1 | 95 | 22.938 | 52.621 |
| Highest pixel | 19.79 | 233.9 | 1,866 | 25.953 | 56.181 |
| Lowest pixel | 27.75 | 108.6 | -10 | 25.193 | 55.303 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Abu Dhabi | 24.467 | 54.367 | 6 | 27.45 | 70.2 | 22 (Moderate & Moderate) |
| Dubai | 25.215 | 55.287 | 4 | 27.65 | 107.7 | 23 (Moderate & Wet) |
| Sharjah | 25.371 | 55.407 | 7 | 27.36 | 118.3 | 23 (Moderate & Wet) |
| Al Ayn | 24.230 | 55.740 | 275 | 27.95 | 97.4 | 33 (Hot & Wet) |
| Ras al Khaymah | 25.791 | 55.943 | 4 | 28.05 | 145.5 | 33 (Hot & Wet) |
| Al Fujayrah | 25.123 | 56.337 | 18 | 27.95 | 123.6 | 33 (Hot & Wet) |
| Jabal Ali | 24.976 | 55.011 | 3 | 27.35 | 95.3 | 23 (Moderate & Wet) |
| Umm al Qaywayn | 25.565 | 55.553 | 4 | 27.22 | 128.4 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
