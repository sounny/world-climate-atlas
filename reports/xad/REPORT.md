# Akrotiri and Dhekelia (XAD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 234 km² (124,755 grid pixels; `474` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (34.8°N, 33.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Akrotiri and Dhekelia Thermo-Pluviometric Map](../../outputs_web/xad/map_4x5.jpg)

![Akrotiri and Dhekelia Climate-Topography Summary](../../outputs_web/xad/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.30°C` to `20.95°C` (median `20.52°C`, mean `20.47°C`, tertiles `T1 = 20.45°C`, `T2 = 20.56°C`).
- **Annual Precipitation (BIO12):** `343.3` to `529.8 mm/yr` (median `393.1 mm/yr`, mean `420.7 mm/yr`, tertiles `P1 = 376.1 mm/yr`, `P2 = 466.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `252 m` (median `36 m`, mean `41 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `18.31%` (42.8 km²).
- **Empirical Lapse Rate:** `-2.77°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.659` for BIO1 vs elevation, `r = -0.021` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 36.09 | 15.44% | 20.31 | 361.7 | 40.0 |
| 21 | Moderate & Dry | `#F2B980` | 19.01 | 8.13% | 20.49 | 364.0 | 36.3 |
| 31 | Hot & Dry | `#D95F02` | 22.83 | 9.77% | 20.69 | 365.1 | 30.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 3.60 | 1.54% | 20.39 | 394.4 | 111.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 31.53 | 13.48% | 20.51 | 385.0 | 70.5 |
| 32 | Hot & Moderate | `#994D32` | 42.81 | 18.31% | 20.64 | 438.8 | 17.0 |
| 13 | Cool & Wet | `#1C6BA0` | 38.15 | 16.32% | 20.21 | 493.1 | 71.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 27.49 | 11.76% | 20.51 | 477.4 | 19.4 |
| 33 | Hot & Wet | `#2E1E36` | 12.29 | 5.26% | 20.60 | 470.6 | 13.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 20.95 | 351.8 | 1 | 34.979 | 33.702 |
| Coldest pixel | 19.30 | 526.4 | 244 | 34.700 | 32.837 |
| Wettest pixel | 19.54 | 529.8 | 194 | 34.700 | 32.859 |
| Driest pixel | 20.55 | 343.3 | 8 | 35.113 | 33.875 |
| Highest pixel | 19.45 | 523.7 | 252 | 34.700 | 32.834 |
| Lowest pixel | 20.71 | 455.3 | -3 | 34.634 | 32.988 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
