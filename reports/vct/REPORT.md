# Saint Vincent and the Grenadines (VCT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 398 km² (302,144 grid pixels; `651` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.2°N, 61.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Saint Vincent and the Grenadines Thermo-Pluviometric Map](../../outputs_web/vct/map_4x5.jpg)

![Saint Vincent and the Grenadines Climate-Topography Summary](../../outputs_web/vct/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `21.06°C` to `26.45°C` (median `25.24°C`, mean `24.94°C`, tertiles `T1 = 24.55°C`, `T2 = 25.75°C`).
- **Annual Precipitation (BIO12):** `1682.3` to `2,571.4 mm/yr` (median `2,141.2 mm/yr`, mean `2,154.4 mm/yr`, tertiles `P1 = 1947.3 mm/yr`, `P2 = 2371.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `1,200 m` (median `217 m`, mean `285 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.20%` (76.4 km²).
- **Empirical Lapse Rate:** `-4.19°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.984` for BIO1 vs elevation, `r = 0.423` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 7.13 | 1.79% | 24.15 | 1,886.7 | 466.0 |
| 21 | Moderate & Dry | `#F2B980` | 49.11 | 12.34% | 25.27 | 1,842.6 | 214.0 |
| 31 | Hot & Dry | `#D95F02` | 76.37 | 19.20% | 26.12 | 1,827.0 | 54.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 65.94 | 16.58% | 23.61 | 2,183.7 | 559.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 37.86 | 9.52% | 25.12 | 2,113.7 | 236.7 |
| 32 | Hot & Moderate | `#994D32` | 28.80 | 7.24% | 26.05 | 2,107.9 | 63.0 |
| 13 | Cool & Wet | `#1C6BA0` | 59.54 | 14.97% | 23.35 | 2,489.2 | 606.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 45.63 | 11.47% | 25.22 | 2,498.9 | 215.8 |
| 33 | Hot & Wet | `#2E1E36` | 27.43 | 6.90% | 25.99 | 2,428.3 | 58.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.45 | 1,875.9 | 0 | 12.729 | -61.304 |
| Coldest pixel | 21.06 | 2,369.1 | 1,064 | 13.346 | -61.179 |
| Wettest pixel | 23.78 | 2,571.4 | 559 | 13.262 | -61.162 |
| Driest pixel | 26.25 | 1,682.3 | 5 | 13.155 | -61.246 |
| Highest pixel | 21.31 | 2,370.3 | 1,200 | 13.348 | -61.178 |
| Lowest pixel | 26.27 | 1,919.7 | -4 | 12.887 | -61.181 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kingstown | 13.156 | -61.220 | 50 | 25.95 | 1,766.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
