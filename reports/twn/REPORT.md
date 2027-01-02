# Taiwan (TWN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 36,420 km² (563,155 grid pixels; `47,808` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (23.8°N, 121.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Taiwan Thermo-Pluviometric Map](../../outputs_web/twn/map_4x5.jpg)

![Taiwan Climate-Topography Summary](../../outputs_web/twn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `2.43°C` to `25.15°C` (median `21.52°C`, mean `19.65°C`, tertiles `T1 = 19.00°C`, `T2 = 22.68°C`).
- **Annual Precipitation (BIO12):** `910.5` to `6,509.3 mm/yr` (median `3,062.2 mm/yr`, mean `3,097.7 mm/yr`, tertiles `P1 = 2691.7 mm/yr`, `P2 = 3461.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `3,856 m` (median `417 m`, mean `771 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `26.96%` (9,817.6 km²).
- **Empirical Lapse Rate:** `-5.45°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.986` for BIO1 vs elevation, `r = 0.558` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 1 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 94.61 | 0.26% | 17.33 | 2,581.5 | 1,284.3 |
| 21 | Moderate & Dry | `#F2B980` | 2,227.81 | 6.12% | 21.96 | 2,330.2 | 273.2 |
| 31 | Hot & Dry | `#D95F02` | 9,817.62 | 26.96% | 23.59 | 2,033.4 | 52.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,775.56 | 13.11% | 14.64 | 3,160.2 | 1,752.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 5,615.90 | 15.42% | 21.31 | 3,028.4 | 488.9 |
| 32 | Hot & Moderate | `#994D32` | 1,748.59 | 4.80% | 23.17 | 2,950.2 | 153.8 |
| 13 | Cool & Wet | `#1C6BA0` | 7,269.94 | 19.96% | 13.78 | 4,156.3 | 1,843.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,296.34 | 11.80% | 20.91 | 4,110.0 | 464.6 |
| 33 | Hot & Wet | `#2E1E36` | 573.83 | 1.58% | 23.03 | 3,987.9 | 76.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.15 | 2,963.1 | 31 | 21.952 | 121.604 |
| Coldest pixel | 2.43 | 4,240.1 | 3,548 | 24.362 | 121.445 |
| Wettest pixel | 23.13 | 6,509.3 | 464 | 22.047 | 121.538 |
| Driest pixel | 25.05 | 910.5 | 0 | 20.699 | 116.722 |
| Highest pixel | 3.59 | 4,755.4 | 3,856 | 23.470 | 120.956 |
| Lowest pixel | 23.95 | 1,729.2 | -4 | 23.015 | 120.145 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Taipei | 25.036 | 121.568 | 13 | 22.54 | 3,164.4 | 22 (Moderate & Moderate) |
| New Taipei | 25.013 | 121.465 | 17 | 22.54 | 3,208.2 | 22 (Moderate & Moderate) |
| Kaohsiung | 22.633 | 120.267 | 161 | 24.02 | 1,915.7 | 31 (Hot & Dry) |
| Taichung | 24.152 | 120.682 | 98 | 23.26 | 2,027.6 | 31 (Hot & Dry) |
| Tainan | 23.000 | 120.200 | 11 | 23.98 | 1,784.9 | 31 (Hot & Dry) |
| Zhongli | 24.965 | 121.217 | 131 | 22.17 | 2,784.0 | 22 (Moderate & Moderate) |
| Changhua | 24.073 | 120.513 | 10 | 23.35 | 1,722.6 | 31 (Hot & Dry) |
| Hsinchu | 24.817 | 120.977 | 23 | 22.85 | 1,926.0 | 31 (Hot & Dry) |
| Pingtung | 22.682 | 120.482 | 30 | 24.33 | 2,246.0 | 31 (Hot & Dry) |
| Taoyuan | 24.989 | 121.311 | 104 | 22.25 | 2,675.9 | 21 (Moderate & Dry) |
| Keelung | 25.133 | 121.733 | 16 | 22.39 | 3,798.5 | 23 (Moderate & Wet) |
| Chiayi | 23.476 | 120.435 | 34 | 23.35 | 2,384.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
