# Malaysia (MYS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 330,363 km² (421,869 grid pixels; `394,155` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (3.8°N, 109.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Malaysia Thermo-Pluviometric Map](../../outputs_web/mys/map_4x5.jpg)

![Malaysia Climate-Topography Summary](../../outputs_web/mys/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `2.67°C` to `27.75°C` (median `25.98°C`, mean `25.26°C`, tertiles `T1 = 25.23°C`, `T2 = 26.35°C`).
- **Annual Precipitation (BIO12):** `1404.4` to `6,552.7 mm/yr` (median `3,091.8 mm/yr`, mean `3,282.9 mm/yr`, tertiles `P1 = 2665.7 mm/yr`, `P2 = 3633.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `3,856 m` (median `123 m`, mean `277 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `17.28%` (57,082.0 km²).
- **Empirical Lapse Rate:** `-5.95°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.981` for BIO1 vs elevation, `r = 0.284` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 1,936 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 20,286.02 | 6.14% | 23.99 | 2,318.0 | 548.0 |
| 21 | Moderate & Dry | `#F2B980` | 32,752.85 | 9.91% | 25.91 | 2,341.3 | 168.2 |
| 31 | Hot & Dry | `#D95F02` | 57,081.98 | 17.28% | 26.87 | 2,255.6 | 47.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 38,011.32 | 11.51% | 22.66 | 3,113.7 | 743.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 32,761.47 | 9.92% | 25.96 | 3,107.9 | 107.4 |
| 32 | Hot & Moderate | `#994D32` | 39,348.06 | 11.91% | 26.65 | 3,108.9 | 27.1 |
| 13 | Cool & Wet | `#1C6BA0` | 51,823.51 | 15.69% | 23.08 | 4,748.3 | 655.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 41,408.38 | 12.53% | 25.86 | 4,239.6 | 121.8 |
| 33 | Hot & Wet | `#2E1E36` | 16,888.96 | 5.11% | 26.57 | 4,023.4 | 15.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.75 | 2,464.2 | 4 | 5.702 | 100.486 |
| Coldest pixel | 2.66 | 3,496.2 | 3,376 | 6.078 | 116.565 |
| Wettest pixel | 23.83 | 6,552.7 | 568 | 1.980 | 113.999 |
| Driest pixel | 25.54 | 1,404.4 | 394 | 5.240 | 116.548 |
| Highest pixel | 2.96 | 3,527.9 | 3,856 | 6.078 | 116.557 |
| Lowest pixel | 27.25 | 2,667.4 | -3 | 2.961 | 101.573 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kuala Lumpur | 3.140 | 101.689 | 39 | 26.65 | 2,932.0 | 32 (Hot & Moderate) |
| George Town | 5.414 | 100.329 | 7 | 27.55 | 2,523.7 | 31 (Hot & Dry) |
| Kelang | 3.043 | 101.447 | 14 | 27.29 | 2,561.4 | 31 (Hot & Dry) |
| Johor Bahru | 1.482 | 103.728 | 24 | 26.61 | 2,518.7 | 31 (Hot & Dry) |
| Malacca | 2.206 | 102.246 | 5 | 27.09 | 2,186.6 | 31 (Hot & Dry) |
| Ipoh | 4.600 | 101.065 | 48 | 26.85 | 2,618.0 | 31 (Hot & Dry) |
| Kuching | 1.530 | 110.330 | 8 | 26.39 | 4,651.2 | 33 (Hot & Wet) |
| Kota Kinabalu | 5.980 | 116.110 | 26 | 27.05 | 2,519.2 | 31 (Hot & Dry) |
| Kota Baharu | 6.120 | 102.230 | 5 | 26.95 | 2,980.7 | 32 (Hot & Moderate) |
| Shah Alam | 3.067 | 101.550 | 15 | 27.23 | 2,796.4 | 32 (Hot & Moderate) |
| Sandakan | 5.843 | 118.108 | 32 | 26.69 | 3,471.8 | 32 (Hot & Moderate) |
| Seremban | 2.711 | 101.940 | 58 | 26.59 | 2,484.4 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
