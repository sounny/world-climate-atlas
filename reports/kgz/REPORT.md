# Kyrgyzstan (KGZ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 197,455 km² (1,401,678 grid pixels; `309,724` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (41.5°N, 74.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Kyrgyzstan Thermo-Pluviometric Map](../../outputs_web/kgz/map_4x5.jpg)

![Kyrgyzstan Climate-Topography Summary](../../outputs_web/kgz/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-29.59°C` to `16.55°C` (median `-0.48°C`, mean `0.18°C`, tertiles `T1 = -3.90°C`, `T2 = 3.50°C`).
- **Annual Precipitation (BIO12):** `210.2` to `2,354.7 mm/yr` (median `639.5 mm/yr`, mean `722.6 mm/yr`, tertiles `P1 = 521.5 mm/yr`, `P2 = 799.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `423 m` to `7,225 m` (median `2,733 m`, mean `2,645 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.09%` (37,701.1 km²).
- **Empirical Lapse Rate:** `-6.34°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.986` for BIO1 vs elevation, `r = 0.403` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 10,849.01 | 5.49% | -6.12 | 429.2 | 3,534.2 |
| 21 | Moderate & Dry | `#F2B980` | 17,268.34 | 8.75% | -0.03 | 418.5 | 2,642.7 |
| 31 | Hot & Dry | `#D95F02` | 37,701.05 | 19.09% | 8.50 | 395.6 | 1,446.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 23,439.17 | 11.87% | -7.19 | 658.7 | 3,748.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 21,914.53 | 11.10% | -0.30 | 653.4 | 2,699.2 |
| 32 | Hot & Moderate | `#994D32` | 20,464.69 | 10.36% | 7.76 | 625.2 | 1,461.4 |
| 13 | Cool & Wet | `#1C6BA0` | 31,530.21 | 15.97% | -7.37 | 1,123.9 | 3,794.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 26,635.53 | 13.49% | -0.68 | 1,132.1 | 2,774.8 |
| 33 | Hot & Wet | `#2E1E36` | 7,652.65 | 3.88% | 6.43 | 1,010.8 | 1,751.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 16.55 | 235.8 | 490 | 40.313 | 71.339 |
| Coldest pixel | -29.59 | 1,007.9 | 7,225 | 42.038 | 80.123 |
| Wettest pixel | -7.90 | 2,354.7 | 4,013 | 41.563 | 73.560 |
| Driest pixel | 4.32 | 210.2 | 1,828 | 41.847 | 79.485 |
| Highest pixel | -29.59 | 1,007.9 | 7,225 | 42.038 | 80.123 |
| Lowest pixel | 15.86 | 220.0 | 423 | 40.219 | 69.988 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bishkek | 42.875 | 74.583 | 756 | 11.10 | 541.4 | 32 (Hot & Moderate) |
| Osh | 40.540 | 72.790 | 969 | 12.23 | 440.3 | 31 (Hot & Dry) |
| Jalal Abad | 40.943 | 73.002 | 785 | 12.70 | 713.4 | 32 (Hot & Moderate) |
| Tokmak | 42.830 | 75.285 | 818 | 10.37 | 514.7 | 31 (Hot & Dry) |
| Kara Balta | 42.831 | 73.886 | 766 | 10.15 | 531.3 | 32 (Hot & Moderate) |
| Karakol | 42.492 | 78.382 | 1,749 | 4.88 | 489.1 | 31 (Hot & Dry) |
| Naryn | 41.426 | 75.991 | 2,055 | 3.67 | 327.4 | 31 (Hot & Dry) |
| Balykchy | 42.456 | 76.185 | 1,622 | 8.01 | 242.4 | 31 (Hot & Dry) |
| Talas | 42.518 | 72.243 | 1,242 | 7.56 | 377.5 | 31 (Hot & Dry) |
| Toktogul | 41.883 | 72.937 | 972 | 10.91 | 503.7 | 31 (Hot & Dry) |
| Tash Komur | 41.342 | 72.231 | 648 | 14.41 | 521.4 | 31 (Hot & Dry) |
| Cholpon Ata | 42.651 | 77.081 | 1,639 | 8.17 | 456.6 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
