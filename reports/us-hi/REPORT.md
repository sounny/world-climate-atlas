# Hawaii (US-HI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 16,731 km² (97,841 grid pixels; `21,958` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (20.2°N, 156.3°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![Hawaii Thermo-Pluviometric Map](../../outputs_web/us-hi/map_4x5.jpg)

![Hawaii Climate-Topography Summary](../../outputs_web/us-hi/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `0.01°C` to `24.64°C` (median `20.27°C`, mean `18.80°C`, tertiles `T1 = 17.68°C`, `T2 = 22.07°C`).
- **Annual Precipitation (BIO12):** `400.7` to `5,007.5 mm/yr` (median `1,587.3 mm/yr`, mean `1,968.3 mm/yr`, tertiles `P1 = 1197.2 mm/yr`, `P2 = 2234.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `4,162 m` (median `617 m`, mean `896 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.39%` (3,244.4 km²).
- **Empirical Lapse Rate:** `-5.59°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.993` for BIO1 vs elevation, `r = 0.029` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 976.93 | 5.84% | 14.82 | 880.2 | 1,661.4 |
| 21 | Moderate & Dry | `#F2B980` | 1,355.70 | 8.10% | 20.51 | 946.2 | 646.1 |
| 31 | Hot & Dry | `#D95F02` | 3,244.41 | 19.39% | 23.38 | 875.2 | 132.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,557.67 | 15.29% | 11.15 | 1,670.0 | 2,288.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,797.23 | 10.74% | 20.11 | 1,627.2 | 699.2 |
| 32 | Hot & Moderate | `#994D32` | 1,221.98 | 7.30% | 23.01 | 1,542.5 | 167.1 |
| 13 | Cool & Wet | `#1C6BA0` | 2,042.44 | 12.21% | 14.66 | 3,126.0 | 1,583.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,423.95 | 14.49% | 19.97 | 3,648.3 | 578.0 |
| 33 | Hot & Wet | `#2E1E36` | 1,110.66 | 6.64% | 22.70 | 3,278.4 | 98.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.64 | 916.7 | 2 | 20.795 | -156.505 |
| Coldest pixel | 0.01 | 2,006.1 | 4,162 | 19.822 | -155.470 |
| Wettest pixel | 19.61 | 5,007.5 | 576 | 19.831 | -155.162 |
| Driest pixel | 24.45 | 400.7 | 1 | 20.503 | -156.679 |
| Highest pixel | 0.01 | 2,006.1 | 4,162 | 19.822 | -155.470 |
| Lowest pixel | 24.05 | 775.9 | -4 | 21.314 | -157.940 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Honolulu | 21.303 | -157.858 | 4 | 23.98 | 767.2 | 31 (Hot & Dry) |
| Wahiawa | 21.503 | -158.024 | 285 | 22.55 | 1,188.6 | 31 (Hot & Dry) |
| Hilo | 19.706 | -155.082 | 24 | 22.58 | 4,647.1 | 33 (Hot & Wet) |
| Wailuku | 20.892 | -156.505 | 82 | 24.02 | 1,189.5 | 31 (Hot & Dry) |
| Lihue | 21.976 | -159.369 | 59 | 23.05 | 2,667.0 | 33 (Hot & Wet) |
| Kailua-Kona | 19.638 | -155.988 | 32 | 23.33 | 974.4 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
