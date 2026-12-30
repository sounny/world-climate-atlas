# Italy (ITA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 300,913 km² (1,092,972 grid pixels; `484,457` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (42.8°N, 12.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Italy Thermo-Pluviometric Map](../../outputs_web/ita/map_4x5.jpg)

![Italy Climate-Topography Summary](../../outputs_web/ita/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-13.83°C` to `19.15°C` (median `13.67°C`, mean `12.53°C`, tertiles `T1 = 12.50°C`, `T2 = 14.57°C`).
- **Annual Precipitation (BIO12):** `373.8` to `3,283.3 mm/yr` (median `872.1 mm/yr`, mean `948.9 mm/yr`, tertiles `P1 = 759.8 mm/yr`, `P2 = 1028.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-5 m` to `4,381 m` (median `339 m`, mean `536 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.83%` (71,713.0 km²).
- **Empirical Lapse Rate:** `-6.97°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.937` for BIO1 vs elevation, `r = 0.617` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,824.42 | 1.27% | 10.56 | 704.4 | 834.4 |
| 21 | Moderate & Dry | `#F2B980` | 27,293.77 | 9.07% | 13.87 | 686.7 | 311.0 |
| 31 | Hot & Dry | `#D95F02` | 69,186.18 | 22.99% | 16.27 | 604.9 | 174.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 24,766.91 | 8.23% | 10.16 | 911.1 | 862.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 51,133.41 | 16.99% | 13.60 | 871.3 | 266.3 |
| 32 | Hot & Moderate | `#994D32` | 24,404.04 | 8.11% | 15.76 | 863.7 | 177.5 |
| 13 | Cool & Wet | `#1C6BA0` | 71,713.04 | 23.83% | 6.95 | 1,393.3 | 1,260.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 21,877.19 | 7.27% | 13.37 | 1,207.4 | 295.9 |
| 33 | Hot & Wet | `#2E1E36` | 6,714.14 | 2.23% | 15.62 | 1,149.7 | 187.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.15 | 381.7 | 10 | 35.502 | 12.622 |
| Coldest pixel | -13.83 | 2,264.6 | 4,381 | 45.942 | 7.870 |
| Wettest pixel | 2.66 | 3,283.3 | 1,774 | 46.377 | 13.477 |
| Driest pixel | 18.84 | 373.8 | 32 | 35.521 | 12.524 |
| Highest pixel | -13.83 | 2,264.6 | 4,381 | 45.942 | 7.870 |
| Lowest pixel | 14.85 | 657.7 | -5 | 44.907 | 12.059 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Rome | 41.898 | 12.481 | 34 | 15.98 | 768.3 | 32 (Hot & Moderate) |
| Milan | 45.472 | 9.203 | 130 | 13.55 | 984.3 | 22 (Moderate & Moderate) |
| Naples | 40.842 | 14.243 | 54 | 16.53 | 960.1 | 32 (Hot & Moderate) |
| Turin | 45.072 | 7.668 | 253 | 12.95 | 858.8 | 22 (Moderate & Moderate) |
| Florence | 43.780 | 11.250 | 56 | 14.48 | 1,004.6 | 22 (Moderate & Moderate) |
| Salerno | 40.680 | 14.770 | 20 | 16.78 | 1,048.2 | 33 (Hot & Wet) |
| Palermo | 38.127 | 13.348 | 34 | 18.35 | 713.0 | 31 (Hot & Dry) |
| Catania | 37.500 | 15.080 | 20 | 18.63 | 573.4 | 31 (Hot & Dry) |
| Genoa | 44.410 | 8.930 | 31 | 15.15 | 1,170.6 | 33 (Hot & Wet) |
| Bari | 41.114 | 16.873 | 17 | 17.25 | 565.9 | 31 (Hot & Dry) |
| Bologna | 44.500 | 11.340 | 68 | 14.47 | 693.9 | 21 (Moderate & Dry) |
| Verona | 45.440 | 10.990 | 67 | 14.06 | 843.3 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
