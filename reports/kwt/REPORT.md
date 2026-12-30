# Kuwait (KWT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 17,425 km² (2,472,634 grid pixels; `24,076` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (29.4°N, 47.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Kuwait Thermo-Pluviometric Map](../../outputs_web/kwt/map_4x5.jpg)

![Kuwait Climate-Topography Summary](../../outputs_web/kwt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.65°C` to `26.75°C` (median `25.85°C`, mean `25.83°C`, tertiles `T1 = 25.65°C`, `T2 = 26.15°C`).
- **Annual Precipitation (BIO12):** `103.4` to `150.9 mm/yr` (median `119.9 mm/yr`, mean `122.1 mm/yr`, tertiles `P1 = 117.2 mm/yr`, `P2 = 123.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-7 m` to `292 m` (median `108 m`, mean `115 m`).
- **Dominant Bivariate Class:** **Cool & Moderate (Class 12)** covers `20.67%` (3,601.9 km²).
- **Empirical Lapse Rate:** `-3.43°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.837` for BIO1 vs elevation, `r = -0.328` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,374.37 | 7.89% | 25.20 | 115.0 | 183.4 |
| 21 | Moderate & Dry | `#F2B980` | 2,135.51 | 12.26% | 25.85 | 113.1 | 128.0 |
| 31 | Hot & Dry | `#D95F02` | 2,298.49 | 13.19% | 26.29 | 111.4 | 53.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 3,601.89 | 20.67% | 25.25 | 120.0 | 200.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,468.51 | 8.43% | 25.82 | 120.5 | 144.9 |
| 32 | Hot & Moderate | `#994D32` | 737.98 | 4.24% | 26.35 | 119.8 | 67.7 |
| 13 | Cool & Wet | `#1C6BA0` | 276.69 | 1.59% | 25.53 | 127.2 | 63.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 2,759.78 | 15.84% | 25.90 | 130.1 | 90.7 |
| 33 | Hot & Wet | `#2E1E36` | 2,771.92 | 15.91% | 26.34 | 137.3 | 34.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.75 | 109.5 | 4 | 29.396 | 47.705 |
| Coldest pixel | 24.65 | 114.3 | 278 | 29.187 | 46.721 |
| Wettest pixel | 26.55 | 150.9 | 10 | 30.030 | 47.912 |
| Driest pixel | 26.25 | 103.4 | 3 | 29.326 | 47.879 |
| Highest pixel | 24.65 | 115.4 | 292 | 29.099 | 46.639 |
| Lowest pixel | 26.43 | 113.5 | -7 | 28.631 | 48.355 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kuwait City | 29.372 | 47.976 | 13 | 25.75 | 106.7 | 21 (Moderate & Dry) |
| Al Jahra | 29.337 | 47.658 | 37 | 26.50 | 110.6 | 31 (Hot & Dry) |
| Hawalli | 29.333 | 48.000 | 25 | 25.65 | 109.2 | 21 (Moderate & Dry) |
| Al Ahmadi | 29.077 | 48.084 | 73 | 25.82 | 119.6 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
