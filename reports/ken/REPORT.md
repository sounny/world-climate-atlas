# Kenya (KEN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 586,067 km² (3,014,899 grid pixels; `689,025` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (0.6°N, 37.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Kenya Thermo-Pluviometric Map](../../outputs_web/ken/map_4x5.jpg)

![Kenya Climate-Topography Summary](../../outputs_web/ken/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `1.14°C` to `32.34°C` (median `26.45°C`, mean `25.08°C`, tertiles `T1 = 24.66°C`, `T2 = 27.52°C`).
- **Annual Precipitation (BIO12):** `129.4` to `4,827.2 mm/yr` (median `540.6 mm/yr`, mean `677.6 mm/yr`, tertiles `P1 = 441.9 mm/yr`, `P2 = 685.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `4,884 m` (median `587 m`, mean `786 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.75%` (150,930.4 km²).
- **Empirical Lapse Rate:** `-5.99°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.923` for BIO1 vs elevation, `r = 0.681` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,659.20 | 0.62% | 23.52 | 399.8 | 1,135.9 |
| 21 | Moderate & Dry | `#F2B980` | 40,858.69 | 6.97% | 26.59 | 391.7 | 591.6 |
| 31 | Hot & Dry | `#D95F02` | 150,837.68 | 25.74% | 28.77 | 333.9 | 379.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 40,765.96 | 6.96% | 22.11 | 580.7 | 1,246.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 110,145.39 | 18.79% | 26.36 | 545.6 | 503.6 |
| 32 | Hot & Moderate | `#994D32` | 44,444.21 | 7.58% | 28.16 | 515.1 | 304.8 |
| 13 | Cool & Wet | `#1C6BA0` | 150,930.40 | 25.75% | 19.69 | 1,209.6 | 1,600.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 44,351.30 | 7.57% | 26.10 | 901.6 | 305.3 |
| 33 | Hot & Wet | `#2E1E36` | 74.06 | 0.01% | 27.98 | 716.3 | 635.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 32.34 | 321.1 | 277 | 2.119 | 36.456 |
| Coldest pixel | 1.14 | 3,349.2 | 4,864 | -0.154 | 37.312 |
| Wettest pixel | 6.79 | 4,827.2 | 3,982 | 1.101 | 34.523 |
| Driest pixel | 30.45 | 129.4 | 380 | 3.272 | 37.026 |
| Highest pixel | 1.57 | 3,319.3 | 4,884 | -0.154 | 37.308 |
| Lowest pixel | 26.99 | 954.4 | 0 | -1.976 | 40.842 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Nairobi | -1.281 | 36.815 | 1,677 | 18.80 | 851.0 | 13 (Cool & Wet) |
| Mombasa | -4.038 | 39.688 | 21 | 26.25 | 1,124.5 | 23 (Moderate & Wet) |
| Kisumu | -0.090 | 34.750 | 1,133 | 23.26 | 1,576.5 | 13 (Cool & Wet) |
| Nakuru | -0.280 | 36.070 | 1,856 | 18.86 | 842.5 | 13 (Cool & Wet) |
| Eldoret | 0.520 | 35.270 | 2,088 | 17.07 | 1,431.1 | 13 (Cool & Wet) |
| Kitale | 1.030 | 34.990 | 1,856 | 18.09 | 1,013.3 | 13 (Cool & Wet) |
| Machakos | -1.510 | 37.260 | 1,627 | 18.72 | 848.2 | 13 (Cool & Wet) |
| Thika | -1.040 | 37.090 | 1,486 | 19.36 | 1,034.1 | 13 (Cool & Wet) |
| Kericho | -0.360 | 35.280 | 1,945 | 17.84 | 2,094.4 | 13 (Cool & Wet) |
| Malindi | -3.210 | 40.100 | 20 | 26.15 | 1,005.9 | 23 (Moderate & Wet) |
| Kendu Bay | -0.360 | 34.640 | 1,140 | 23.45 | 1,450.3 | 13 (Cool & Wet) |
| Kilifi | -3.610 | 39.850 | 29 | 25.85 | 1,027.1 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
