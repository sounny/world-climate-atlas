# Wallis and Futuna (WLF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 156 km² (18,929 grid pixels; `293` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.8°S, 177.1°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Wallis and Futuna Thermo-Pluviometric Map](../../outputs_web/wlf/map_4x5.jpg)

![Wallis and Futuna Climate-Topography Summary](../../outputs_web/wlf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.56°C` to `26.85°C` (median `26.51°C`, mean `26.34°C`, tertiles `T1 = 26.34°C`, `T2 = 26.64°C`).
- **Annual Precipitation (BIO12):** `3381.8` to `6,520.4 mm/yr` (median `4,426.6 mm/yr`, mean `4,602.0 mm/yr`, tertiles `P1 = 4083.6 mm/yr`, `P2 = 4872.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `509 m` (median `41 m`, mean `84 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `29.06%` (45.3 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-3.36°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.946` for BIO1 vs elevation, `r = 0.843` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 17 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 6.67 | 4.28% | 26.58 | 3,895.1 | 13.3 |
| 31 | Hot & Dry | `#D95F02` | 45.26 | 29.06% | 26.73 | 3,814.0 | 16.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 6.79 | 4.36% | 26.19 | 4,696.0 | 100.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 38.46 | 24.69% | 26.51 | 4,440.3 | 41.7 |
| 32 | Hot & Moderate | `#994D32` | 6.67 | 4.28% | 26.67 | 4,187.1 | 24.5 |
| 13 | Cool & Wet | `#1C6BA0` | 45.13 | 28.98% | 25.73 | 5,621.0 | 207.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 6.79 | 4.36% | 26.41 | 5,002.7 | 73.3 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.85 | 3,526.7 | 4 | -13.184 | -176.204 |
| Coldest pixel | 24.56 | 6,332.7 | 488 | -14.271 | -178.138 |
| Wettest pixel | 25.46 | 6,520.4 | 311 | -14.338 | -178.037 |
| Driest pixel | 26.80 | 3,381.8 | 3 | -13.290 | -176.250 |
| Highest pixel | 24.68 | 6,332.7 | 509 | -14.270 | -178.139 |
| Lowest pixel | 26.74 | 3,664.9 | -2 | -13.319 | -176.225 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
