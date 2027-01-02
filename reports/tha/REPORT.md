# Thailand (THA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 514,307 km² (1,148,445 grid pixels; `631,115` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (15.1°N, 101.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Thailand Thermo-Pluviometric Map](../../outputs_web/tha/map_4x5.jpg)

![Thailand Climate-Topography Summary](../../outputs_web/tha/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `11.79°C` to `29.05°C` (median `26.65°C`, mean `26.18°C`, tertiles `T1 = 26.02°C`, `T2 = 27.14°C`).
- **Annual Precipitation (BIO12):** `653.3` to `6,215.6 mm/yr` (median `1,475.6 mm/yr`, mean `1,653.7 mm/yr`, tertiles `P1 = 1341.1 mm/yr`, `P2 = 1672.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-35 m` to `2,545 m` (median `178 m`, mean `283 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `16.79%` (86,330.6 km²).
- **Empirical Lapse Rate:** `-6.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.954` for BIO1 vs elevation, `r = 0.018` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 38,212.78 | 7.43% | 24.55 | 1,193.2 | 596.1 |
| 21 | Moderate & Dry | `#F2B980` | 46,892.15 | 9.12% | 26.64 | 1,175.1 | 255.2 |
| 31 | Hot & Dry | `#D95F02` | 86,330.63 | 16.79% | 27.95 | 1,189.8 | 98.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 55,964.26 | 10.88% | 23.92 | 1,501.1 | 650.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 54,700.94 | 10.64% | 26.65 | 1,500.8 | 184.0 |
| 32 | Hot & Moderate | `#994D32` | 60,770.36 | 11.82% | 27.68 | 1,456.8 | 84.9 |
| 13 | Cool & Wet | `#1C6BA0` | 77,258.52 | 15.02% | 24.06 | 2,364.0 | 551.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 69,842.47 | 13.58% | 26.62 | 2,283.5 | 109.7 |
| 33 | Hot & Wet | `#2E1E36` | 24,334.57 | 4.73% | 27.36 | 2,068.1 | 16.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.05 | 1,118.2 | 15 | 15.135 | 100.068 |
| Coldest pixel | 11.79 | 1,640.3 | 2,545 | 18.588 | 98.486 |
| Wettest pixel | 24.37 | 6,215.6 | 611 | 12.030 | 102.341 |
| Driest pixel | 27.25 | 653.3 | 197 | 17.024 | 101.253 |
| Highest pixel | 11.79 | 1,640.3 | 2,545 | 18.588 | 98.486 |
| Lowest pixel | 28.29 | 1,362.4 | -35 | 13.298 | 100.983 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bangkok | 13.752 | 100.515 | 9 | 28.55 | 1,465.9 | 32 (Hot & Moderate) |
| Chiang Mai | 18.800 | 98.980 | 319 | 26.74 | 1,050.1 | 21 (Moderate & Dry) |
| Samut Prakan | 13.607 | 100.612 | 5 | 28.35 | 1,452.8 | 32 (Hot & Moderate) |
| Nakhon Ratchasima | 15.000 | 102.100 | 180 | 27.55 | 1,116.6 | 31 (Hot & Dry) |
| Hat Yai | 6.996 | 100.471 | 11 | 27.25 | 1,820.6 | 33 (Hot & Wet) |
| Ubon Ratchathani | 15.250 | 104.830 | 124 | 27.01 | 1,614.0 | 22 (Moderate & Moderate) |
| Nonthaburi | 13.834 | 100.483 | 6 | 28.55 | 1,449.8 | 32 (Hot & Moderate) |
| Khon Kaen | 16.420 | 102.830 | 159 | 27.45 | 1,234.0 | 31 (Hot & Dry) |
| Udon Thani | 17.405 | 102.789 | 180 | 26.55 | 1,459.9 | 22 (Moderate & Moderate) |
| Nakhon Si Thammarat | 8.400 | 99.970 | 7 | 27.05 | 2,281.5 | 23 (Moderate & Wet) |
| Chon Buri | 13.400 | 101.000 | 20 | 28.38 | 1,391.3 | 32 (Hot & Moderate) |
| Lampang | 18.292 | 99.481 | 236 | 27.15 | 1,055.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
