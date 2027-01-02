# Dominican Republic (DOM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 48,093 km² (1,918,051 grid pixels; `60,664` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.9°N, 70.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Dominican Republic Thermo-Pluviometric Map](../../outputs_web/dom/map_4x5.jpg)

![Dominican Republic Climate-Topography Summary](../../outputs_web/dom/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.06°C` to `27.95°C` (median `24.83°C`, mean `23.84°C`, tertiles `T1 = 23.93°C`, `T2 = 25.47°C`).
- **Annual Precipitation (BIO12):** `462.4` to `2,665.5 mm/yr` (median `1,555.8 mm/yr`, mean `1,544.9 mm/yr`, tertiles `P1 = 1300.8 mm/yr`, `P2 = 1780.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-37 m` to `3,080 m` (median `194 m`, mean `399 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `20.30%` (9,763.1 km²).
- **Empirical Lapse Rate:** `-6.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.978` for BIO1 vs elevation, `r = 0.235` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,264.13 | 6.79% | 21.45 | 1,070.6 | 866.6 |
| 21 | Moderate & Dry | `#F2B980` | 3,003.84 | 6.25% | 24.75 | 1,021.6 | 334.1 |
| 31 | Hot & Dry | `#D95F02` | 9,763.08 | 20.30% | 26.36 | 995.3 | 70.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,779.43 | 9.94% | 21.05 | 1,572.1 | 895.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,232.21 | 12.96% | 24.88 | 1,566.3 | 178.9 |
| 32 | Hot & Moderate | `#994D32` | 5,019.39 | 10.44% | 25.78 | 1,500.6 | 57.1 |
| 13 | Cool & Wet | `#1C6BA0` | 7,987.49 | 16.61% | 20.02 | 2,073.7 | 985.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 6,794.97 | 14.13% | 24.70 | 2,077.7 | 156.9 |
| 33 | Hot & Wet | `#2E1E36` | 1,248.63 | 2.60% | 25.70 | 2,024.7 | 24.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.95 | 728.7 | -37 | 18.546 | -71.837 |
| Coldest pixel | 8.06 | 2,160.0 | 3,006 | 19.029 | -71.004 |
| Wettest pixel | 24.78 | 2,665.5 | 214 | 19.238 | -69.245 |
| Driest pixel | 26.85 | 462.4 | 14 | 17.770 | -71.689 |
| Highest pixel | 8.55 | 2,154.4 | 3,080 | 19.032 | -71.006 |
| Lowest pixel | 27.84 | 686.5 | -37 | 18.502 | -71.808 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Santo Domingo | 18.471 | -69.930 | 57 | 25.34 | 1,711.3 | 22 (Moderate & Moderate) |
| Santiago | 19.500 | -70.670 | 238 | 24.89 | 1,257.9 | 21 (Moderate & Dry) |
| San Pedro de Macorís | 18.450 | -69.300 | 4 | 26.15 | 1,306.9 | 32 (Hot & Moderate) |
| La Romana | 18.417 | -68.967 | 11 | 26.52 | 1,120.5 | 31 (Hot & Dry) |
| La Vega | 19.217 | -70.517 | 92 | 25.05 | 1,517.8 | 22 (Moderate & Moderate) |
| San Cristóbal | 18.416 | -70.109 | 43 | 25.30 | 1,546.4 | 22 (Moderate & Moderate) |
| San Francisco de Macorís | 19.300 | -70.250 | 120 | 24.67 | 1,552.3 | 22 (Moderate & Moderate) |
| Higuey | 18.616 | -68.708 | 99 | 25.65 | 1,377.3 | 32 (Hot & Moderate) |
| Puerto Plata | 19.790 | -70.690 | 44 | 25.83 | 1,684.0 | 32 (Hot & Moderate) |
| Barahona | 18.200 | -71.100 | 29 | 26.08 | 970.4 | 31 (Hot & Dry) |
| Bonao | 18.942 | -70.409 | 174 | 24.45 | 1,962.2 | 23 (Moderate & Wet) |
| San Juan | 18.809 | -71.231 | 416 | 24.35 | 883.2 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
