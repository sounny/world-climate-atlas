# China (CHN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 9,391,501 km² (2,441,654 grid pixels; `13,746,555` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Albers Equal-Area Conic (lon 103.9°E, parallels 24°/48°)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![China Thermo-Pluviometric Map](../../outputs_web/chn/map_4x5.jpg)

![China Climate-Topography Summary](../../outputs_web/chn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-26.45°C` to `25.86°C` (median `7.57°C`, mean `6.77°C`, tertiles `T1 = 2.71°C`, `T2 = 12.25°C`).
- **Annual Precipitation (BIO12):** `10.7` to `6,381.5 mm/yr` (median `583.7 mm/yr`, mean `762.4 mm/yr`, tertiles `P1 = 419.9 mm/yr`, `P2 = 858.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-154 m` to `8,036 m` (median `1,154 m`, mean `1,830 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `23.78%` (2,233,428.4 km²).
- **Empirical Lapse Rate:** `-4.67°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.790` for BIO1 vs elevation, `r = -0.182` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 911,739.31 | 9.71% | -2.94 | 312.2 | 3,694.2 |
| 21 | Moderate & Dry | `#F2B980` | 1,752,182.34 | 18.66% | 7.60 | 184.0 | 1,312.6 |
| 31 | Hot & Dry | `#D95F02` | 466,579.87 | 4.97% | 12.93 | 46.0 | 1,009.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,642,914.70 | 17.49% | -3.62 | 594.9 | 3,384.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,057,089.72 | 11.26% | 6.69 | 586.7 | 900.4 |
| 32 | Hot & Moderate | `#994D32` | 430,493.24 | 4.58% | 14.43 | 650.2 | 342.2 |
| 13 | Cool & Wet | `#1C6BA0` | 575,847.50 | 6.13% | -4.02 | 1,190.0 | 4,398.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 321,225.61 | 3.42% | 8.27 | 1,333.7 | 1,962.9 |
| 33 | Hot & Wet | `#2E1E36` | 2,233,428.41 | 23.78% | 17.57 | 1,585.1 | 548.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.86 | 1,014.4 | 399 | 23.193 | 102.931 |
| Coldest pixel | -26.45 | 777.8 | 7,038 | 35.758 | 76.668 |
| Wettest pixel | -8.19 | 6,381.5 | 4,587 | 27.910 | 92.663 |
| Driest pixel | 15.65 | 10.7 | 80 | 42.731 | 92.167 |
| Highest pixel | -21.68 | 2,351.0 | 8,036 | 27.995 | 86.930 |
| Lowest pixel | 16.72 | 16.5 | -154 | 42.665 | 89.261 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Beijing | 39.902 | 116.394 | 46 | 12.99 | 558.9 | 32 (Hot & Moderate) |
| Shanghai | 31.218 | 121.435 | 6 | 16.55 | 1,478.4 | 33 (Hot & Wet) |
| Guangzhou | 23.125 | 113.262 | 15 | 22.94 | 2,072.8 | 33 (Hot & Wet) |
| Shenzhen | 22.548 | 114.061 | 14 | 23.05 | 2,186.6 | 33 (Hot & Wet) |
| Wuhan | 30.582 | 114.268 | 29 | 17.44 | 1,547.6 | 33 (Hot & Wet) |
| Hong Kong | 22.307 | 114.183 | 13 | 23.06 | 2,068.1 | 33 (Hot & Wet) |
| Tianjin | 39.083 | 117.197 | 5 | 13.25 | 540.8 | 32 (Hot & Moderate) |
| Chongqing | 29.567 | 106.593 | 243 | 18.96 | 1,163.1 | 33 (Hot & Wet) |
| Shenyeng | 41.807 | 123.448 | 54 | 8.78 | 715.6 | 22 (Moderate & Moderate) |
| Dongguan | 23.021 | 113.751 | 19 | 22.96 | 2,154.4 | 33 (Hot & Wet) |
| Chengdu | 30.672 | 104.068 | 503 | 17.24 | 990.9 | 33 (Hot & Wet) |
| Xian | 34.277 | 108.893 | 404 | 15.35 | 644.1 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
