# United States (USA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 9,489,091 km² (3,071,595 grid pixels; `100,000` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (CONUS, Alaska & Hawaii insets)  
**Boundaries:** GADM 4.1 ADM0/ADM1 (CONUS + Alaska + Hawaii insets)

---

## Visual Plates

![United States Thermo-Pluviometric Map](../../outputs_web/usa/map_4x5.jpg)

![United States Climate-Topography Summary](../../outputs_web/usa/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-32.38°C` to `26.52°C` (median `9.76°C`, mean `9.23°C`, tertiles `T1 = 7.11°C`, `T2 = 13.00°C`).
- **Annual Precipitation (BIO12):** `67.3` to `6,536.9 mm/yr` (median `771.0 mm/yr`, mean `877.0 mm/yr`, tertiles `P1 = 529.2 mm/yr`, `P2 = 1040.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-85 m` to `5,830 m` (median `428 m`, mean `721 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.39%` (1,745,212.5 km²).
- **Empirical Lapse Rate:** `-3.92°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.152` for BIO1 vs elevation, `r = -0.229` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 997,776.22 | 10.51% | 0.44 | 394.5 | 1,092.0 |
| 21 | Moderate & Dry | `#F2B980` | 1,325,600.72 | 13.97% | 9.74 | 348.8 | 1,430.2 |
| 31 | Hot & Dry | `#D95F02` | 839,653.24 | 8.85% | 17.35 | 310.6 | 965.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,508,072.88 | 15.89% | 0.23 | 739.5 | 765.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,076,786.19 | 11.35% | 9.64 | 833.4 | 482.6 |
| 32 | Hot & Moderate | `#994D32` | 578,165.61 | 6.09% | 17.67 | 754.7 | 431.2 |
| 13 | Cool & Wet | `#1C6BA0` | 657,179.47 | 6.93% | 1.59 | 2,122.1 | 849.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 760,643.72 | 8.02% | 10.46 | 1,356.7 | 397.4 |
| 33 | Hot & Wet | `#2E1E36` | 1,745,212.51 | 18.39% | 17.01 | 1,335.1 | 150.0 |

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
| Washington,  D.C. | 38.901 | -77.011 | 19 | 13.93 | 1,054.1 | 33 (Hot & Wet) |
| New York | 40.722 | -73.996 | 12 | 12.26 | 1,196.3 | 23 (Moderate & Wet) |
| Los Angeles | 34.049 | -118.232 | 78 | 17.86 | 424.5 | 31 (Hot & Dry) |
| Chicago | 41.848 | -87.635 | 181 | 10.25 | 1,078.3 | 23 (Moderate & Wet) |
| Miami | 25.790 | -80.226 | 4 | 24.35 | 1,518.7 | 33 (Hot & Wet) |
| Philadelphia | 39.946 | -75.180 | 20 | 13.03 | 1,215.7 | 33 (Hot & Wet) |
| Dallas | 32.772 | -96.795 | 133 | 18.93 | 940.8 | 32 (Hot & Moderate) |
| Atlanta | 33.739 | -84.368 | 306 | 16.28 | 1,348.7 | 33 (Hot & Wet) |
| Boston | 42.332 | -71.072 | 14 | 10.30 | 1,240.1 | 23 (Moderate & Wet) |
| Houston | 29.741 | -95.348 | 14 | 20.55 | 1,381.3 | 33 (Hot & Wet) |
| Detroit | 42.334 | -83.051 | 184 | 9.88 | 962.7 | 22 (Moderate & Moderate) |
| Phoenix | 33.448 | -112.067 | 330 | 23.28 | 216.9 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
