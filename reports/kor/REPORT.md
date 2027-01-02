# South Korea (KOR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 100,574 km² (1,471,287 grid pixels; `152,697` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (36.4°N, 127.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![South Korea Thermo-Pluviometric Map](../../outputs_web/kor/map_4x5.jpg)

![South Korea Climate-Topography Summary](../../outputs_web/kor/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `4.32°C` to `16.48°C` (median `12.36°C`, mean `12.10°C`, tertiles `T1 = 11.72°C`, `T2 = 12.97°C`).
- **Annual Precipitation (BIO12):** `856.6` to `3,367.9 mm/yr` (median `1,416.9 mm/yr`, mean `1,458.3 mm/yr`, tertiles `P1 = 1336.4 mm/yr`, `P2 = 1517.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `1,894 m` (median `183 m`, mean `258 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `18.36%` (18,466.3 km²).
- **Empirical Lapse Rate:** `-4.17°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.838` for BIO1 vs elevation, `r = 0.559` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,618.95 | 3.60% | 11.18 | 1,263.1 | 338.0 |
| 21 | Moderate & Dry | `#F2B980` | 15,848.98 | 15.76% | 12.47 | 1,237.8 | 161.0 |
| 31 | Hot & Dry | `#D95F02` | 14,056.90 | 13.98% | 13.57 | 1,194.3 | 73.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 11,439.53 | 11.37% | 10.82 | 1,431.9 | 365.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 12,012.31 | 11.94% | 12.23 | 1,410.1 | 159.1 |
| 32 | Hot & Moderate | `#994D32` | 10,072.98 | 10.02% | 13.74 | 1,419.8 | 72.0 |
| 13 | Cool & Wet | `#1C6BA0` | 18,466.27 | 18.36% | 9.53 | 1,753.5 | 616.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 5,663.61 | 5.63% | 12.32 | 1,670.5 | 289.7 |
| 33 | Hot & Wet | `#2E1E36` | 9,394.94 | 9.34% | 14.12 | 1,727.5 | 134.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 16.48 | 1,666.3 | 2 | 33.114 | 126.267 |
| Coldest pixel | 4.32 | 2,408.6 | 1,582 | 38.120 | 128.462 |
| Wettest pixel | 8.05 | 3,367.9 | 1,848 | 33.362 | 126.538 |
| Driest pixel | 11.57 | 856.6 | 75 | 37.969 | 124.612 |
| Highest pixel | 8.01 | 3,357.3 | 1,894 | 33.362 | 126.535 |
| Lowest pixel | 13.90 | 1,391.0 | -4 | 34.583 | 126.272 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Seoul | 37.568 | 126.998 | 27 | 12.01 | 1,465.7 | 22 (Moderate & Moderate) |
| Busan | 35.097 | 129.008 | 154 | 14.37 | 1,601.4 | 33 (Hot & Wet) |
| Incheon | 37.478 | 126.640 | 27 | 11.99 | 1,360.2 | 22 (Moderate & Moderate) |
| Daegu | 35.869 | 128.605 | 46 | 13.95 | 981.4 | 31 (Hot & Dry) |
| Daejeon | 36.337 | 127.423 | 48 | 13.35 | 1,204.4 | 31 (Hot & Dry) |
| Gwangju | 35.173 | 126.909 | 36 | 13.53 | 1,522.7 | 33 (Hot & Wet) |
| Changwon | 35.219 | 128.584 | 12 | 14.44 | 1,568.0 | 33 (Hot & Wet) |
| Suwon | 37.260 | 127.009 | 33 | 12.25 | 1,266.3 | 21 (Moderate & Dry) |
| Ulsan | 35.549 | 129.315 | 7 | 14.75 | 1,171.4 | 31 (Hot & Dry) |
| Songnam | 37.441 | 127.136 | 43 | 12.01 | 1,343.9 | 22 (Moderate & Moderate) |
| Goyang | 37.655 | 126.835 | 18 | 11.99 | 1,426.4 | 22 (Moderate & Moderate) |
| Bucheon | 37.501 | 126.781 | 16 | 12.14 | 1,404.3 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
