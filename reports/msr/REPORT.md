# Montserrat (MSR) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 101 km² (2,215,180 grid pixels; `154` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.7°N, 62.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Montserrat Thermo-Pluviometric Map](../../outputs_web/msr/map_4x5.jpg)

![Montserrat Climate-Topography Summary](../../outputs_web/msr/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.35°C` to `26.15°C` (median `25.26°C`, mean `25.09°C`, tertiles `T1 = 24.82°C`, `T2 = 25.64°C`).
- **Annual Precipitation (BIO12):** `1096.8` to `1,524.7 mm/yr` (median `1,332.8 mm/yr`, mean `1,334.3 mm/yr`, tertiles `P1 = 1273.7 mm/yr`, `P2 = 1405.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,036 m` (median `197 m`, mean `237 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `18.45%` (18.6 km²).
- **Empirical Lapse Rate:** `-3.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.955` for BIO1 vs elevation, `r = 0.312` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2.79 | 2.77% | 24.55 | 1,252.8 | 325.3 |
| 21 | Moderate & Dry | `#F2B980` | 12.18 | 12.11% | 25.29 | 1,214.7 | 182.4 |
| 31 | Hot & Dry | `#D95F02` | 18.56 | 18.45% | 25.96 | 1,171.1 | 67.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 16.24 | 16.15% | 23.94 | 1,345.4 | 473.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 11.69 | 11.62% | 25.24 | 1,326.4 | 199.7 |
| 32 | Hot & Moderate | `#994D32` | 5.60 | 5.56% | 25.90 | 1,323.3 | 77.6 |
| 13 | Cool & Wet | `#1C6BA0` | 14.50 | 14.42% | 24.14 | 1,453.0 | 431.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 9.66 | 9.60% | 25.21 | 1,489.5 | 201.3 |
| 33 | Hot & Wet | `#2E1E36` | 9.37 | 9.31% | 25.97 | 1,491.1 | 90.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,259.7 | 0 | 16.824 | -62.199 |
| Coldest pixel | 22.35 | 1,391.4 | 816 | 16.712 | -62.179 |
| Wettest pixel | 26.14 | 1,524.7 | 51 | 16.729 | -62.154 |
| Driest pixel | 26.15 | 1,096.8 | 0 | 16.703 | -62.223 |
| Highest pixel | 22.64 | 1,390.7 | 1,036 | 16.710 | -62.178 |
| Lowest pixel | 26.15 | 1,259.7 | 0 | 16.824 | -62.199 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
