# Afghanistan (AFG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 643,830 km² (2,310,042 grid pixels; `907,732` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (33.8°N, 66.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Afghanistan Thermo-Pluviometric Map](../../outputs_web/afg/map_4x5.jpg)

![Afghanistan Climate-Topography Summary](../../outputs_web/afg/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-26.82°C` to `24.65°C` (median `13.68°C`, mean `12.12°C`, tertiles `T1 = 8.72°C`, `T2 = 17.74°C`).
- **Annual Precipitation (BIO12):** `38.4` to `2,893.3 mm/yr` (median `384.9 mm/yr`, mean `446.4 mm/yr`, tertiles `P1 = 262.0 mm/yr`, `P2 = 533.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `253 m` to `7,295 m` (median `1,580 m`, mean `1,801 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `29.42%` (189,409.5 km²).
- **Empirical Lapse Rate:** `-7.66°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.946` for BIO1 vs elevation, `r = 0.757` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,764.52 | 0.43% | -7.07 | 210.0 | 4,019.7 |
| 21 | Moderate & Dry | `#F2B980` | 22,436.10 | 3.48% | 16.50 | 226.0 | 854.6 |
| 31 | Hot & Dry | `#D95F02` | 189,409.49 | 29.42% | 21.31 | 130.8 | 777.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 39,446.85 | 6.13% | 2.04 | 450.4 | 2,889.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 153,207.93 | 23.80% | 13.67 | 385.5 | 1,518.4 |
| 32 | Hot & Moderate | `#994D32` | 21,955.33 | 3.41% | 19.06 | 318.8 | 1,120.5 |
| 13 | Cool & Wet | `#1C6BA0` | 172,398.74 | 26.78% | 1.82 | 835.1 | 3,089.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 38,966.08 | 6.05% | 11.48 | 695.3 | 1,931.9 |
| 33 | Hot & Wet | `#2E1E36` | 3,245.29 | 0.50% | 19.77 | 642.7 | 905.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.65 | 45.6 | 452 | 29.693 | 61.588 |
| Coldest pixel | -26.83 | 772.9 | 7,158 | 36.429 | 71.825 |
| Wettest pixel | -5.34 | 2,893.3 | 4,512 | 35.328 | 71.188 |
| Driest pixel | 24.15 | 38.4 | 465 | 29.866 | 62.477 |
| Highest pixel | -26.49 | 779.5 | 7,295 | 36.433 | 71.832 |
| Lowest pixel | 19.05 | 191.3 | 253 | 37.399 | 65.712 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kabul | 34.519 | 69.181 | 1,802 | 12.05 | 337.1 | 22 (Moderate & Moderate) |
| Kandahar | 31.610 | 65.695 | 1,001 | 20.41 | 224.8 | 31 (Hot & Dry) |
| Jalalabad | 34.441 | 70.436 | 572 | 22.81 | 389.8 | 32 (Hot & Moderate) |
| Herat | 34.330 | 62.170 | 918 | 16.95 | 321.1 | 22 (Moderate & Moderate) |
| Mazar-i-Sharif | 36.700 | 67.100 | 371 | 17.82 | 223.3 | 31 (Hot & Dry) |
| Kondoz | 36.728 | 68.873 | 406 | 17.96 | 290.7 | 32 (Hot & Moderate) |
| Baghlan | 36.139 | 68.699 | 531 | 16.85 | 389.8 | 22 (Moderate & Moderate) |
| Lashkar Gah | 31.583 | 64.360 | 782 | 21.95 | 150.8 | 31 (Hot & Dry) |
| Meymaneh | 35.930 | 64.770 | 844 | 14.05 | 402.1 | 22 (Moderate & Moderate) |
| Balkh | 36.750 | 66.900 | 349 | 16.80 | 209.5 | 21 (Moderate & Dry) |
| Ghazni | 33.563 | 68.418 | 2,191 | 9.69 | 393.6 | 22 (Moderate & Moderate) |
| Gardiz | 33.600 | 69.215 | 2,306 | 10.08 | 631.1 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
