# Honduras (HND) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 112,325 km² (1,215,602 grid pixels; `137,862` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (14.8°N, 86.6°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Honduras Thermo-Pluviometric Map](../../outputs_web/hnd/map_4x5.jpg)

![Honduras Climate-Topography Summary](../../outputs_web/hnd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.08°C` to `29.15°C` (median `23.64°C`, mean `23.24°C`, tertiles `T1 = 22.35°C`, `T2 = 24.82°C`).
- **Annual Precipitation (BIO12):** `750.6` to `3,346.6 mm/yr` (median `1,711.5 mm/yr`, mean `1,838.1 mm/yr`, tertiles `P1 = 1471.8 mm/yr`, `P2 = 2011.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,794 m` (median `594 m`, mean `627 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `18.27%` (20,523.1 km²).
- **Empirical Lapse Rate:** `-5.67°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.942` for BIO1 vs elevation, `r = -0.429` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 12,270.92 | 10.92% | 20.78 | 1,304.1 | 1,128.9 |
| 21 | Moderate & Dry | `#F2B980` | 17,805.77 | 15.85% | 23.58 | 1,189.9 | 687.3 |
| 31 | Hot & Dry | `#D95F02` | 7,365.07 | 6.56% | 25.74 | 1,168.0 | 359.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 17,625.21 | 15.69% | 19.60 | 1,690.1 | 1,255.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 10,262.73 | 9.14% | 23.59 | 1,721.9 | 538.1 |
| 32 | Hot & Moderate | `#994D32` | 9,553.72 | 8.51% | 26.73 | 1,764.3 | 151.1 |
| 13 | Cool & Wet | `#1C6BA0` | 7,545.62 | 6.72% | 20.43 | 2,402.9 | 1,019.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 9,373.08 | 8.34% | 23.73 | 2,406.5 | 401.0 |
| 33 | Hot & Wet | `#2E1E36` | 20,523.06 | 18.27% | 25.65 | 2,712.4 | 54.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 29.15 | 1,803.7 | 1 | 13.110 | -87.171 |
| Coldest pixel | 10.08 | 1,787.1 | 2,759 | 14.569 | -88.686 |
| Wettest pixel | 25.65 | 3,346.6 | 72 | 15.145 | -83.971 |
| Driest pixel | 26.68 | 750.6 | 386 | 13.839 | -86.756 |
| Highest pixel | 10.20 | 1,714.5 | 2,794 | 14.541 | -88.700 |
| Lowest pixel | 25.95 | 2,963.0 | -1 | 15.755 | -84.505 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tegucigalpa | 14.104 | -87.219 | 1,034 | 22.20 | 1,197.1 | 11 (Cool & Dry) |
| San Pedro Sula | 15.500 | -88.030 | 90 | 25.35 | 2,133.0 | 33 (Hot & Wet) |
| La Ceiba | 15.763 | -86.797 | 31 | 25.94 | 1,998.7 | 32 (Hot & Moderate) |
| Choluteca | 13.301 | -87.191 | 51 | 28.75 | 1,839.3 | 32 (Hot & Moderate) |
| Comayagua | 14.460 | -87.650 | 557 | 24.20 | 1,080.8 | 21 (Moderate & Dry) |
| Nacaome | 13.530 | -87.490 | 30 | 28.65 | 1,713.1 | 32 (Hot & Moderate) |
| Juticalpa | 14.670 | -86.230 | 429 | 25.46 | 838.0 | 31 (Hot & Dry) |
| Santa Rosa de Copán | 14.770 | -88.780 | 1,128 | 19.87 | 1,576.7 | 12 (Cool & Moderate) |
| La Paz | 14.320 | -87.684 | 692 | 23.79 | 1,217.3 | 21 (Moderate & Dry) |
| Yoro | 15.130 | -87.129 | 660 | 23.83 | 1,148.0 | 21 (Moderate & Dry) |
| Santa Bárbara | 14.919 | -88.236 | 254 | 25.03 | 1,254.7 | 31 (Hot & Dry) |
| Trujillo | 15.910 | -85.960 | 65 | 26.16 | 2,369.1 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
