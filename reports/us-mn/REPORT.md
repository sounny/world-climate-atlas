# Minnesota (US-MN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 218,456 km² (3,075,589 grid pixels; `369,893` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.4°N, 94.2°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![Minnesota Thermo-Pluviometric Map](../../outputs_web/us-mn/map_4x5.jpg)

![Minnesota Climate-Topography Summary](../../outputs_web/us-mn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `2.25°C` to `8.85°C` (median `5.45°C`, mean `5.63°C`, tertiles `T1 = 4.55°C`, `T2 = 6.75°C`).
- **Annual Precipitation (BIO12):** `533.1` to `1,042.6 mm/yr` (median `738.6 mm/yr`, mean `741.8 mm/yr`, tertiles `P1 = 708.8 mm/yr`, `P2 = 769.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `180 m` to `685 m` (median `369 m`, mean `373 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `22.06%` (48,196.8 km²).
- **Empirical Lapse Rate:** `-9.38°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.398` for BIO1 vs elevation, `r = 0.050` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 33,185.28 | 15.19% | 4.06 | 642.6 | 360.4 |
| 21 | Moderate & Dry | `#F2B980` | 32,434.36 | 14.85% | 5.39 | 654.0 | 353.1 |
| 31 | Hot & Dry | `#D95F02` | 7,198.92 | 3.30% | 7.13 | 671.2 | 352.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 27,218.07 | 12.46% | 3.86 | 735.3 | 425.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 27,728.41 | 12.69% | 5.39 | 739.5 | 397.4 |
| 32 | Hot & Moderate | `#994D32` | 17,872.09 | 8.18% | 7.32 | 743.7 | 397.0 |
| 13 | Cool & Wet | `#1C6BA0` | 8,573.33 | 3.92% | 3.49 | 804.1 | 481.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 16,048.56 | 7.35% | 5.79 | 800.2 | 359.5 |
| 33 | Hot & Wet | `#2E1E36` | 48,196.75 | 22.06% | 7.50 | 853.6 | 328.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 8.85 | 871.0 | 189 | 43.528 | -91.270 |
| Coldest pixel | 2.25 | 779.0 | 634 | 48.021 | -90.238 |
| Wettest pixel | 7.64 | 1,042.6 | 368 | 43.930 | -91.595 |
| Driest pixel | 4.35 | 533.1 | 243 | 48.531 | -97.130 |
| Highest pixel | 2.54 | 735.9 | 685 | 47.897 | -90.561 |
| Lowest pixel | 5.55 | 777.6 | 180 | 46.758 | -92.122 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Minneapolis | 44.982 | -93.254 | 242 | 7.55 | 831.2 | 33 (Hot & Wet) |
| St. Paul | 44.944 | -93.085 | 215 | 7.75 | 839.6 | 33 (Hot & Wet) |
| Lakeville | 44.650 | -93.243 | 297 | 7.55 | 869.3 | 33 (Hot & Wet) |
| St. Cloud | 45.561 | -94.162 | 319 | 6.55 | 744.5 | 22 (Moderate & Moderate) |
| Rochester | 44.022 | -92.470 | 311 | 7.55 | 853.6 | 33 (Hot & Wet) |
| Mankato | 44.164 | -93.999 | 259 | 7.91 | 809.3 | 33 (Hot & Wet) |
| Moorhead | 46.874 | -96.742 | 276 | 5.85 | 619.8 | 21 (Moderate & Dry) |
| Winona | 44.050 | -91.639 | 204 | 8.15 | 824.8 | 33 (Hot & Wet) |
| Brainerd | 46.358 | -94.201 | 369 | 5.69 | 692.3 | 21 (Moderate & Dry) |
| Faribault | 44.291 | -93.268 | 308 | 7.55 | 834.0 | 33 (Hot & Wet) |
| Albert Lea | 43.648 | -93.369 | 377 | 7.55 | 880.5 | 33 (Hot & Wet) |
| Willmar | 45.122 | -95.043 | 347 | 6.75 | 785.3 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
