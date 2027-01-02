# Angola (AGO) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,246,881 km² (3,292,995 grid pixels; `1,498,995` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.3°S, 17.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Angola Thermo-Pluviometric Map](../../outputs_web/ago/map_4x5.jpg)

![Angola Climate-Topography Summary](../../outputs_web/ago/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.40°C` to `27.27°C` (median `22.14°C`, mean `21.98°C`, tertiles `T1 = 21.45°C`, `T2 = 22.55°C`).
- **Annual Precipitation (BIO12):** `33.5` to `3,430.8 mm/yr` (median `1,128.9 mm/yr`, mean `1,101.7 mm/yr`, tertiles `P1 = 897.8 mm/yr`, `P2 = 1299.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `2,511 m` (median `1,133 m`, mean `1,067 m`).
- **Dominant Bivariate Class:** **Cool & Moderate (Class 12)** covers `17.43%` (217,285.9 km²).
- **Empirical Lapse Rate:** `-4.93°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.848` for BIO1 vs elevation, `r = 0.193` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 66,565.68 | 5.34% | 20.91 | 730.8 | 1,254.7 |
| 21 | Moderate & Dry | `#F2B980` | 156,886.51 | 12.58% | 22.07 | 681.8 | 1,119.9 |
| 31 | Hot & Dry | `#D95F02` | 192,174.86 | 15.41% | 23.45 | 557.3 | 761.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 217,285.94 | 17.43% | 20.29 | 1,104.9 | 1,410.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 114,609.11 | 9.19% | 22.02 | 1,126.2 | 1,116.4 |
| 32 | Hot & Moderate | `#994D32` | 83,732.00 | 6.72% | 23.89 | 1,157.4 | 560.4 |
| 13 | Cool & Wet | `#1C6BA0` | 131,775.05 | 10.57% | 19.76 | 1,662.4 | 1,407.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 117,355.44 | 9.41% | 22.08 | 1,506.4 | 1,069.2 |
| 33 | Hot & Wet | `#2E1E36` | 166,496.56 | 13.35% | 23.50 | 1,496.1 | 792.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.27 | 314.3 | 373 | -17.145 | 12.740 |
| Coldest pixel | 12.40 | 2,326.4 | 2,511 | -12.457 | 14.661 |
| Wettest pixel | 16.75 | 3,430.8 | 1,773 | -11.845 | 14.713 |
| Driest pixel | 19.04 | 33.5 | 2 | -16.550 | 11.670 |
| Highest pixel | 12.40 | 2,326.4 | 2,511 | -12.457 | 14.661 |
| Lowest pixel | 24.65 | 1,258.7 | 0 | -5.014 | 12.114 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Luanda | -8.836 | 13.232 | 58 | 24.95 | 427.5 | 31 (Hot & Dry) |
| Huambo | -12.748 | 15.758 | 1,677 | 18.72 | 1,269.0 | 12 (Cool & Moderate) |
| Lobito | -12.370 | 13.541 | 2 | 24.00 | 401.9 | 31 (Hot & Dry) |
| Benguela | -12.578 | 13.407 | 10 | 24.15 | 295.6 | 31 (Hot & Dry) |
| Moçâmedes | -15.190 | 12.160 | 16 | 21.45 | 62.4 | 11 (Cool & Dry) |
| Malanje | -9.540 | 16.340 | 1,134 | 21.70 | 1,140.2 | 22 (Moderate & Moderate) |
| Lubango | -14.910 | 13.490 | 1,747 | 17.76 | 1,222.4 | 12 (Cool & Moderate) |
| Kuito | -12.380 | 16.940 | 1,678 | 18.74 | 1,321.6 | 13 (Cool & Wet) |
| Cabinda | -5.560 | 12.190 | 29 | 24.57 | 1,021.0 | 32 (Hot & Moderate) |
| Capenda-Camulemba | -9.420 | 18.430 | 972 | 23.15 | 1,574.3 | 33 (Hot & Wet) |
| Soyo | -6.130 | 12.370 | 3 | 24.55 | 737.6 | 31 (Hot & Dry) |
| Mbanza-Congo | -6.270 | 14.240 | 526 | 23.49 | 1,580.7 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
