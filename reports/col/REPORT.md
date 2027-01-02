# Colombia (COL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 1,137,601 km² (1,379,823 grid pixels; `1,342,422` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (3.9°N, 73.1°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Colombia Thermo-Pluviometric Map](../../outputs_web/col/map_4x5.jpg)

![Colombia Climate-Topography Summary](../../outputs_web/col/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-2.03°C` to `28.85°C` (median `24.95°C`, mean `23.60°C`, tertiles `T1 = 24.62°C`, `T2 = 25.35°C`).
- **Annual Precipitation (BIO12):** `293.8` to `6,553.3 mm/yr` (median `3,072.9 mm/yr`, mean `3,113.4 mm/yr`, tertiles `P1 = 2730.2 mm/yr`, `P2 = 3358.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-122 m` to `5,421 m` (median `196 m`, mean `560 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.01%` (227,580.8 km²).
- **Empirical Lapse Rate:** `-5.17°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.981` for BIO1 vs elevation, `r = -0.055` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 48,690 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 131,429.58 | 11.55% | 17.62 | 2,046.7 | 1,814.8 |
| 21 | Moderate & Dry | `#F2B980` | 20,190.07 | 1.77% | 24.94 | 2,310.3 | 381.2 |
| 31 | Hot & Dry | `#D95F02` | 227,580.76 | 20.01% | 26.74 | 1,995.3 | 125.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 121,257.46 | 10.66% | 21.35 | 3,059.5 | 932.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 175,083.62 | 15.39% | 24.89 | 3,107.7 | 188.1 |
| 32 | Hot & Moderate | `#994D32` | 82,859.32 | 7.28% | 25.99 | 2,995.6 | 139.8 |
| 13 | Cool & Wet | `#1C6BA0` | 126,513.36 | 11.12% | 19.54 | 4,488.0 | 1,300.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 177,561.11 | 15.61% | 24.98 | 3,984.4 | 173.8 |
| 33 | Hot & Wet | `#2E1E36` | 75,125.94 | 6.60% | 25.70 | 4,439.9 | 119.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.85 | 1,373.3 | 80 | 10.006 | -73.725 |
| Coldest pixel | -2.03 | 5,886.4 | 5,323 | 10.836 | -73.685 |
| Wettest pixel | 25.76 | 6,553.3 | 37 | 5.709 | -76.686 |
| Driest pixel | 27.98 | 293.8 | 67 | 12.119 | -71.732 |
| Highest pixel | -1.94 | 5,994.2 | 5,420 | 10.836 | -73.693 |
| Lowest pixel | 28.15 | 1,859.1 | -122 | 9.570 | -73.509 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bogota | 4.598 | -74.085 | 2,584 | 14.03 | 907.1 | 11 (Cool & Dry) |
| Medellín | 6.277 | -75.577 | 1,477 | 20.12 | 1,897.8 | 11 (Cool & Dry) |
| Cali | 3.402 | -76.502 | 952 | 22.25 | 1,246.6 | 11 (Cool & Dry) |
| Barranquilla | 10.962 | -74.802 | 59 | 26.82 | 861.7 | 31 (Hot & Dry) |
| Bucaramanga | 7.132 | -73.128 | 968 | 22.34 | 1,753.9 | 11 (Cool & Dry) |
| Cartagena | 10.402 | -75.516 | 17 | 27.24 | 1,108.0 | 31 (Hot & Dry) |
| Cúcuta | 7.920 | -72.520 | 326 | 27.28 | 1,609.4 | 31 (Hot & Dry) |
| Pereira | 4.810 | -75.680 | 1,440 | 19.34 | 3,337.7 | 12 (Cool & Moderate) |
| Santa Marta | 11.247 | -74.202 | 10 | 26.59 | 1,118.9 | 31 (Hot & Dry) |
| Ibagué | 4.439 | -75.232 | 1,232 | 21.89 | 2,038.0 | 11 (Cool & Dry) |
| Pasto | 1.214 | -77.281 | 2,535 | 14.03 | 1,681.2 | 11 (Cool & Dry) |
| Manizales | 5.060 | -75.520 | 1,965 | 16.80 | 2,737.7 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
