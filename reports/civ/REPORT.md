# Côte d'Ivoire (CIV) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 321,552 km² (3,897,756 grid pixels; `381,989` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (7.6°N, 5.6°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Côte d'Ivoire Thermo-Pluviometric Map](../../outputs_web/civ/map_4x5.jpg)

![Côte d'Ivoire Climate-Topography Summary](../../outputs_web/civ/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `19.92°C` to `27.95°C` (median `26.30°C`, mean `26.20°C`, tertiles `T1 = 25.95°C`, `T2 = 26.55°C`).
- **Annual Precipitation (BIO12):** `867.7` to `2,439.3 mm/yr` (median `1,244.9 mm/yr`, mean `1,307.3 mm/yr`, tertiles `P1 = 1157.8 mm/yr`, `P2 = 1361.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,325 m` (median `256 m`, mean `259 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `26.39%` (84,870.4 km²).
- **Empirical Lapse Rate:** `-5.15°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.043` for BIO1 vs elevation, `r = -0.095` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,944.20 | 0.60% | 25.72 | 1,105.6 | 404.1 |
| 21 | Moderate & Dry | `#F2B980` | 22,293.85 | 6.93% | 26.36 | 1,102.9 | 257.6 |
| 31 | Hot & Dry | `#D95F02` | 82,946.08 | 25.80% | 26.92 | 1,058.4 | 245.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 20,369.53 | 6.33% | 25.70 | 1,286.8 | 212.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 62,704.58 | 19.50% | 26.30 | 1,253.4 | 302.8 |
| 32 | Hot & Moderate | `#994D32` | 24,110.02 | 7.50% | 26.70 | 1,212.3 | 318.8 |
| 13 | Cool & Wet | `#1C6BA0` | 84,870.40 | 26.39% | 25.38 | 1,646.4 | 218.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 22,185.12 | 6.90% | 26.17 | 1,438.2 | 301.1 |
| 33 | Hot & Wet | `#2E1E36` | 128.61 | 0.04% | 26.57 | 1,382.6 | 354.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.95 | 918.2 | 219 | 9.488 | -2.689 |
| Coldest pixel | 19.92 | 2,257.4 | 1,322 | 7.609 | -8.414 |
| Wettest pixel | 25.54 | 2,439.3 | 57 | 4.497 | -7.421 |
| Driest pixel | 27.73 | 867.7 | 213 | 8.988 | -2.756 |
| Highest pixel | 20.23 | 2,236.2 | 1,325 | 7.598 | -8.427 |
| Lowest pixel | 25.95 | 1,750.5 | 0 | 5.438 | -3.921 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Abidjan | 5.323 | -4.020 | 28 | 25.87 | 1,793.0 | 13 (Cool & Wet) |
| Yamoussoukro | 6.818 | -5.276 | 198 | 26.45 | 1,219.0 | 22 (Moderate & Moderate) |
| Bouaké | 7.690 | -5.030 | 345 | 25.91 | 1,284.2 | 12 (Cool & Moderate) |
| Daloa | 6.890 | -6.450 | 272 | 25.69 | 1,287.3 | 12 (Cool & Moderate) |
| San-Pedro | 4.770 | -6.640 | 4 | 25.75 | 1,467.4 | 13 (Cool & Wet) |
| Korhogo | 9.460 | -5.640 | 375 | 26.49 | 1,219.7 | 22 (Moderate & Moderate) |
| Man | 7.400 | -7.550 | 324 | 25.61 | 1,602.4 | 13 (Cool & Wet) |
| Divo | 5.839 | -5.360 | 156 | 25.48 | 1,274.8 | 12 (Cool & Moderate) |
| Gagnoa | 6.150 | -5.880 | 202 | 25.50 | 1,360.0 | 12 (Cool & Moderate) |
| Soubré | 5.790 | -6.610 | 123 | 25.75 | 1,277.2 | 12 (Cool & Moderate) |
| Abengourou | 6.730 | -3.490 | 187 | 26.15 | 1,243.9 | 22 (Moderate & Moderate) |
| Agboville | 5.940 | -4.280 | 51 | 25.99 | 1,481.2 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
