# Guadeloupe (GLP) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 1,649 km² (1,324,197 grid pixels; `2,313` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.2°N, 61.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Guadeloupe Thermo-Pluviometric Map](../../outputs_web/glp/map_4x5.jpg)

![Guadeloupe Climate-Topography Summary](../../outputs_web/glp/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.36°C` to `26.15°C` (median `25.70°C`, mean `25.16°C`, tertiles `T1 = 25.35°C`, `T2 = 25.84°C`).
- **Annual Precipitation (BIO12):** `1068.3` to `2,487.1 mm/yr` (median `1,768.0 mm/yr`, mean `1,804.8 mm/yr`, tertiles `P1 = 1656.8 mm/yr`, `P2 = 1921.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `1,452 m` (median `62 m`, mean `174 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `17.79%` (293.4 km²).
- **Empirical Lapse Rate:** `-4.37°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.991` for BIO1 vs elevation, `r = 0.167` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 175.83 | 10.66% | 24.26 | 1,468.4 | 368.7 |
| 21 | Moderate & Dry | `#F2B980` | 80.43 | 4.88% | 25.66 | 1,460.1 | 88.7 |
| 31 | Hot & Dry | `#D95F02` | 293.35 | 17.79% | 25.96 | 1,554.3 | 18.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 141.14 | 8.56% | 23.86 | 1,782.4 | 438.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 230.05 | 13.95% | 25.69 | 1,779.6 | 59.0 |
| 32 | Hot & Moderate | `#994D32` | 178.42 | 10.82% | 25.90 | 1,772.5 | 23.9 |
| 13 | Cool & Wet | `#1C6BA0` | 231.89 | 14.06% | 23.62 | 2,169.2 | 478.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 239.88 | 14.55% | 25.62 | 2,093.3 | 73.9 |
| 33 | Hot & Wet | `#2E1E36` | 77.84 | 4.72% | 25.92 | 2,079.9 | 21.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,516.4 | 0 | 16.514 | -61.465 |
| Coldest pixel | 19.36 | 2,220.4 | 1,396 | 16.046 | -61.663 |
| Wettest pixel | 25.35 | 2,487.1 | 143 | 15.930 | -61.229 |
| Driest pixel | 26.15 | 1,068.3 | 4 | 16.258 | -61.806 |
| Highest pixel | 19.59 | 2,202.3 | 1,452 | 16.045 | -61.664 |
| Lowest pixel | 26.06 | 1,769.5 | -2 | 16.172 | -61.119 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Pointe-à-Pitre | 16.241 | -61.533 | 5 | 25.90 | 1,635.9 | 31 (Hot & Dry) |
| Basse-terre | 16.010 | -61.706 | 270 | 24.64 | 1,565.9 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
