# Central African Republic (CAF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 620,209 km² (1,788,331 grid pixels; `734,196` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (6.6°N, 20.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Central African Republic Thermo-Pluviometric Map](../../outputs_web/caf/map_4x5.jpg)

![Central African Republic Climate-Topography Summary](../../outputs_web/caf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.94°C` to `27.75°C` (median `25.45°C`, mean `25.55°C`, tertiles `T1 = 25.15°C`, `T2 = 25.87°C`).
- **Annual Precipitation (BIO12):** `677.8` to `2,106.2 mm/yr` (median `1,450.4 mm/yr`, mean `1,422.5 mm/yr`, tertiles `P1 = 1377.5 mm/yr`, `P2 = 1520.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `324 m` to `1,340 m` (median `587 m`, mean `598 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `23.28%` (144,404.0 km²).
- **Empirical Lapse Rate:** `-5.08°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.767` for BIO1 vs elevation, `r = 0.385` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 21,964.45 | 3.54% | 24.62 | 1,301.0 | 768.6 |
| 21 | Moderate & Dry | `#F2B980` | 40,367.87 | 6.51% | 25.48 | 1,305.2 | 658.2 |
| 31 | Hot & Dry | `#D95F02` | 144,403.97 | 23.28% | 26.93 | 1,132.5 | 464.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 54,762.87 | 8.83% | 24.62 | 1,457.9 | 691.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 103,748.25 | 16.73% | 25.48 | 1,452.4 | 619.0 |
| 32 | Hot & Moderate | `#994D32` | 48,225.17 | 7.78% | 26.24 | 1,435.3 | 500.6 |
| 13 | Cool & Wet | `#1C6BA0` | 127,295.19 | 20.52% | 24.34 | 1,649.2 | 692.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 65,333.61 | 10.53% | 25.44 | 1,611.9 | 598.9 |
| 33 | Hot & Wet | `#2E1E36` | 14,107.84 | 2.27% | 26.09 | 1,593.2 | 469.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.75 | 1,031.0 | 372 | 8.938 | 18.970 |
| Coldest pixel | 20.94 | 1,964.6 | 1,290 | 6.748 | 14.964 |
| Wettest pixel | 25.37 | 2,106.2 | 557 | 5.027 | 20.661 |
| Driest pixel | 27.06 | 677.8 | 501 | 10.931 | 22.877 |
| Highest pixel | 21.73 | 1,785.5 | 1,340 | 9.135 | 23.149 |
| Lowest pixel | 25.57 | 1,473.2 | 324 | 3.661 | 18.593 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bangui | 4.367 | 18.558 | 347 | 26.25 | 1,347.8 | 31 (Hot & Dry) |
| Mbaïki | 3.870 | 18.000 | 504 | 24.51 | 1,608.7 | 13 (Cool & Wet) |
| Bossangoa | 6.484 | 17.450 | 454 | 26.67 | 1,316.5 | 31 (Hot & Dry) |
| Bambari | 5.762 | 20.667 | 430 | 26.39 | 1,426.6 | 32 (Hot & Moderate) |
| Berbérati | 4.250 | 15.780 | 603 | 23.95 | 1,607.2 | 13 (Cool & Wet) |
| Kaga Bandoro | 6.980 | 19.180 | 415 | 26.94 | 1,253.6 | 31 (Hot & Dry) |
| Bozoum | 6.317 | 16.383 | 690 | 25.15 | 1,269.9 | 21 (Moderate & Dry) |
| Carnot | 4.934 | 15.867 | 455 | 25.70 | 1,294.9 | 21 (Moderate & Dry) |
| Bouar | 5.950 | 15.600 | 1,014 | 22.88 | 1,600.2 | 13 (Cool & Wet) |
| Sibut | 5.734 | 19.083 | 410 | 26.43 | 1,270.9 | 31 (Hot & Dry) |
| Bangassou | 4.734 | 22.817 | 476 | 24.89 | 1,486.1 | 12 (Cool & Moderate) |
| Bria | 6.533 | 21.983 | 586 | 25.57 | 1,340.1 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
