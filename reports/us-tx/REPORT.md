# Texas (US-TX) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 686,285 km² (2,657,863 grid pixels; `944,573` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (31.5°N, 99.4°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![Texas Thermo-Pluviometric Map](../../outputs_web/us-tx/map_4x5.jpg)

![Texas Climate-Topography Summary](../../outputs_web/us-tx/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.71°C` to `24.47°C` (median `18.69°C`, mean `18.73°C`, tertiles `T1 = 18.05°C`, `T2 = 19.52°C`).
- **Annual Precipitation (BIO12):** `175.7` to `1,779.2 mm/yr` (median `672.4 mm/yr`, mean `756.5 mm/yr`, tertiles `P1 = 569.4 mm/yr`, `P2 = 865.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `2,543 m` (median `408 m`, mean `506 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `19.71%` (135,268.5 km²).
- **Empirical Lapse Rate:** `-4.15°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.723` for BIO1 vs elevation, `r = -0.766` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 135,268.54 | 19.71% | 15.87 | 462.2 | 1,103.8 |
| 21 | Moderate & Dry | `#F2B980` | 52,769.17 | 7.69% | 18.66 | 401.2 | 889.9 |
| 31 | Hot & Dry | `#D95F02` | 40,723.71 | 5.93% | 21.63 | 446.3 | 493.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 64,240.37 | 9.36% | 16.45 | 641.4 | 692.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 87,442.01 | 12.74% | 18.60 | 719.9 | 500.9 |
| 32 | Hot & Moderate | `#994D32` | 77,079.04 | 11.23% | 22.09 | 693.9 | 151.7 |
| 13 | Cool & Wet | `#1C6BA0` | 23,289.43 | 3.39% | 17.77 | 1,142.9 | 194.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 94,513.06 | 13.77% | 18.83 | 1,102.8 | 191.7 |
| 33 | Hot & Wet | `#2E1E36` | 110,959.18 | 16.17% | 20.40 | 1,161.0 | 77.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.47 | 571.0 | 54 | 26.415 | -99.098 |
| Coldest pixel | 8.71 | 338.4 | 2,543 | 31.932 | -104.876 |
| Wettest pixel | 20.25 | 1,779.2 | 0 | 30.060 | -93.704 |
| Driest pixel | 19.65 | 175.7 | 1,064 | 31.182 | -105.735 |
| Highest pixel | 8.71 | 338.4 | 2,543 | 31.932 | -104.876 |
| Lowest pixel | 21.65 | 969.7 | -2 | 28.427 | -96.796 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dallas | 32.772 | -96.795 | 130 | 18.95 | 942.8 | 23 (Moderate & Wet) |
| Houston | 29.741 | -95.348 | 14 | 20.55 | 1,380.3 | 33 (Hot & Wet) |
| San Antonio | 29.420 | -98.493 | 198 | 20.62 | 802.5 | 32 (Hot & Moderate) |
| Ft.  Worth | 32.740 | -97.340 | 197 | 18.85 | 879.3 | 23 (Moderate & Wet) |
| Austin | 30.269 | -97.745 | 140 | 20.30 | 844.0 | 32 (Hot & Moderate) |
| El Paso | 31.782 | -106.512 | 1,204 | 18.15 | 231.8 | 21 (Moderate & Dry) |
| Arlington | 32.685 | -97.020 | 161 | 18.99 | 963.3 | 23 (Moderate & Wet) |
| Pasadena | 29.661 | -95.148 | 8 | 20.65 | 1,452.8 | 33 (Hot & Wet) |
| Laredo | 27.506 | -99.507 | 130 | 23.85 | 482.6 | 31 (Hot & Dry) |
| McAllen | 26.203 | -98.230 | 39 | 23.85 | 570.9 | 32 (Hot & Moderate) |
| Corpus Christi | 27.743 | -97.402 | 11 | 22.15 | 843.5 | 32 (Hot & Moderate) |
| Lubbock | 33.580 | -101.880 | 984 | 15.73 | 519.4 | 11 (Cool & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
