# United States (USA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 9,517,911 km² (818,395 grid pixels; `100,000` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 112.5°W, parallels 28°/64°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![United States Thermo-Pluviometric Map](../../outputs_web/usa/map_4x5.jpg)

![United States Climate-Topography Summary](../../outputs_web/usa/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-27.46°C` to `26.38°C` (median `9.74°C`, mean `9.22°C`, tertiles `T1 = 7.09°C`, `T2 = 12.99°C`).
- **Annual Precipitation (BIO12):** `67.5` to `6,466.9 mm/yr` (median `772.8 mm/yr`, mean `880.2 mm/yr`, tertiles `P1 = 530.3 mm/yr`, `P2 = 1044.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-86 m` to `5,691 m` (median `426 m`, mean `719 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.39%` (1,750,601.6 km²).
- **Empirical Lapse Rate:** `-4.56°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.209` for BIO1 vs elevation, `r = -0.325` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 996,991.03 | 10.47% | 0.38 | 395.9 | 1,090.6 |
| 21 | Moderate & Dry | `#F2B980` | 1,332,899.53 | 14.00% | 9.72 | 349.5 | 1,428.8 |
| 31 | Hot & Dry | `#D95F02` | 842,754.34 | 8.85% | 17.34 | 311.9 | 964.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,510,907.90 | 15.87% | 0.22 | 740.6 | 767.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,082,448.07 | 11.37% | 9.63 | 835.8 | 478.5 |
| 32 | Hot & Moderate | `#994D32` | 579,277.31 | 6.09% | 17.68 | 756.7 | 428.3 |
| 13 | Cool & Wet | `#1C6BA0` | 664,745.98 | 6.98% | 1.72 | 2,140.3 | 828.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 757,285.67 | 7.96% | 10.44 | 1,362.4 | 399.4 |
| 33 | Hot & Wet | `#2E1E36` | 1,750,601.63 | 18.39% | 17.01 | 1,335.2 | 149.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.38 | 81.6 | -83 | 36.380 | -116.917 |
| Coldest pixel | -27.46 | 2,213.8 | 5,691 | 63.079 | -151.019 |
| Wettest pixel | 4.01 | 6,466.9 | 67 | 59.877 | -140.176 |
| Driest pixel | 24.02 | 67.5 | -32 | 32.889 | -115.461 |
| Highest pixel | -27.46 | 2,213.8 | 5,691 | 63.079 | -151.019 |
| Lowest pixel | 25.66 | 103.7 | -86 | 36.236 | -116.790 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Washington,  D.C. | 38.901 | -77.011 | 22 | 13.88 | 1,071.4 | 33 (Hot & Wet) |
| New York | 40.722 | -73.996 | 16 | 12.26 | 1,205.0 | 23 (Moderate & Wet) |
| Los Angeles | 34.049 | -118.232 | 76 | 17.85 | 424.1 | 31 (Hot & Dry) |
| Chicago | 41.848 | -87.635 | 181 | 10.24 | 1,068.5 | 23 (Moderate & Wet) |
| Miami | 25.790 | -80.226 | 4 | 24.36 | 1,517.4 | 33 (Hot & Wet) |
| Philadelphia | 39.946 | -75.180 | 10 | 13.10 | 1,216.0 | 33 (Hot & Wet) |
| Dallas | 32.772 | -96.795 | 131 | 18.94 | 949.9 | 32 (Hot & Moderate) |
| Atlanta | 33.739 | -84.368 | 306 | 16.28 | 1,350.4 | 33 (Hot & Wet) |
| Boston | 42.332 | -71.072 | 7 | 10.26 | 1,234.5 | 23 (Moderate & Wet) |
| Houston | 29.741 | -95.348 | 14 | 20.55 | 1,378.4 | 33 (Hot & Wet) |
| Detroit | 42.334 | -83.051 | 180 | 9.91 | 959.3 | 22 (Moderate & Moderate) |
| Phoenix | 33.448 | -112.067 | 330 | 23.29 | 216.7 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
