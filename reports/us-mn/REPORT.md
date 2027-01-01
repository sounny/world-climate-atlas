# Minnesota (US-MN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 225,349 km² (3,172,638 grid pixels; `381,730` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.4°N, 94.2°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![Minnesota Thermo-Pluviometric Map](../../outputs_web/us-mn/map_4x5.jpg)

![Minnesota Climate-Topography Summary](../../outputs_web/us-mn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `2.25°C` to `8.85°C` (median `5.35°C`, mean `5.60°C`, tertiles `T1 = 4.55°C`, `T2 = 6.65°C`).
- **Annual Precipitation (BIO12):** `533.1` to `1,042.6 mm/yr` (median `740.7 mm/yr`, mean `743.3 mm/yr`, tertiles `P1 = 710.5 mm/yr`, `P2 = 772.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `180 m` to `685 m` (median `366 m`, mean `367 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `21.66%` (48,816.6 km²).
- **Empirical Lapse Rate:** `-3.97°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.302` for BIO1 vs elevation, `r = -0.001` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 34,348.38 | 15.24% | 4.06 | 644.5 | 358.6 |
| 21 | Moderate & Dry | `#F2B980` | 32,222.20 | 14.30% | 5.35 | 654.9 | 354.7 |
| 31 | Hot & Dry | `#D95F02` | 8,545.77 | 3.79% | 7.07 | 672.4 | 355.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 28,305.17 | 12.56% | 3.87 | 737.2 | 417.7 |
| 22 | Moderate & Moderate | `#9E93A6` | 27,690.56 | 12.29% | 5.38 | 741.9 | 395.3 |
| 32 | Hot & Moderate | `#994D32` | 19,120.56 | 8.48% | 7.30 | 745.7 | 394.9 |
| 13 | Cool & Wet | `#1C6BA0` | 9,026.85 | 4.01% | 3.58 | 804.9 | 446.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 17,272.96 | 7.66% | 5.49 | 806.5 | 318.5 |
| 33 | Hot & Wet | `#2E1E36` | 48,816.62 | 21.66% | 7.48 | 853.4 | 327.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 8.85 | 871.0 | 189 | 43.528 | -91.270 |
| Coldest pixel | 2.25 | 779.0 | 634 | 48.021 | -90.238 |
| Wettest pixel | 7.64 | 1,042.6 | 368 | 43.930 | -91.595 |
| Driest pixel | 4.35 | 533.1 | 243 | 48.531 | -97.130 |
| Highest pixel | 2.54 | 735.9 | 685 | 47.897 | -90.561 |
| Lowest pixel | 3.85 | 782.0 | 180 | 48.010 | -89.491 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Minneapolis | 44.982 | -93.254 | 242 | 7.55 | 831.2 | 33 (Hot & Wet) |
| St.  Paul | 44.944 | -93.085 | 215 | 7.75 | 839.6 | 33 (Hot & Wet) |
| Lakeville | 44.650 | -93.243 | 297 | 7.55 | 869.3 | 33 (Hot & Wet) |
| St. Cloud | 45.561 | -94.162 | 319 | 6.55 | 744.5 | 22 (Moderate & Moderate) |
| Rochester | 44.022 | -92.470 | 311 | 7.55 | 853.6 | 33 (Hot & Wet) |
| Duluth | 46.783 | -92.106 | 206 | 5.31 | 826.4 | 23 (Moderate & Wet) |
| Mankato | 44.164 | -93.999 | 259 | 7.91 | 809.3 | 33 (Hot & Wet) |
| Moorhead | 46.874 | -96.742 | 276 | 5.85 | 619.8 | 21 (Moderate & Dry) |
| Winona | 44.050 | -91.639 | 204 | 8.15 | 824.8 | 33 (Hot & Wet) |
| Brainerd | 46.358 | -94.201 | 369 | 5.69 | 692.3 | 21 (Moderate & Dry) |
| Faribault | 44.291 | -93.268 | 308 | 7.55 | 834.0 | 33 (Hot & Wet) |
| Albert Lea | 43.648 | -93.369 | 377 | 7.55 | 880.5 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
