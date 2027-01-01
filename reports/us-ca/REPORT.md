# California (US-CA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 409,636 km² (2,206,036 grid pixels; `603,342` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (37.2°N, 119.6°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![California Thermo-Pluviometric Map](../../outputs_web/us-ca/map_4x5.jpg)

![California Climate-Topography Summary](../../outputs_web/us-ca/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-8.27°C` to `26.55°C` (median `15.32°C`, mean `14.58°C`, tertiles `T1 = 12.85°C`, `T2 = 17.12°C`).
- **Annual Precipitation (BIO12):** `67.2` to `3,301.9 mm/yr` (median `444.8 mm/yr`, mean `634.4 mm/yr`, tertiles `P1 = 298.4 mm/yr`, `P2 = 650.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-86 m` to `4,288 m` (median `701 m`, mean `855 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `24.95%` (102,204.7 km²).
- **Empirical Lapse Rate:** `-5.84°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.809` for BIO1 vs elevation, `r = 0.251` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 9,799.18 | 2.39% | 10.31 | 238.7 | 1,802.0 |
| 21 | Moderate & Dry | `#F2B980` | 24,541.58 | 5.99% | 15.74 | 199.2 | 1,129.8 |
| 31 | Hot & Dry | `#D95F02` | 102,204.67 | 24.95% | 20.57 | 152.2 | 451.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 41,781.50 | 10.20% | 8.74 | 460.1 | 1,677.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 68,556.54 | 16.74% | 15.40 | 452.5 | 470.5 |
| 32 | Hot & Moderate | `#994D32` | 26,207.39 | 6.40% | 17.76 | 445.4 | 143.8 |
| 13 | Cool & Wet | `#1C6BA0` | 84,964.76 | 20.74% | 8.42 | 1,408.0 | 1,530.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 43,447.31 | 10.61% | 14.64 | 1,122.5 | 491.3 |
| 33 | Hot & Wet | `#2E1E36` | 8,133.55 | 1.99% | 17.79 | 832.7 | 148.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.55 | 80.2 | -83 | 36.401 | -116.925 |
| Coldest pixel | -8.27 | 2,275.8 | 4,231 | 41.410 | -122.196 |
| Wettest pixel | 9.41 | 3,301.9 | 972 | 41.911 | -123.888 |
| Driest pixel | 23.95 | 67.2 | -41 | 32.896 | -115.490 |
| Highest pixel | -3.59 | 1,105.6 | 4,288 | 36.576 | -118.296 |
| Lowest pixel | 26.25 | 100.6 | -86 | 36.231 | -116.792 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Los Angeles | 34.049 | -118.232 | 83 | 17.90 | 434.9 | 32 (Hot & Moderate) |
| San Francisco | 37.784 | -122.400 | 17 | 13.62 | 662.9 | 23 (Moderate & Wet) |
| Irvine | 33.680 | -117.830 | 16 | 17.05 | 309.5 | 22 (Moderate & Moderate) |
| San Diego | 32.719 | -117.151 | 35 | 16.85 | 260.4 | 21 (Moderate & Dry) |
| Long Beach | 33.777 | -118.200 | 10 | 17.15 | 310.7 | 32 (Hot & Moderate) |
| San Bernardino | 34.122 | -117.302 | 341 | 18.65 | 543.4 | 32 (Hot & Moderate) |
| San Jose | 37.331 | -121.888 | 32 | 14.75 | 544.7 | 22 (Moderate & Moderate) |
| Sacramento | 38.577 | -121.472 | 13 | 16.75 | 534.1 | 22 (Moderate & Moderate) |
| Oakland | 37.805 | -122.278 | 14 | 14.18 | 549.9 | 22 (Moderate & Moderate) |
| Stockton | 37.958 | -121.290 | 6 | 16.35 | 399.2 | 22 (Moderate & Moderate) |
| San Mateo | 37.541 | -122.303 | 12 | 13.98 | 665.9 | 23 (Moderate & Wet) |
| Fresno | 36.748 | -119.773 | 94 | 17.85 | 311.7 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
