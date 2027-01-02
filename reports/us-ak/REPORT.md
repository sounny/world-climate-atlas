# Alaska (US-AK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 1,511,420 km² (680,859 grid pixels; `4,079,676` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 152.2°W, parallels 55°/69°)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![Alaska Thermo-Pluviometric Map](../../outputs_web/us-ak/map_4x5.jpg)

![Alaska Climate-Topography Summary](../../outputs_web/us-ak/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-32.38°C` to `8.21°C` (median `-3.86°C`, mean `-3.96°C`, tertiles `T1 = -5.53°C`, `T2 = -1.81°C`).
- **Annual Precipitation (BIO12):** `150.6` to `6,536.9 mm/yr` (median `716.9 mm/yr`, mean `1,122.5 mm/yr`, tertiles `P1 = 590.9 mm/yr`, `P2 = 877.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-4 m` to `5,830 m` (median `293 m`, mean `455 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `21.41%` (323,630.8 km²).
- **Empirical Lapse Rate:** `-4.23°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.407` for BIO1 vs elevation, `r = 0.173` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 22,782 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 294,867.88 | 19.51% | -9.61 | 416.0 | 448.6 |
| 21 | Moderate & Dry | `#F2B980` | 189,206.39 | 12.52% | -4.10 | 470.3 | 346.9 |
| 31 | Hot & Dry | `#D95F02` | 19,732.45 | 1.31% | -1.31 | 502.3 | 293.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 129,358.63 | 8.56% | -8.13 | 704.0 | 748.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 214,004.59 | 14.16% | -3.64 | 707.5 | 352.4 |
| 32 | Hot & Moderate | `#994D32` | 160,443.51 | 10.62% | -0.81 | 747.7 | 111.6 |
| 13 | Cool & Wet | `#1C6BA0` | 79,580.21 | 5.27% | -8.25 | 1,733.0 | 1,527.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 100,595.74 | 6.66% | -3.38 | 1,950.1 | 862.3 |
| 33 | Hot & Wet | `#2E1E36` | 323,630.77 | 21.41% | 1.87 | 2,405.6 | 264.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 8.21 | 2,452.9 | 2 | 54.763 | -133.520 |
| Coldest pixel | -32.39 | 2,347.6 | 5,830 | 63.080 | -151.009 |
| Wettest pixel | -8.73 | 6,536.9 | 1,880 | 60.239 | -140.213 |
| Driest pixel | -10.65 | 150.6 | 1 | 70.559 | -149.559 |
| Highest pixel | -32.39 | 2,347.6 | 5,830 | 63.080 | -151.009 |
| Lowest pixel | -10.75 | 225.4 | -4 | 70.300 | -148.524 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Anchorage | 61.214 | -149.887 | 26 | 2.61 | 673.8 | 32 (Hot & Moderate) |
| Fairbanks | 64.837 | -147.711 | 136 | -1.22 | 498.1 | 31 (Hot & Dry) |
| Juneau | 58.303 | -134.401 | 4 | 3.78 | 2,888.7 | 33 (Hot & Wet) |
| Palmer | 61.600 | -149.113 | 75 | 2.18 | 667.2 | 32 (Hot & Moderate) |
| Kodiak | 57.790 | -152.407 | 17 | 4.91 | 2,885.3 | 33 (Hot & Wet) |
| Ketchikan | 55.356 | -131.664 | 63 | 6.17 | 3,664.5 | 33 (Hot & Wet) |
| Sitka | 57.060 | -135.327 | 1 | 6.52 | 3,496.7 | 33 (Hot & Wet) |
| Wasilla | 61.582 | -149.439 | 111 | 1.73 | 666.6 | 32 (Hot & Moderate) |
| Kenai | 60.554 | -151.258 | 1 | 3.63 | 679.2 | 32 (Hot & Moderate) |
| Homer | 59.643 | -151.548 | 21 | 3.04 | 988.1 | 33 (Hot & Wet) |
| Bethel | 60.793 | -161.756 | 3 | -0.44 | 752.3 | 32 (Hot & Moderate) |
| Utqiaġvik | 71.291 | -156.789 | 7 | -10.65 | 209.9 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
