# United States (USA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 9,334,195 km² (3,026,982 grid pixels; `15,935,447` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (CONUS, Alaska & Hawaii insets)  
**Boundaries:** GADM 4.1 ADM0/ADM1 (CONUS + Alaska + Hawaii insets)

---

## Visual Plates

![United States Thermo-Pluviometric Map](../../outputs_web/usa/map_4x5.jpg)

![United States Climate-Topography Summary](../../outputs_web/usa/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-32.38°C` to `26.52°C` (median `9.89°C`, mean `9.26°C`, tertiles `T1 = 7.17°C`, `T2 = 13.10°C`).
- **Annual Precipitation (BIO12):** `67.3` to `6,536.9 mm/yr` (median `758.8 mm/yr`, mean `876.6 mm/yr`, tertiles `P1 = 522.8 mm/yr`, `P2 = 1048.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-85 m` to `5,830 m` (median `440 m`, mean `730 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.34%` (1,711,918.8 km²).
- **Empirical Lapse Rate:** `-3.96°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.155` for BIO1 vs elevation, `r = -0.231` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 22,782 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 986,430.69 | 10.57% | 0.58 | 390.7 | 1,098.8 |
| 21 | Moderate & Dry | `#F2B980` | 1,311,195.38 | 14.05% | 9.81 | 346.2 | 1,433.8 |
| 31 | Hot & Dry | `#D95F02` | 813,771.30 | 8.72% | 17.44 | 307.7 | 960.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,469,170.71 | 15.74% | -0.03 | 731.1 | 803.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,056,516.99 | 11.32% | 9.79 | 829.7 | 503.1 |
| 32 | Hot & Moderate | `#994D32` | 585,710.33 | 6.27% | 17.73 | 752.8 | 433.4 |
| 13 | Cool & Wet | `#1C6BA0` | 655,795.76 | 7.03% | 1.65 | 2,128.1 | 843.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 743,685.35 | 7.97% | 10.57 | 1,364.3 | 401.6 |
| 33 | Hot & Wet | `#2E1E36` | 1,711,918.80 | 18.34% | 17.07 | 1,338.3 | 147.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.53 | 81.4 | -69 | 36.372 | -116.915 |
| Coldest pixel | -32.39 | 2,347.6 | 5,830 | 63.080 | -151.009 |
| Wettest pixel | -8.73 | 6,536.9 | 1,880 | 60.239 | -140.213 |
| Driest pixel | 23.95 | 67.3 | -38 | 32.890 | -115.488 |
| Highest pixel | -32.39 | 2,347.6 | 5,830 | 63.080 | -151.009 |
| Lowest pixel | 26.25 | 101.0 | -85 | 36.241 | -116.792 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Washington, D.C. | 38.901 | -77.011 | 19 | 13.93 | 1,054.1 | 33 (Hot & Wet) |
| New York | 40.722 | -73.996 | 12 | 12.26 | 1,196.3 | 23 (Moderate & Wet) |
| Los Angeles | 34.049 | -118.232 | 78 | 17.86 | 424.5 | 31 (Hot & Dry) |
| Chicago | 41.848 | -87.635 | 181 | 10.25 | 1,078.3 | 23 (Moderate & Wet) |
| Miami | 25.790 | -80.226 | 4 | 24.35 | 1,518.7 | 33 (Hot & Wet) |
| Philadelphia | 39.946 | -75.180 | 20 | 13.03 | 1,215.7 | 23 (Moderate & Wet) |
| Dallas | 32.772 | -96.795 | 133 | 18.93 | 940.8 | 32 (Hot & Moderate) |
| Atlanta | 33.739 | -84.368 | 306 | 16.28 | 1,348.7 | 33 (Hot & Wet) |
| Boston | 42.332 | -71.072 | 14 | 10.30 | 1,240.1 | 23 (Moderate & Wet) |
| Houston | 29.741 | -95.348 | 14 | 20.55 | 1,381.3 | 33 (Hot & Wet) |
| Detroit | 42.334 | -83.051 | 184 | 9.88 | 962.7 | 22 (Moderate & Moderate) |
| Phoenix | 33.448 | -112.067 | 330 | 23.28 | 216.9 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
