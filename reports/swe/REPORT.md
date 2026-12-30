# Sweden (SWE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 451,394 km² (1,165,072 grid pixels; `1,158,219` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (62.8°N, 16.8°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Sweden Thermo-Pluviometric Map](../../outputs_web/swe/map_4x5.jpg)

![Sweden Climate-Topography Summary](../../outputs_web/swe/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-8.54°C` to `8.75°C` (median `3.05°C`, mean `3.36°C`, tertiles `T1 = 1.85°C`, `T2 = 5.52°C`).
- **Annual Precipitation (BIO12):** `481.4` to `2,476.9 mm/yr` (median `795.1 mm/yr`, mean `835.8 mm/yr`, tertiles `P1 = 743.5 mm/yr`, `P2 = 856.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-26 m` to `1,899 m` (median `263 m`, mean `314 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.48%` (87,909.8 km²).
- **Empirical Lapse Rate:** `-8.01°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.816` for BIO1 vs elevation, `r = 0.685` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 20,872.09 | 4.62% | 0.26 | 704.4 | 334.7 |
| 21 | Moderate & Dry | `#F2B980` | 41,682.59 | 9.23% | 3.51 | 701.3 | 232.3 |
| 31 | Hot & Dry | `#D95F02` | 87,909.83 | 19.48% | 6.69 | 648.5 | 77.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 49,266.70 | 10.91% | 0.56 | 799.5 | 388.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 69,838.53 | 15.47% | 3.12 | 795.8 | 275.4 |
| 32 | Hot & Moderate | `#994D32` | 31,359.28 | 6.95% | 6.64 | 794.1 | 127.2 |
| 13 | Cool & Wet | `#1C6BA0` | 79,748.43 | 17.67% | -0.24 | 1,105.0 | 701.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 39,521.07 | 8.76% | 3.28 | 952.7 | 392.8 |
| 33 | Hot & Wet | `#2E1E36` | 31,195.40 | 6.91% | 6.79 | 984.3 | 138.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 8.75 | 595.2 | 2 | 55.386 | 12.820 |
| Coldest pixel | -8.53 | 1,319.8 | 1,784 | 67.906 | 18.524 |
| Wettest pixel | -2.55 | 2,476.9 | 1,206 | 67.517 | 16.165 |
| Driest pixel | 6.75 | 481.4 | 0 | 59.448 | 19.514 |
| Highest pixel | -8.19 | 1,281.0 | 1,900 | 67.900 | 18.509 |
| Lowest pixel | 8.55 | 631.7 | -26 | 55.569 | 12.929 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Stockholm | 59.324 | 18.066 | 10 | 6.55 | 585.3 | 31 (Hot & Dry) |
| Göteborg | 57.709 | 11.979 | 5 | 7.75 | 928.4 | 33 (Hot & Wet) |
| Malmö | 55.599 | 13.023 | 8 | 8.35 | 658.4 | 31 (Hot & Dry) |
| Uppsala | 59.860 | 17.640 | 12 | 6.15 | 622.0 | 31 (Hot & Dry) |
| Västerås | 59.609 | 16.558 | 8 | 6.36 | 621.2 | 31 (Hot & Dry) |
| Örebro | 59.280 | 15.220 | 30 | 6.45 | 681.8 | 31 (Hot & Dry) |
| Linköping | 58.410 | 15.630 | 45 | 6.83 | 580.1 | 31 (Hot & Dry) |
| Helsingborg | 56.041 | 12.723 | 38 | 7.96 | 702.6 | 31 (Hot & Dry) |
| Jönköping | 57.771 | 14.165 | 91 | 6.83 | 677.4 | 31 (Hot & Dry) |
| Norrköping | 58.595 | 16.179 | 10 | 6.96 | 604.7 | 31 (Hot & Dry) |
| Umeå | 63.830 | 20.240 | 12 | 3.75 | 750.2 | 22 (Moderate & Moderate) |
| Karlstad | 59.367 | 13.500 | 46 | 6.75 | 745.4 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
