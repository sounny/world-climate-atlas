# Mexico (MEX) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 1,953,636 km² (1,165,127 grid pixels; `2,517,738` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (24.0°N, 102.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mexico Thermo-Pluviometric Map](../../outputs_web/mex/map_4x5.jpg)

![Mexico Climate-Topography Summary](../../outputs_web/mex/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-1.03°C` to `30.35°C` (median `20.72°C`, mean `20.50°C`, tertiles `T1 = 18.56°C`, `T2 = 23.03°C`).
- **Annual Precipitation (BIO12):** `50.0` to `5,253.0 mm/yr` (median `655.6 mm/yr`, mean `833.4 mm/yr`, tertiles `P1 = 474.4 mm/yr`, `P2 = 943.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `5,150 m` (median `1,051 m`, mean `1,047 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `19.13%` (373,742.6 km²).
- **Empirical Lapse Rate:** `-4.49°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.903` for BIO1 vs elevation, `r = -0.158` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 209,012.91 | 10.70% | 17.06 | 363.4 | 1,600.8 |
| 21 | Moderate & Dry | `#F2B980` | 337,383.82 | 17.27% | 20.71 | 294.3 | 974.3 |
| 31 | Hot & Dry | `#D95F02` | 104,815.82 | 5.37% | 23.92 | 241.6 | 178.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 300,366.03 | 15.37% | 15.25 | 659.9 | 2,062.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 178,190.74 | 9.12% | 20.67 | 673.4 | 1,079.8 |
| 32 | Hot & Moderate | `#994D32` | 172,654.09 | 8.84% | 24.50 | 694.5 | 278.9 |
| 13 | Cool & Wet | `#1C6BA0` | 141,833.60 | 7.26% | 14.88 | 1,409.8 | 2,090.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 135,636.30 | 6.94% | 20.96 | 1,617.4 | 1,038.2 |
| 33 | Hot & Wet | `#2E1E36` | 373,742.64 | 19.13% | 25.54 | 1,525.5 | 174.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.35 | 664.3 | 194 | 18.524 | -101.009 |
| Coldest pixel | -1.03 | 1,840.4 | 4,993 | 19.027 | -97.265 |
| Wettest pixel | 21.04 | 5,253.0 | 674 | 17.116 | -94.428 |
| Driest pixel | 23.51 | 50.0 | 5 | 31.744 | -114.561 |
| Highest pixel | -0.34 | 1,833.1 | 5,150 | 19.039 | -97.265 |
| Lowest pixel | 24.39 | 93.1 | -2 | 32.652 | -115.635 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Mexico City | 19.444 | -99.133 | 2,235 | 16.10 | 716.3 | 12 (Cool & Moderate) |
| Guadalajara | 20.672 | -103.332 | 1,547 | 20.56 | 854.0 | 22 (Moderate & Moderate) |
| Monterrey | 25.672 | -100.332 | 558 | 21.62 | 647.7 | 22 (Moderate & Moderate) |
| Puebla | 19.033 | -98.204 | 2,129 | 17.38 | 721.9 | 12 (Cool & Moderate) |
| Tijuana | 32.502 | -117.082 | 201 | 16.09 | 298.7 | 11 (Cool & Dry) |
| Toluca | 19.289 | -99.653 | 2,674 | 12.96 | 1,091.6 | 13 (Cool & Wet) |
| León | 21.152 | -101.702 | 1,871 | 19.20 | 661.6 | 22 (Moderate & Moderate) |
| Ciudad Juárez | 31.692 | -106.492 | 1,243 | 17.87 | 302.9 | 11 (Cool & Dry) |
| Torreón | 25.572 | -103.422 | 1,124 | 22.97 | 250.3 | 21 (Moderate & Dry) |
| Nezahualcoyotl | 19.410 | -99.030 | 2,228 | 16.39 | 717.5 | 12 (Cool & Moderate) |
| San Luis Potosí | 22.172 | -101.002 | 1,876 | 17.66 | 408.6 | 11 (Cool & Dry) |
| Mérida | 20.969 | -89.619 | 12 | 26.35 | 1,017.0 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
