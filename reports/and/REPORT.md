# Andorra (AND) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 451 km² (2,939,407 grid pixels; `804` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (42.5°N, 1.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Andorra Thermo-Pluviometric Map](../../outputs_web/and/map_4x5.jpg)

![Andorra Climate-Topography Summary](../../outputs_web/and/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-1.24°C` to `10.75°C` (median `2.94°C`, mean `3.49°C`, tertiles `T1 = 1.74°C`, `T2 = 4.51°C`).
- **Annual Precipitation (BIO12):** `790.9` to `1,622.5 mm/yr` (median `1,252.8 mm/yr`, mean `1,195.8 mm/yr`, tertiles `P1 = 1121.5 mm/yr`, `P2 = 1307.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `847 m` to `2,890 m` (median `2,106 m`, mean `2,033 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `27.14%` (122.4 km²).
- **Empirical Lapse Rate:** `-5.78°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.983` for BIO1 vs elevation, `r = 0.804` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3.84 | 0.85% | 1.08 | 1,081.1 | 2,477.5 |
| 21 | Moderate & Dry | `#F2B980` | 24.11 | 5.35% | 3.53 | 1,040.3 | 2,072.8 |
| 31 | Hot & Dry | `#D95F02` | 122.39 | 27.14% | 7.08 | 948.6 | 1,490.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 42.74 | 9.48% | 1.00 | 1,260.0 | 2,431.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 80.35 | 17.82% | 3.03 | 1,238.8 | 2,102.4 |
| 32 | Hot & Moderate | `#994D32` | 27.24 | 6.04% | 5.28 | 1,192.8 | 1,720.4 |
| 13 | Cool & Wet | `#1C6BA0` | 103.76 | 23.01% | 0.59 | 1,390.8 | 2,474.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 45.88 | 10.17% | 2.69 | 1,370.0 | 2,115.8 |
| 33 | Hot & Wet | `#2E1E36` | 0.70 | 0.16% | 4.85 | 1,331.7 | 1,751.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 10.75 | 796.9 | 940 | 42.446 | 1.479 |
| Coldest pixel | -1.24 | 1,579.0 | 2,846 | 42.587 | 1.429 |
| Wettest pixel | -0.47 | 1,622.5 | 2,644 | 42.599 | 1.449 |
| Driest pixel | 10.65 | 790.9 | 1,012 | 42.438 | 1.479 |
| Highest pixel | -0.54 | 1,398.4 | 2,890 | 42.608 | 1.592 |
| Lowest pixel | 10.47 | 795.5 | 848 | 42.436 | 1.473 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Andorra | 42.511 | 1.527 | 1,101 | 9.41 | 866.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
