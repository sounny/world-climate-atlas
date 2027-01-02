# Venezuela (VEN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 912,569 km² (1,989,162 grid pixels; `1,083,520` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (7.1°N, 66.1°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Venezuela Thermo-Pluviometric Map](../../outputs_web/ven/map_4x5.jpg)

![Venezuela Climate-Topography Summary](../../outputs_web/ven/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `2.70°C` to `29.05°C` (median `25.74°C`, mean `25.15°C`, tertiles `T1 = 25.05°C`, `T2 = 26.65°C`).
- **Annual Precipitation (BIO12):** `270.8` to `6,553.4 mm/yr` (median `1,948.9 mm/yr`, mean `2,153.7 mm/yr`, tertiles `P1 = 1613.8 mm/yr`, `P2 = 2404.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-9 m` to `4,717 m` (median `159 m`, mean `346 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `20.01%` (182,584.7 km²).
- **Empirical Lapse Rate:** `-5.28°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.951` for BIO1 vs elevation, `r = 0.282` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 4,205 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 41,949.52 | 4.60% | 22.91 | 1,257.9 | 798.0 |
| 21 | Moderate & Dry | `#F2B980` | 85,935.07 | 9.42% | 26.05 | 1,211.0 | 207.4 |
| 31 | Hot & Dry | `#D95F02` | 176,304.62 | 19.32% | 27.51 | 1,112.4 | 108.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 79,239.32 | 8.68% | 21.84 | 2,033.2 | 883.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 103,674.82 | 11.36% | 25.82 | 1,958.5 | 143.4 |
| 32 | Hot & Moderate | `#994D32` | 121,275.55 | 13.29% | 27.33 | 1,947.7 | 73.4 |
| 13 | Cool & Wet | `#1C6BA0` | 182,584.73 | 20.01% | 22.27 | 3,416.2 | 745.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 114,434.36 | 12.54% | 25.53 | 3,227.9 | 132.6 |
| 33 | Hot & Wet | `#2E1E36` | 7,171.04 | 0.79% | 26.96 | 2,640.4 | 59.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.05 | 443.4 | 12 | 11.408 | -69.986 |
| Coldest pixel | 2.70 | 2,365.4 | 4,666 | 8.539 | -71.044 |
| Wettest pixel | 23.29 | 6,553.4 | 576 | 4.816 | -67.098 |
| Driest pixel | 26.95 | 270.8 | 1 | 11.822 | -70.277 |
| Highest pixel | 2.91 | 2,435.9 | 4,717 | 8.557 | -71.026 |
| Lowest pixel | 28.24 | 1,107.4 | -8 | 10.146 | -71.245 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Caracas | 10.503 | -66.919 | 903 | 22.45 | 1,143.9 | 11 (Cool & Dry) |
| Maracaibo | 10.732 | -71.662 | 7 | 28.55 | 628.5 | 31 (Hot & Dry) |
| Valencia | 10.232 | -67.982 | 665 | 23.39 | 1,287.4 | 11 (Cool & Dry) |
| Barquisimeto | 10.052 | -69.302 | 482 | 25.23 | 760.6 | 21 (Moderate & Dry) |
| Maracay | 10.249 | -67.598 | 446 | 24.94 | 1,064.3 | 11 (Cool & Dry) |
| Ciudad Guayana | 8.370 | -62.620 | 89 | 26.69 | 1,249.1 | 31 (Hot & Dry) |
| Puerto la Cruz | 10.170 | -64.680 | 5 | 26.42 | 712.5 | 21 (Moderate & Dry) |
| Cabimas | 10.430 | -71.450 | 2 | 28.25 | 1,057.2 | 31 (Hot & Dry) |
| San Cristóbal | 7.770 | -72.250 | 836 | 23.71 | 1,669.0 | 12 (Cool & Moderate) |
| Maturín | 9.750 | -63.170 | 66 | 26.05 | 1,667.5 | 22 (Moderate & Moderate) |
| Mérida | 8.569 | -71.183 | 1,275 | 20.07 | 1,286.9 | 11 (Cool & Dry) |
| Ciudad Bolívar | 8.100 | -63.600 | 99 | 27.43 | 1,009.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
