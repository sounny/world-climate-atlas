# Sri Lanka (LKA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 65,850 km² (2,111,651 grid pixels; `79,402` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (7.6°N, 80.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Sri Lanka Thermo-Pluviometric Map](../../outputs_web/lka/map_4x5.jpg)

![Sri Lanka Climate-Topography Summary](../../outputs_web/lka/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.47°C` to `28.05°C` (median `27.13°C`, mean `26.45°C`, tertiles `T1 = 26.66°C`, `T2 = 27.36°C`).
- **Annual Precipitation (BIO12):** `1007.3` to `5,448.4 mm/yr` (median `1,486.9 mm/yr`, mean `1,714.0 mm/yr`, tertiles `P1 = 1372.7 mm/yr`, `P2 = 1628.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,501 m` (median `74 m`, mean `175 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.00%` (16,459.6 km²).
- **Empirical Lapse Rate:** `-6.00°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.964` for BIO1 vs elevation, `r = 0.409` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 828.85 | 1.26% | 26.36 | 1,323.2 | 219.2 |
| 21 | Moderate & Dry | `#F2B980` | 11,513.08 | 17.48% | 27.13 | 1,229.3 | 74.9 |
| 31 | Hot & Dry | `#D95F02` | 9,608.24 | 14.59% | 27.66 | 1,252.0 | 43.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,661.69 | 7.08% | 25.67 | 1,503.7 | 313.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,379.82 | 9.69% | 27.06 | 1,458.9 | 96.3 |
| 32 | Hot & Moderate | `#994D32` | 10,908.63 | 16.57% | 27.70 | 1,496.8 | 38.9 |
| 13 | Cool & Wet | `#1C6BA0` | 16,459.64 | 25.00% | 24.22 | 2,572.9 | 445.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,057.24 | 6.16% | 26.97 | 2,018.8 | 42.5 |
| 33 | Hot & Wet | `#2E1E36` | 1,433.30 | 2.18% | 27.59 | 1,674.7 | 48.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.05 | 1,515.2 | 13 | 8.253 | 81.263 |
| Coldest pixel | 12.47 | 2,258.6 | 2,421 | 6.997 | 80.779 |
| Wettest pixel | 16.57 | 5,448.4 | 1,723 | 6.838 | 80.512 |
| Driest pixel | 27.34 | 1,007.3 | 29 | 6.429 | 81.438 |
| Highest pixel | 12.54 | 2,274.6 | 2,501 | 7.001 | 80.774 |
| Lowest pixel | 27.95 | 1,227.0 | -0 | 9.518 | 80.406 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Colombo | 6.932 | 79.858 | 6 | 27.05 | 2,180.1 | 23 (Moderate & Wet) |
| Jaffna | 9.675 | 80.005 | 5 | 27.65 | 1,268.4 | 31 (Hot & Dry) |
| Moratuwa | 6.780 | 79.880 | 8 | 26.96 | 2,268.0 | 23 (Moderate & Wet) |
| Batticaloa | 7.717 | 81.700 | 7 | 27.71 | 1,530.0 | 32 (Hot & Moderate) |
| Anuradhapura | 8.350 | 80.383 | 84 | 27.25 | 1,343.4 | 21 (Moderate & Dry) |
| Sri Jayawardenepura Kotte | 6.900 | 79.950 | 19 | 26.95 | 2,391.4 | 23 (Moderate & Wet) |
| Kandy | 7.280 | 80.670 | 443 | 24.60 | 1,801.8 | 13 (Cool & Wet) |
| Trincomalee | 8.569 | 81.233 | 6 | 27.66 | 1,525.4 | 32 (Hot & Moderate) |
| Kilinochchi | 9.400 | 80.400 | 16 | 27.85 | 1,282.4 | 31 (Hot & Dry) |
| Matara | 5.949 | 80.543 | 7 | 26.75 | 1,936.8 | 23 (Moderate & Wet) |
| Ratnapura | 6.693 | 80.386 | 66 | 25.71 | 3,184.9 | 13 (Cool & Wet) |
| Badulla | 6.984 | 81.050 | 691 | 23.62 | 1,532.8 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
