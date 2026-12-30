# Antigua and Barbuda (ATG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 436 km² (337,467 grid pixels; `711` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (17.3°N, 61.8°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Antigua and Barbuda Thermo-Pluviometric Map](../../outputs_web/atg/map_4x5.jpg)

![Antigua and Barbuda Climate-Topography Summary](../../outputs_web/atg/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.75°C` to `26.15°C` (median `25.96°C`, mean `25.92°C`, tertiles `T1 = 25.92°C`, `T2 = 26.03°C`).
- **Annual Precipitation (BIO12):** `1174.5` to `1,491.1 mm/yr` (median `1,301.1 mm/yr`, mean `1,316.9 mm/yr`, tertiles `P1 = 1261.8 mm/yr`, `P2 = 1358.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `386 m` (median `18 m`, mean `34 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `20.29%` (88.4 km²).
- **Empirical Lapse Rate:** `-2.40°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.902` for BIO1 vs elevation, `r = 0.422` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 5.63 | 1.29% | 25.75 | 1,249.2 | 81.5 |
| 21 | Moderate & Dry | `#F2B980` | 52.50 | 12.05% | 25.97 | 1,239.5 | 10.4 |
| 31 | Hot & Dry | `#D95F02` | 87.11 | 19.99% | 26.06 | 1,229.6 | 5.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 51.21 | 11.75% | 25.75 | 1,303.3 | 68.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 51.14 | 11.74% | 25.98 | 1,306.3 | 22.2 |
| 32 | Hot & Moderate | `#994D32` | 42.89 | 9.84% | 26.06 | 1,308.3 | 9.7 |
| 13 | Cool & Wet | `#1C6BA0` | 88.39 | 20.29% | 25.69 | 1,423.5 | 82.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 41.61 | 9.55% | 25.97 | 1,396.9 | 23.1 |
| 33 | Hot & Wet | `#2E1E36` | 15.24 | 3.50% | 26.05 | 1,377.0 | 11.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 1,264.0 | 4 | 17.166 | -61.847 |
| Coldest pixel | 24.76 | 1,417.7 | 362 | 17.029 | -61.813 |
| Wettest pixel | 25.85 | 1,491.1 | 48 | 17.054 | -61.796 |
| Driest pixel | 26.03 | 1,174.5 | 38 | 16.933 | -62.348 |
| Highest pixel | 25.01 | 1,348.5 | 386 | 17.042 | -61.851 |
| Lowest pixel | 26.07 | 1,268.1 | -1 | 17.103 | -61.870 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
