# Comoros (COM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,674 km² (493,417 grid pixels; `2,292` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (11.9°S, 43.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Comoros Thermo-Pluviometric Map](../../outputs_web/com/map_4x5.jpg)

![Comoros Climate-Topography Summary](../../outputs_web/com/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `13.47°C` to `26.13°C` (median `23.96°C`, mean `23.28°C`, tertiles `T1 = 22.94°C`, `T2 = 24.86°C`).
- **Annual Precipitation (BIO12):** `1106.5` to `2,237.8 mm/yr` (median `1,822.5 mm/yr`, mean `1,768.2 mm/yr`, tertiles `P1 = 1690.1 mm/yr`, `P2 = 1925.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `2,349 m` (median `369 m`, mean `493 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `22.44%` (375.6 km²).
- **Empirical Lapse Rate:** `-5.36°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.995` for BIO1 vs elevation, `r = 0.542` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 14.73 | 0.88% | 22.55 | 1,638.9 | 630.1 |
| 21 | Moderate & Dry | `#F2B980` | 195.43 | 11.68% | 24.11 | 1,512.1 | 358.3 |
| 31 | Hot & Dry | `#D95F02` | 347.81 | 20.78% | 25.51 | 1,406.3 | 84.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 167.63 | 10.01% | 21.34 | 1,838.3 | 847.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 222.01 | 13.26% | 23.94 | 1,827.2 | 364.4 |
| 32 | Hot & Moderate | `#994D32` | 168.34 | 10.06% | 25.38 | 1,786.2 | 83.7 |
| 13 | Cool & Wet | `#1C6BA0` | 375.62 | 22.44% | 19.94 | 2,039.8 | 1,114.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 140.53 | 8.40% | 23.72 | 2,034.2 | 408.0 |
| 33 | Hot & Wet | `#2E1E36` | 41.83 | 2.50% | 25.37 | 2,021.5 | 95.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.13 | 1,262.2 | 0 | -12.272 | 43.736 |
| Coldest pixel | 13.47 | 2,016.7 | 2,333 | -11.763 | 43.354 |
| Wettest pixel | 21.80 | 2,237.8 | 762 | -12.221 | 44.471 |
| Driest pixel | 26.10 | 1,106.5 | 0 | -12.360 | 43.658 |
| Highest pixel | 13.83 | 2,000.2 | 2,349 | -11.759 | 43.368 |
| Lowest pixel | 26.01 | 1,136.2 | -0 | -12.417 | 43.673 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
