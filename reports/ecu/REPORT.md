# Ecuador (ECU) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 256,430 km² (441,923 grid pixels; `303,410` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (1.4°S, 78.8°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Ecuador Thermo-Pluviometric Map](../../outputs_web/ecu/map_4x5.jpg)

![Ecuador Climate-Topography Summary](../../outputs_web/ecu/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-3.33°C` to `25.43°C` (median `23.55°C`, mean `20.38°C`, tertiles `T1 = 20.46°C`, `T2 = 24.35°C`).
- **Annual Precipitation (BIO12):** `376.6` to `6,552.4 mm/yr` (median `2,453.1 mm/yr`, mean `2,525.9 mm/yr`, tertiles `P1 = 1671.2 mm/yr`, `P2 = 3032.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `6,107 m` (median `367 m`, mean `1,049 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `14.06%` (36,050.4 km²).
- **Empirical Lapse Rate:** `-4.96°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.991` for BIO1 vs elevation, `r = -0.098` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 2,790 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 32,999.40 | 12.87% | 13.25 | 1,275.3 | 2,579.2 |
| 21 | Moderate & Dry | `#F2B980` | 34,875.96 | 13.60% | 23.26 | 1,094.1 | 307.6 |
| 31 | Hot & Dry | `#D95F02` | 17,601.62 | 6.86% | 24.74 | 1,162.4 | 68.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 31,981.63 | 12.47% | 11.92 | 2,230.9 | 2,769.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 20,821.48 | 8.12% | 23.32 | 2,245.4 | 353.0 |
| 32 | Hot & Moderate | `#994D32` | 32,673.30 | 12.74% | 24.80 | 2,672.9 | 200.5 |
| 13 | Cool & Wet | `#1C6BA0` | 20,495.95 | 7.99% | 15.16 | 4,226.6 | 2,086.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 28,930.62 | 11.28% | 22.92 | 4,395.0 | 585.4 |
| 33 | Hot & Wet | `#2E1E36` | 36,050.41 | 14.06% | 24.72 | 3,544.8 | 272.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.43 | 1,629.9 | 494 | -2.788 | -78.288 |
| Coldest pixel | -3.33 | 1,626.5 | 5,875 | -1.473 | -78.816 |
| Wettest pixel | 21.01 | 6,552.4 | 814 | 0.869 | -78.569 |
| Driest pixel | 22.98 | 376.6 | 8 | -1.279 | -81.082 |
| Highest pixel | -3.33 | 1,636.4 | 6,107 | -1.466 | -78.816 |
| Lowest pixel | 23.45 | 1,647.6 | -3 | -2.808 | -79.802 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Quito | -0.213 | -78.502 | 2,826 | 12.70 | 1,921.8 | 12 (Cool & Moderate) |
| Guayaquil | -2.218 | -79.922 | 5 | 24.63 | 1,266.9 | 31 (Hot & Dry) |
| Cuenca | -2.900 | -79.000 | 2,534 | 13.41 | 796.9 | 11 (Cool & Dry) |
| Ambato | -1.270 | -78.620 | 2,687 | 12.61 | 856.8 | 11 (Cool & Dry) |
| Portoviejo | -1.060 | -80.460 | 45 | 25.05 | 621.3 | 31 (Hot & Dry) |
| Machala | -3.260 | -79.960 | 10 | 23.65 | 854.1 | 21 (Moderate & Dry) |
| Manta | -0.980 | -80.730 | 89 | 24.33 | 415.5 | 21 (Moderate & Dry) |
| Sangolquí | -0.310 | -78.460 | 2,470 | 14.28 | 1,156.8 | 11 (Cool & Dry) |
| Esmeraldas | 0.930 | -79.670 | 18 | 25.10 | 1,129.3 | 31 (Hot & Dry) |
| Riobamba | -1.670 | -78.650 | 2,758 | 12.16 | 1,044.9 | 11 (Cool & Dry) |
| Ibarra | 0.360 | -78.130 | 2,215 | 15.24 | 843.9 | 11 (Cool & Dry) |
| Loja | -3.990 | -79.210 | 2,095 | 16.71 | 1,031.4 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
