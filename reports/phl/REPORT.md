# Philippines (PHL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 296,845 km² (539,312 grid pixels; `374,449` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (11.7°N, 122.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Philippines Thermo-Pluviometric Map](../../outputs_web/phl/map_4x5.jpg)

![Philippines Climate-Topography Summary](../../outputs_web/phl/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.15°C` to `28.45°C` (median `26.25°C`, mean `25.44°C`, tertiles `T1 = 25.36°C`, `T2 = 26.75°C`).
- **Annual Precipitation (BIO12):** `997.0` to `6,550.7 mm/yr` (median `2,649.1 mm/yr`, mean `2,772.1 mm/yr`, tertiles `P1 = 2297.9 mm/yr`, `P2 = 3022.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-128 m` to `2,786 m` (median `172 m`, mean `323 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `16.31%` (48,407.9 km²).
- **Empirical Lapse Rate:** `-5.85°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.980` for BIO1 vs elevation, `r = 0.268` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 820 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 15,630.13 | 5.27% | 23.85 | 1,942.6 | 604.0 |
| 21 | Moderate & Dry | `#F2B980` | 34,910.62 | 11.76% | 26.25 | 1,903.7 | 165.3 |
| 31 | Hot & Dry | `#D95F02` | 48,407.90 | 16.31% | 27.23 | 1,872.5 | 44.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 35,015.75 | 11.80% | 22.89 | 2,702.8 | 761.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 33,155.90 | 11.17% | 26.17 | 2,642.2 | 189.2 |
| 32 | Hot & Moderate | `#994D32` | 30,776.46 | 10.37% | 27.09 | 2,606.7 | 49.4 |
| 13 | Cool & Wet | `#1C6BA0` | 48,302.77 | 16.27% | 22.77 | 3,780.3 | 775.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 30,743.43 | 10.36% | 26.15 | 3,811.6 | 182.4 |
| 33 | Hot & Wet | `#2E1E36` | 19,902.46 | 6.70% | 27.04 | 3,676.0 | 47.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.45 | 1,329.7 | 40 | 7.233 | 124.723 |
| Coldest pixel | 10.15 | 3,040.8 | 2,752 | 16.598 | 120.905 |
| Wettest pixel | 24.96 | 6,550.7 | 510 | 7.404 | 125.959 |
| Driest pixel | 26.93 | 997.0 | 21 | 5.772 | 125.191 |
| Highest pixel | 10.16 | 2,992.0 | 2,786 | 16.598 | 120.898 |
| Lowest pixel | 26.68 | 2,557.4 | -128 | 12.100 | 121.371 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Manila | 14.606 | 120.980 | 10 | 27.75 | 2,057.4 | 31 (Hot & Dry) |
| Davao | 7.112 | 125.628 | 17 | 27.15 | 1,857.5 | 31 (Hot & Dry) |
| Cagayan de Oro | 8.451 | 124.685 | 178 | 26.39 | 2,055.5 | 21 (Moderate & Dry) |
| General Santos | 6.111 | 125.175 | 8 | 27.20 | 1,038.3 | 31 (Hot & Dry) |
| Bacolod | 10.632 | 122.982 | 42 | 27.25 | 2,558.9 | 32 (Hot & Moderate) |
| Cebu | 10.322 | 123.898 | 38 | 27.42 | 1,746.3 | 31 (Hot & Dry) |
| Zamboanga | 6.922 | 122.078 | 11 | 26.95 | 1,731.8 | 31 (Hot & Dry) |
| Naga | 13.619 | 123.181 | 5 | 27.35 | 2,749.7 | 32 (Hot & Moderate) |
| Iligan | 8.171 | 124.215 | 217 | 26.20 | 1,686.4 | 21 (Moderate & Dry) |
| Baguio | 16.430 | 120.570 | 1,363 | 19.59 | 3,963.9 | 13 (Cool & Wet) |
| Batangas | 13.782 | 121.022 | 8 | 26.95 | 1,642.7 | 31 (Hot & Dry) |
| Iloilo | 10.705 | 122.545 | 4 | 27.35 | 2,042.4 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
