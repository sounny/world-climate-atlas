# Tonga (TON) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 762 km² (8,130 grid pixels; `1,599` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (19.9°S, 174.8°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Tonga Thermo-Pluviometric Map](../../outputs_web/ton/map_4x5.jpg)

![Tonga Climate-Topography Summary](../../outputs_web/ton/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `21.40°C` to `26.35°C` (median `23.98°C`, mean `24.35°C`, tertiles `T1 = 23.95°C`, `T2 = 24.64°C`).
- **Annual Precipitation (BIO12):** `1706.9` to `5,700.3 mm/yr` (median `2,119.3 mm/yr`, mean `2,281.4 mm/yr`, tertiles `P1 = 2061.5 mm/yr`, `P2 = 2367.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `954 m` (median `23 m`, mean `58 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `28.60%` (218.0 km²).
- **Empirical Lapse Rate:** `-2.34°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.398` for BIO1 vs elevation, `r = 0.123` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 2 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 77.81 | 10.21% | 23.73 | 2,015.2 | 55.1 |
| 21 | Moderate & Dry | `#F2B980` | 171.65 | 22.52% | 24.06 | 2,004.0 | 12.4 |
| 31 | Hot & Dry | `#D95F02` | 4.59 | 0.60% | 24.71 | 1,966.8 | 6.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 142.03 | 18.63% | 23.46 | 2,153.8 | 140.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 80.53 | 10.57% | 24.15 | 2,135.7 | 26.1 |
| 32 | Hot & Moderate | `#994D32` | 31.50 | 4.13% | 24.98 | 2,290.2 | 20.1 |
| 13 | Cool & Wet | `#1C6BA0` | 11.91 | 1.56% | 23.46 | 2,433.7 | 307.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 24.19 | 3.17% | 24.48 | 2,563.4 | 64.9 |
| 33 | Hot & Wet | `#2E1E36` | 217.96 | 28.60% | 25.41 | 2,697.6 | 45.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.35 | 2,719.8 | 4 | -15.607 | -175.645 |
| Coldest pixel | 21.40 | 2,212.6 | 838 | -19.669 | -175.013 |
| Wettest pixel | 25.92 | 5,700.3 | 24 | -15.855 | -173.738 |
| Driest pixel | 24.55 | 1,706.9 | 5 | -19.968 | -174.490 |
| Highest pixel | 21.50 | 2,190.1 | 954 | -19.669 | -175.016 |
| Lowest pixel | 24.42 | 2,115.1 | -2 | -20.253 | -174.788 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Nuku'alofa | -21.139 | -175.221 | 7 | 23.95 | 2,046.3 | 21 (Moderate & Dry) |
| Neiafu | -18.650 | -173.983 | 23 | 25.06 | 2,535.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
