# Kosovo (XKO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 10,837 km² (2,705,780 grid pixels; `17,616` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (42.6°N, 20.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Kosovo Thermo-Pluviometric Map](../../outputs_web/xko/map_4x5.jpg)

![Kosovo Climate-Topography Summary](../../outputs_web/xko/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-0.60°C` to `13.94°C` (median `10.78°C`, mean `10.01°C`, tertiles `T1 = 9.75°C`, `T2 = 11.50°C`).
- **Annual Precipitation (BIO12):** `539.6` to `2,724.7 mm/yr` (median `771.3 mm/yr`, mean `868.7 mm/yr`, tertiles `P1 = 713.9 mm/yr`, `P2 = 854.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `282 m` to `2,630 m` (median `687 m`, mean `815 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.65%` (2,563.1 km²).
- **Empirical Lapse Rate:** `-6.11°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.990` for BIO1 vs elevation, `r = 0.739` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 80.35 | 0.74% | 9.40 | 688.0 | 864.6 |
| 21 | Moderate & Dry | `#F2B980` | 1,738.78 | 16.05% | 10.93 | 658.7 | 649.4 |
| 31 | Hot & Dry | `#D95F02` | 1,793.16 | 16.55% | 12.11 | 634.9 | 508.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 968.87 | 8.94% | 9.04 | 793.3 | 932.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,457.79 | 13.45% | 10.49 | 769.1 | 733.2 |
| 32 | Hot & Moderate | `#994D32` | 1,185.64 | 10.94% | 12.37 | 769.7 | 473.0 |
| 13 | Cool & Wet | `#1C6BA0` | 2,563.07 | 23.65% | 6.28 | 1,251.0 | 1,392.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 415.72 | 3.84% | 10.56 | 1,051.8 | 743.7 |
| 33 | Hot & Wet | `#2E1E36` | 633.51 | 5.85% | 12.22 | 992.4 | 484.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 13.94 | 955.9 | 282 | 42.163 | 20.546 |
| Coldest pixel | -0.60 | 1,415.5 | 2,600 | 42.138 | 20.971 |
| Wettest pixel | 0.46 | 2,724.7 | 2,240 | 42.555 | 20.087 |
| Driest pixel | 11.75 | 539.6 | 447 | 42.530 | 21.670 |
| Highest pixel | -0.03 | 2,587.5 | 2,630 | 42.533 | 20.141 |
| Lowest pixel | 13.33 | 959.6 | 282 | 42.185 | 20.584 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Pristina | 42.667 | 21.166 | 600 | 11.49 | 673.1 | 21 (Moderate & Dry) |
| Prizren | 42.229 | 20.750 | 431 | 12.79 | 753.0 | 32 (Hot & Moderate) |
| Pec | 42.660 | 20.311 | 496 | 11.98 | 998.1 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
