# Mozambique (MOZ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 787,872 km² (1,447,749 grid pixels; `972,401` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (17.3°S, 35.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mozambique Thermo-Pluviometric Map](../../outputs_web/moz/map_4x5.jpg)

![Mozambique Climate-Topography Summary](../../outputs_web/moz/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.67°C` to `27.05°C` (median `23.98°C`, mean `23.73°C`, tertiles `T1 = 23.45°C`, `T2 = 24.45°C`).
- **Annual Precipitation (BIO12):** `389.3` to `2,399.9 mm/yr` (median `976.0 mm/yr`, mean `993.3 mm/yr`, tertiles `P1 = 876.5 mm/yr`, `P2 = 1085.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `2,261 m` (median `294 m`, mean `354 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `14.96%` (117,896.5 km²).
- **Empirical Lapse Rate:** `-6.47°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.759` for BIO1 vs elevation, `r = 0.280` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 48,761.29 | 6.19% | 22.80 | 745.5 | 306.5 |
| 21 | Moderate & Dry | `#F2B980` | 101,259.09 | 12.85% | 23.94 | 682.3 | 170.9 |
| 31 | Hot & Dry | `#D95F02` | 112,603.58 | 14.29% | 25.22 | 737.8 | 241.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 94,939.24 | 12.05% | 22.40 | 991.8 | 647.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 88,945.37 | 11.29% | 23.96 | 973.9 | 372.7 |
| 32 | Hot & Moderate | `#994D32` | 78,739.35 | 9.99% | 25.03 | 962.3 | 214.7 |
| 13 | Cool & Wet | `#1C6BA0` | 117,896.52 | 14.96% | 21.71 | 1,304.5 | 719.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 69,521.07 | 8.82% | 23.99 | 1,269.2 | 218.0 |
| 33 | Hot & Wet | `#2E1E36` | 75,206.38 | 9.55% | 24.80 | 1,269.6 | 107.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.05 | 637.5 | 120 | -16.230 | 33.652 |
| Coldest pixel | 10.67 | 1,648.9 | 2,129 | -19.784 | 33.065 |
| Wettest pixel | 18.14 | 2,399.9 | 1,126 | -16.079 | 35.818 |
| Driest pixel | 24.05 | 389.3 | 126 | -23.730 | 32.104 |
| Highest pixel | 11.08 | 1,647.8 | 2,261 | -19.777 | 33.065 |
| Lowest pixel | 22.95 | 1,016.4 | -0 | -26.554 | 32.893 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Maputo | -25.953 | 32.587 | 57 | 22.75 | 803.8 | 11 (Cool & Dry) |
| Matola | -25.970 | 32.460 | 38 | 22.91 | 759.2 | 11 (Cool & Dry) |
| Beira | -19.820 | 34.870 | 4 | 24.55 | 1,483.9 | 33 (Hot & Wet) |
| Nampula | -15.136 | 39.293 | 424 | 23.45 | 1,274.1 | 23 (Moderate & Wet) |
| Chimoio | -19.120 | 33.470 | 706 | 20.59 | 1,231.5 | 13 (Cool & Wet) |
| Nacala | -14.519 | 40.715 | 91 | 25.00 | 1,082.9 | 32 (Hot & Moderate) |
| Quelimane | -17.880 | 36.890 | 4 | 24.96 | 1,361.5 | 33 (Hot & Wet) |
| Tete | -16.170 | 33.580 | 131 | 26.89 | 675.3 | 31 (Hot & Dry) |
| Xai-Xai | -25.040 | 33.640 | 4 | 23.85 | 951.2 | 22 (Moderate & Moderate) |
| Maxixe | -23.866 | 35.389 | 2 | 23.95 | 921.7 | 22 (Moderate & Moderate) |
| Inhambane | -23.858 | 35.340 | 25 | 23.75 | 998.5 | 22 (Moderate & Moderate) |
| Pemba | -12.983 | 40.532 | 46 | 25.49 | 929.6 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
