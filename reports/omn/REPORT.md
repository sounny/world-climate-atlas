# Oman (OMN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 309,150 km² (1,568,662 grid pixels; `389,049` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (20.6°N, 56.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Oman Thermo-Pluviometric Map](../../outputs_web/omn/map_4x5.jpg)

![Oman Climate-Topography Summary](../../outputs_web/omn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.34°C` to `30.05°C` (median `28.05°C`, mean `27.65°C`, tertiles `T1 = 27.45°C`, `T2 = 28.55°C`).
- **Annual Precipitation (BIO12):** `27.5` to `423.4 mm/yr` (median `50.1 mm/yr`, mean `67.9 mm/yr`, tertiles `P1 = 45.8 mm/yr`, `P2 = 63.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,906 m` (median `189 m`, mean `277 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `15.03%` (46,453.5 km²).
- **Empirical Lapse Rate:** `-4.82°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.685` for BIO1 vs elevation, `r = 0.601` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 37,357.88 | 12.08% | 26.44 | 38.1 | 315.6 |
| 21 | Moderate & Dry | `#F2B980` | 37,645.02 | 12.18% | 27.92 | 41.5 | 236.4 |
| 31 | Hot & Dry | `#D95F02` | 28,047.08 | 9.07% | 29.00 | 42.2 | 155.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 24,673.49 | 7.98% | 26.26 | 53.1 | 205.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 31,923.23 | 10.33% | 28.10 | 49.8 | 144.0 |
| 32 | Hot & Moderate | `#994D32` | 46,453.46 | 15.03% | 29.03 | 52.2 | 136.7 |
| 13 | Cool & Wet | `#1C6BA0` | 40,774.63 | 13.19% | 25.18 | 131.4 | 660.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 30,116.61 | 9.74% | 28.08 | 107.6 | 313.9 |
| 33 | Hot & Wet | `#2E1E36` | 32,158.74 | 10.40% | 28.90 | 89.7 | 256.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.05 | 42.9 | 59 | 21.935 | 55.799 |
| Coldest pixel | 13.34 | 201.5 | 2,880 | 23.238 | 57.262 |
| Wettest pixel | 23.12 | 423.4 | 566 | 17.090 | 54.545 |
| Driest pixel | 26.75 | 27.5 | 386 | 17.878 | 54.697 |
| Highest pixel | 13.80 | 202.4 | 2,906 | 23.214 | 57.275 |
| Lowest pixel | 26.33 | 66.3 | -1 | 22.166 | 59.724 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Muscat | 23.585 | 58.378 | 13 | 28.60 | 88.5 | 33 (Hot & Wet) |
| Seeb | 23.680 | 58.182 | 7 | 27.75 | 76.4 | 23 (Moderate & Wet) |
| Salalah | 17.026 | 54.085 | 14 | 25.70 | 140.3 | 13 (Cool & Wet) |
| Suhar | 24.362 | 56.734 | 7 | 27.95 | 94.7 | 23 (Moderate & Wet) |
| Ibri | 23.225 | 56.517 | 361 | 28.85 | 91.4 | 33 (Hot & Wet) |
| Nizwa | 22.926 | 57.531 | 509 | 28.95 | 169.5 | 33 (Hot & Wet) |
| Alayat Samail | 23.303 | 57.978 | 413 | 28.94 | 123.7 | 33 (Hot & Wet) |
| Hilf | 20.656 | 58.877 | 33 | 25.17 | 53.6 | 12 (Cool & Moderate) |
| Mirbat | 16.992 | 54.692 | 7 | 25.63 | 221.2 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
