# Portugal (PRT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 92,039 km² (122,690 grid pixels; `141,539` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (39.6°N, 8.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Portugal Thermo-Pluviometric Map](../../outputs_web/prt/map_4x5.jpg)

![Portugal Climate-Topography Summary](../../outputs_web/prt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `6.17°C` to `19.65°C` (median `15.60°C`, mean `15.08°C`, tertiles `T1 = 14.60°C`, `T2 = 16.24°C`).
- **Annual Precipitation (BIO12):** `416.6` to `3,113.1 mm/yr` (median `768.1 mm/yr`, mean `937.8 mm/yr`, tertiles `P1 = 677.2 mm/yr`, `P2 = 978.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `1,933 m` (median `238 m`, mean `322 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.45%` (23,423.5 km²).
- **Empirical Lapse Rate:** `-5.43°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.880` for BIO1 vs elevation, `r = 0.448` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 2,021.72 | 2.20% | 13.71 | 624.3 | 526.0 |
| 21 | Moderate & Dry | `#F2B980` | 5,234.73 | 5.69% | 15.89 | 638.0 | 232.4 |
| 31 | Hot & Dry | `#D95F02` | 23,423.49 | 25.45% | 16.74 | 607.7 | 138.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 8,128.16 | 8.83% | 13.18 | 827.0 | 610.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 16,665.91 | 18.11% | 15.65 | 793.1 | 216.0 |
| 32 | Hot & Moderate | `#994D32` | 5,885.13 | 6.39% | 16.63 | 724.4 | 142.6 |
| 13 | Cool & Wet | `#1C6BA0` | 20,530.06 | 22.31% | 12.79 | 1,436.7 | 621.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 8,778.56 | 9.54% | 15.15 | 1,348.6 | 192.3 |
| 33 | Hot & Wet | `#2E1E36` | 1,371.32 | 1.49% | 16.96 | 1,411.9 | 182.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.65 | 417.4 | 0 | 30.038 | -16.036 |
| Coldest pixel | 6.17 | 1,649.5 | 1,926 | 40.319 | -7.618 |
| Wettest pixel | 13.72 | 3,113.1 | 1,165 | 32.785 | -17.182 |
| Driest pixel | 19.51 | 416.6 | 10 | 30.144 | -15.874 |
| Highest pixel | 8.79 | 1,669.8 | 1,933 | 38.463 | -28.405 |
| Lowest pixel | 15.75 | 1,115.3 | -1 | 40.658 | -8.668 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Lisbon | 38.725 | -9.147 | 54 | 16.24 | 727.2 | 32 (Hot & Moderate) |
| Porto | 41.152 | -8.622 | 81 | 15.44 | 1,464.9 | 23 (Moderate & Wet) |
| Braga | 41.555 | -8.421 | 197 | 14.39 | 1,595.3 | 13 (Cool & Wet) |
| Funchal | 32.650 | -16.880 | 142 | 17.66 | 1,718.3 | 33 (Hot & Wet) |
| Setúbal | 38.530 | -8.900 | 36 | 16.43 | 731.0 | 32 (Hot & Moderate) |
| Coimbra | 40.200 | -8.417 | 45 | 15.55 | 1,000.6 | 23 (Moderate & Wet) |
| Ponta Delgada | 37.748 | -25.667 | 38 | 17.41 | 1,237.0 | 33 (Hot & Wet) |
| Portimão | 37.134 | -8.533 | 8 | 17.29 | 723.1 | 32 (Hot & Moderate) |
| Évora | 38.560 | -7.906 | 250 | 16.38 | 683.8 | 32 (Hot & Moderate) |
| Aveiro | 40.641 | -8.651 | 11 | 15.75 | 1,115.1 | 23 (Moderate & Wet) |
| Leiria | 39.739 | -8.805 | 70 | 15.35 | 807.2 | 22 (Moderate & Moderate) |
| Faro | 37.017 | -7.933 | 2 | 17.64 | 625.2 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
