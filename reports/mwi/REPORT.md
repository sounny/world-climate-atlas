# Malawi (MWI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 117,923 km² (962,544 grid pixels; `143,674` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (13.2°S, 34.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Malawi Thermo-Pluviometric Map](../../outputs_web/mwi/map_4x5.jpg)

![Malawi Climate-Topography Summary](../../outputs_web/mwi/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.37°C` to `26.25°C` (median `21.89°C`, mean `21.96°C`, tertiles `T1 = 20.85°C`, `T2 = 23.72°C`).
- **Annual Precipitation (BIO12):** `506.5` to `4,328.9 mm/yr` (median `1,061.2 mm/yr`, mean `1,153.9 mm/yr`, tertiles `P1 = 966.9 mm/yr`, `P2 = 1207.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `32 m` to `2,902 m` (median `779 m`, mean `857 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `16.39%` (19,323.4 km²).
- **Empirical Lapse Rate:** `-6.18°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.970` for BIO1 vs elevation, `r = -0.070` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 12,538.93 | 10.63% | 20.04 | 861.0 | 1,211.6 |
| 21 | Moderate & Dry | `#F2B980` | 15,722.51 | 13.33% | 21.85 | 842.8 | 955.8 |
| 31 | Hot & Dry | `#D95F02` | 11,046.13 | 9.37% | 24.91 | 871.3 | 355.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 13,821.13 | 11.72% | 19.21 | 1,071.0 | 1,260.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 16,548.36 | 14.03% | 22.28 | 1,062.7 | 768.5 |
| 32 | Hot & Moderate | `#994D32` | 8,938.07 | 7.58% | 24.60 | 1,087.9 | 441.4 |
| 13 | Cool & Wet | `#1C6BA0` | 12,829.16 | 10.88% | 18.08 | 1,466.2 | 1,447.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 7,155.04 | 6.07% | 22.20 | 1,416.3 | 705.6 |
| 33 | Hot & Wet | `#2E1E36` | 19,323.37 | 16.39% | 24.59 | 1,622.0 | 475.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.25 | 808.6 | 53 | -16.432 | 34.971 |
| Coldest pixel | 8.37 | 2,323.2 | 2,853 | -15.948 | 35.587 |
| Wettest pixel | 23.94 | 4,328.9 | 488 | -9.493 | 34.038 |
| Driest pixel | 21.59 | 506.5 | 1,087 | -11.154 | 33.643 |
| Highest pixel | 8.57 | 2,320.2 | 2,902 | -15.948 | 35.590 |
| Lowest pixel | 25.85 | 876.6 | 32 | -17.124 | 35.276 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Lilongwe | -13.983 | 33.783 | 1,036 | 20.95 | 805.6 | 21 (Moderate & Dry) |
| Blantyre | -15.790 | 34.990 | 1,001 | 19.76 | 1,227.5 | 13 (Cool & Wet) |
| Mzuzu | -11.460 | 34.020 | 1,264 | 18.50 | 1,116.4 | 12 (Cool & Moderate) |
| Mangochi | -14.460 | 35.270 | 476 | 24.41 | 884.2 | 31 (Hot & Dry) |
| Zomba | -15.390 | 35.310 | 971 | 20.40 | 1,096.2 | 12 (Cool & Moderate) |
| Salima | -13.783 | 34.433 | 505 | 24.45 | 1,021.7 | 32 (Hot & Moderate) |
| Nkhotakota | -12.916 | 34.300 | 478 | 24.50 | 1,312.1 | 33 (Hot & Wet) |
| Karonga | -9.933 | 33.933 | 481 | 24.62 | 1,132.5 | 32 (Hot & Moderate) |
| Chiromo | -16.550 | 35.133 | 48 | 26.19 | 804.6 | 31 (Hot & Dry) |
| Nkhata Bay | -11.600 | 34.300 | 515 | 24.32 | 1,765.9 | 33 (Hot & Wet) |
| Nsanje | -16.917 | 35.267 | 45 | 26.02 | 901.8 | 31 (Hot & Dry) |
| Mzimba | -11.900 | 33.600 | 1,343 | 19.57 | 976.2 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
