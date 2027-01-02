# American Samoa (ASM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 203 km² (9,054 grid pixels; `357` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (14.2°S, 170.4°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![American Samoa Thermo-Pluviometric Map](../../outputs_web/asm/map_4x5.jpg)

![American Samoa Climate-Topography Summary](../../outputs_web/asm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `22.57°C` to `27.00°C` (median `26.01°C`, mean `25.80°C`, tertiles `T1 = 25.70°C`, `T2 = 26.23°C`).
- **Annual Precipitation (BIO12):** `4294.7` to `6,511.8 mm/yr` (median `5,525.5 mm/yr`, mean `5,492.6 mm/yr`, tertiles `P1 = 5249.4 mm/yr`, `P2 = 5772.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-5 m` to `947 m` (median `137 m`, mean `189 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `24.46%` (49.8 km²).
- **Empirical Lapse Rate:** `-3.97°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.956` for BIO1 vs elevation, `r = 0.547` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 5 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 6.59 | 3.24% | 25.43 | 4,958.9 | 308.4 |
| 21 | Moderate & Dry | `#F2B980` | 19.10 | 9.39% | 26.03 | 4,883.1 | 156.1 |
| 31 | Hot & Dry | `#D95F02` | 42.14 | 20.71% | 26.46 | 4,858.9 | 42.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 11.44 | 5.62% | 25.14 | 5,564.2 | 343.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 32.27 | 15.86% | 26.01 | 5,526.4 | 136.1 |
| 32 | Hot & Moderate | `#994D32` | 24.12 | 11.85% | 26.39 | 5,484.1 | 38.2 |
| 13 | Cool & Wet | `#1C6BA0` | 49.78 | 24.46% | 24.88 | 6,138.5 | 404.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 16.47 | 8.10% | 25.93 | 5,945.7 | 134.1 |
| 33 | Hot & Wet | `#2E1E36` | 1.57 | 0.77% | 26.30 | 5,835.6 | 37.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.99 | 4,343.4 | 16 | -11.053 | -171.067 |
| Coldest pixel | 22.57 | 6,497.8 | 905 | -14.230 | -169.455 |
| Wettest pixel | 22.61 | 6,511.8 | 898 | -14.230 | -169.454 |
| Driest pixel | 26.99 | 4,294.7 | 12 | -11.051 | -171.086 |
| Highest pixel | 23.07 | 6,497.8 | 947 | -14.232 | -169.455 |
| Lowest pixel | 26.65 | 5,237.7 | -5 | -14.329 | -170.708 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Pago Pago | -14.277 | -170.707 | 24 | 26.09 | 5,761.6 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
