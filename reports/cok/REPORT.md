# Cook Islands (COK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 284 km² (822 grid pixels; `717` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (19.1°S, 159.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cook Islands Thermo-Pluviometric Map](../../outputs_web/cok/map_4x5.jpg)

![Cook Islands Climate-Topography Summary](../../outputs_web/cok/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.68°C` to `27.05°C` (median `24.71°C`, mean `24.72°C`, tertiles `T1 = 23.96°C`, `T2 = 24.91°C`).
- **Annual Precipitation (BIO12):** `2202.0` to `6,402.1 mm/yr` (median `2,521.3 mm/yr`, mean `2,798.9 mm/yr`, tertiles `P1 = 2402.2 mm/yr`, `P2 = 2884.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `366 m` (median `20 m`, mean `45 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.61%` (52.9 km²).
- **CHELSA v2.1 Rainfall Ceiling Note:** 6 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 20.39 | 7.18% | 23.67 | 2,334.5 | 45.8 |
| 21 | Moderate & Dry | `#F2B980` | 40.44 | 14.23% | 24.80 | 2,301.8 | 12.5 |
| 31 | Hot & Dry | `#D95F02` | 33.87 | 11.92% | 25.46 | 2,306.7 | 2.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 34.91 | 12.29% | 23.62 | 2,538.1 | 70.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 51.84 | 18.25% | 24.45 | 2,571.9 | 25.3 |
| 32 | Hot & Moderate | `#994D32` | 7.95 | 2.80% | 25.45 | 2,501.4 | 2.4 |
| 13 | Cool & Wet | `#1C6BA0` | 39.40 | 13.87% | 23.41 | 3,383.5 | 173.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 2.42 | 0.85% | 24.06 | 2,940.4 | 26.0 |
| 33 | Hot & Wet | `#2E1E36` | 52.88 | 18.61% | 26.49 | 3,670.7 | 10.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.05 | 3,054.1 | 3 | -8.921 | -158.046 |
| Coldest pixel | 22.68 | 4,054.6 | 348 | -21.241 | -159.771 |
| Wettest pixel | 25.15 | 6,402.1 | 50 | -18.846 | -159.780 |
| Driest pixel | 24.83 | 2,202.0 | 5 | -20.028 | -158.121 |
| Highest pixel | 22.73 | 3,944.2 | 366 | -21.241 | -159.777 |
| Lowest pixel | 25.65 | 2,203.3 | 0 | -17.998 | -163.170 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
