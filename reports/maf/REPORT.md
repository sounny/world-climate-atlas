# Saint-Martin (MAF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 56 km² (889,588 grid pixels; `110` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.1°N, 63.1°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saint-Martin Thermo-Pluviometric Map](../../outputs_web/maf/map_4x5.jpg)

![Saint-Martin Climate-Topography Summary](../../outputs_web/maf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.55°C` to `26.05°C` (median `25.92°C`, mean `25.78°C`, tertiles `T1 = 25.77°C`, `T2 = 26.02°C`).
- **Annual Precipitation (BIO12):** `1158.8` to `1,350.4 mm/yr` (median `1,264.7 mm/yr`, mean `1,261.0 mm/yr`, tertiles `P1 = 1224.3 mm/yr`, `P2 = 1298.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `415 m` (median `26 m`, mean `62 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `21.50%` (12.1 km²).
- **Empirical Lapse Rate:** `-2.52°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.886` for BIO1 vs elevation, `r = 0.278` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1.99 | 3.54% | 25.57 | 1,201.5 | 106.5 |
| 21 | Moderate & Dry | `#F2B980` | 4.66 | 8.29% | 25.96 | 1,196.7 | 22.9 |
| 31 | Hot & Dry | `#D95F02` | 12.08 | 21.50% | 26.05 | 1,185.3 | 6.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 9.11 | 16.21% | 25.40 | 1,270.6 | 141.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 5.54 | 9.87% | 25.89 | 1,264.7 | 49.1 |
| 32 | Hot & Moderate | `#994D32` | 4.08 | 7.25% | 26.04 | 1,248.0 | 32.9 |
| 13 | Cool & Wet | `#1C6BA0` | 7.63 | 13.58% | 25.31 | 1,322.8 | 159.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 8.53 | 15.17% | 25.90 | 1,332.6 | 21.9 |
| 33 | Hot & Wet | `#2E1E36` | 2.57 | 4.58% | 26.04 | 1,336.6 | 2.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.05 | 1,202.2 | 0 | 18.126 | -62.970 |
| Coldest pixel | 24.55 | 1,322.4 | 351 | 18.079 | -63.046 |
| Wettest pixel | 26.05 | 1,350.4 | -1 | 18.071 | -63.029 |
| Driest pixel | 26.05 | 1,158.8 | -2 | 18.046 | -63.096 |
| Highest pixel | 24.69 | 1,310.0 | 415 | 18.078 | -63.050 |
| Lowest pixel | 26.00 | 1,252.1 | -2 | 18.098 | -63.062 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
