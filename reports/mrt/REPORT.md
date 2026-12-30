# Mauritania (MRT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,041,197 km² (3,231,935 grid pixels; `1,301,824` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (20.3°N, 10.3°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mauritania Thermo-Pluviometric Map](../../outputs_web/mrt/map_4x5.jpg)

![Mauritania Climate-Topography Summary](../../outputs_web/mrt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `20.34°C` to `31.35°C` (median `26.95°C`, mean `27.32°C`, tertiles `T1 = 26.45°C`, `T2 = 28.25°C`).
- **Annual Precipitation (BIO12):** `22.3` to `545.9 mm/yr` (median `46.5 mm/yr`, mean `92.5 mm/yr`, tertiles `P1 = 34.7 mm/yr`, `P2 = 69.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-6 m` to `858 m` (median `291 m`, mean `260 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `27.84%` (289,856.5 km²).
- **Empty Matrix Cells (`0.00%`):** 31 (Hot & Dry).
- **Empirical Lapse Rate:** `-2.59°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.566` for BIO1 vs elevation, `r = -0.396` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 235,443.47 | 22.61% | 25.24 | 29.6 | 333.7 |
| 21 | Moderate & Dry | `#F2B980` | 111,622.30 | 10.72% | 26.86 | 28.0 | 306.2 |
| 31 | Hot & Dry | `#D95F02` | 0.00 | 0.00% | - | - | - |
| 12 | Cool & Moderate | `#8AB8D8` | 98,988.19 | 9.51% | 25.45 | 40.7 | 330.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 187,672.12 | 18.02% | 27.03 | 48.3 | 283.3 |
| 32 | Hot & Moderate | `#994D32` | 60,405.14 | 5.80% | 28.98 | 58.1 | 131.2 |
| 13 | Cool & Wet | `#1C6BA0` | 4,427.43 | 0.43% | 25.52 | 137.1 | 79.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 52,781.89 | 5.07% | 27.67 | 111.8 | 238.7 |
| 33 | Hot & Wet | `#2E1E36` | 289,856.45 | 27.84% | 29.62 | 217.6 | 177.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 31.35 | 221.9 | 69 | 17.284 | -12.334 |
| Coldest pixel | 20.34 | 27.0 | 5 | 20.925 | -17.064 |
| Wettest pixel | 30.46 | 545.9 | 49 | 14.943 | -12.377 |
| Driest pixel | 27.53 | 22.3 | 217 | 24.998 | -4.870 |
| Highest pixel | 23.01 | 49.9 | 858 | 22.660 | -12.579 |
| Lowest pixel | 26.37 | 53.8 | -6 | 19.188 | -16.044 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Nouakchott | 18.086 | -15.975 | 6 | 25.20 | 65.9 | 12 (Cool & Moderate) |
| Nema | 16.617 | -7.250 | 281 | 29.78 | 243.1 | 33 (Hot & Wet) |
| Nouadhibou | 20.900 | -17.056 | 8 | 20.35 | 26.9 | 11 (Cool & Dry) |
| Kiffa | 16.620 | -11.400 | 124 | 30.62 | 249.9 | 33 (Hot & Wet) |
| Zouirat | 22.730 | -12.483 | 368 | 25.25 | 42.2 | 12 (Cool & Moderate) |
| Rosso | 16.524 | -15.813 | 2 | 28.10 | 228.8 | 23 (Moderate & Wet) |
| Atar | 20.517 | -13.050 | 226 | 28.92 | 61.1 | 32 (Hot & Moderate) |
| Kaédi | 16.150 | -13.500 | 14 | 30.95 | 278.1 | 33 (Hot & Wet) |
| Tidjikdja | 18.550 | -11.417 | 393 | 28.24 | 88.7 | 23 (Moderate & Wet) |
| Boutilimit | 17.550 | -14.700 | 59 | 28.68 | 131.2 | 33 (Hot & Wet) |
| Bogue | 16.590 | -14.270 | 10 | 30.45 | 223.2 | 33 (Hot & Wet) |
| Aleg | 17.058 | -13.909 | 34 | 30.15 | 186.4 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
