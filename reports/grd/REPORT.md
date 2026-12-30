# Grenada (GRD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 360 km² (573,085 grid pixels; `579` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.2°N, 61.7°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Grenada Thermo-Pluviometric Map](../../outputs_web/grd/map_4x5.jpg)

![Grenada Climate-Topography Summary](../../outputs_web/grd/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.16°C` to `26.35°C` (median `25.72°C`, mean `25.46°C`, tertiles `T1 = 25.29°C`, `T2 = 26.01°C`).
- **Annual Precipitation (BIO12):** `1486.6` to `2,229.5 mm/yr` (median `1,898.4 mm/yr`, mean `1,894.4 mm/yr`, tertiles `P1 = 1779.3 mm/yr`, `P2 = 2056.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `823 m` (median `131 m`, mean `184 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `16.59%` (59.7 km²).
- **Empirical Lapse Rate:** `-3.35°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.979` for BIO1 vs elevation, `r = 0.360` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 17.93 | 4.99% | 24.85 | 1,699.1 | 312.1 |
| 21 | Moderate & Dry | `#F2B980` | 42.27 | 11.76% | 25.69 | 1,615.6 | 138.4 |
| 31 | Hot & Dry | `#D95F02` | 59.66 | 16.59% | 26.21 | 1,596.4 | 33.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 43.86 | 12.20% | 24.34 | 1,928.8 | 415.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 37.94 | 10.55% | 25.76 | 1,902.1 | 122.8 |
| 32 | Hot & Moderate | `#994D32` | 38.06 | 10.58% | 26.17 | 1,899.9 | 33.9 |
| 13 | Cool & Wet | `#1C6BA0` | 58.07 | 16.15% | 24.49 | 2,164.3 | 384.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 39.65 | 11.03% | 25.66 | 2,164.2 | 136.3 |
| 33 | Hot & Wet | `#2E1E36` | 22.15 | 6.16% | 26.16 | 2,106.1 | 34.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.35 | 1,832.7 | 28 | 12.539 | -61.386 |
| Coldest pixel | 23.16 | 2,127.7 | 635 | 12.162 | -61.679 |
| Wettest pixel | 24.75 | 2,229.5 | 367 | 12.154 | -61.654 |
| Driest pixel | 26.26 | 1,486.6 | 0 | 12.037 | -61.755 |
| Highest pixel | 23.26 | 2,155.0 | 823 | 12.162 | -61.675 |
| Lowest pixel | 26.31 | 1,727.1 | -2 | 12.313 | -61.583 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Saint George's | 12.053 | -61.742 | 97 | 26.07 | 1,512.3 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
