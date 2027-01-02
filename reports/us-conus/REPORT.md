# United States (Lower 48) (US-CONUS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 7,806,044 km² (2,248,282 grid pixels; `11,833,813` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 96.0°W, parallels 30°/46°)  
**Boundaries:** GADM 4.1 ADM1 (Contiguous US, 48 states + DC)

---

## Visual Plates

![United States (Lower 48) Thermo-Pluviometric Map](../../outputs_web/us-conus/map_4x5.jpg)

![United States (Lower 48) Climate-Topography Summary](../../outputs_web/us-conus/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-12.98°C` to `26.52°C` (median `11.33°C`, mean `11.80°C`, tertiles `T1 = 8.91°C`, `T2 = 14.24°C`).
- **Annual Precipitation (BIO12):** `67.3` to `5,335.5 mm/yr` (median `781.2 mm/yr`, mean `826.7 mm/yr`, tertiles `P1 = 501.3 mm/yr`, `P2 = 1075.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-85 m` to `4,038 m` (median `479 m`, mean `783 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `17.95%` (1,401,495.3 km²).
- **Empirical Lapse Rate:** `-5.06°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.538` for BIO1 vs elevation, `r = -0.521` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,041,281.78 | 13.34% | 6.65 | 369.8 | 1,477.1 |
| 21 | Moderate & Dry | `#F2B980` | 921,862.21 | 11.81% | 11.25 | 324.4 | 1,461.4 |
| 31 | Hot & Dry | `#D95F02` | 638,869.57 | 8.18% | 18.33 | 293.1 | 884.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,144,726.67 | 14.66% | 5.60 | 744.6 | 1,014.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 895,634.69 | 11.47% | 11.02 | 842.8 | 509.4 |
| 32 | Hot & Moderate | `#994D32` | 561,652.20 | 7.20% | 18.18 | 750.3 | 417.2 |
| 13 | Cool & Wet | `#1C6BA0` | 416,005.11 | 5.33% | 5.66 | 1,469.6 | 918.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 784,516.67 | 10.05% | 12.06 | 1,327.1 | 340.2 |
| 33 | Hot & Wet | `#2E1E36` | 1,401,495.26 | 17.95% | 17.72 | 1,356.1 | 115.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.53 | 81.4 | -69 | 36.372 | -116.915 |
| Coldest pixel | -12.98 | 4,473.5 | 3,650 | 46.857 | -121.763 |
| Wettest pixel | 5.35 | 5,335.5 | 828 | 47.482 | -123.731 |
| Driest pixel | 23.95 | 67.3 | -38 | 32.890 | -115.488 |
| Highest pixel | -5.22 | 999.5 | 4,038 | 39.239 | -106.168 |
| Lowest pixel | 26.25 | 101.0 | -85 | 36.241 | -116.792 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Washington, D.C. | 38.901 | -77.011 | 19 | 13.93 | 1,054.1 | 22 (Moderate & Moderate) |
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
