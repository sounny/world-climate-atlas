# Belgium (BEL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 30,707 km² (2,500,060 grid pixels; `57,294` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (50.6°N, 4.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Belgium Thermo-Pluviometric Map](../../outputs_web/bel/map_4x5.jpg)

![Belgium Climate-Topography Summary](../../outputs_web/bel/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `6.85°C` to `11.23°C` (median `10.25°C`, mean `9.83°C`, tertiles `T1 = 9.65°C`, `T2 = 10.45°C`).
- **Annual Precipitation (BIO12):** `767.5` to `1,480.8 mm/yr` (median `872.5 mm/yr`, mean `938.4 mm/yr`, tertiles `P1 = 847.1 mm/yr`, `P2 = 956.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-107 m` to `705 m` (median `87 m`, mean `157 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `31.41%` (9,646.5 km²).
- **Empty Matrix Cells (`0.00%`):** 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-4.76°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.993` for BIO1 vs elevation, `r = 0.918` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.17 | 0.00% | 9.61 | 845.0 | 214.0 |
| 21 | Moderate & Dry | `#F2B980` | 2,045.51 | 6.66% | 10.31 | 828.5 | 72.7 |
| 31 | Hot & Dry | `#D95F02` | 8,190.06 | 26.67% | 10.58 | 823.5 | 20.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 568.87 | 1.85% | 9.27 | 934.9 | 260.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,354.72 | 20.69% | 10.11 | 888.2 | 109.0 |
| 32 | Hot & Moderate | `#994D32` | 3,312.21 | 10.79% | 10.55 | 860.2 | 17.3 |
| 13 | Cool & Wet | `#1C6BA0` | 9,646.54 | 31.41% | 8.72 | 1,116.6 | 362.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 589.22 | 1.92% | 9.75 | 985.3 | 178.0 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 11.23 | 809.1 | -31 | 50.604 | 3.479 |
| Coldest pixel | 6.85 | 1,328.4 | 676 | 50.412 | 6.362 |
| Wettest pixel | 6.96 | 1,480.8 | 672 | 50.504 | 6.078 |
| Driest pixel | 10.75 | 767.5 | -1 | 51.004 | 2.580 |
| Highest pixel | 6.85 | 1,324.7 | 705 | 50.409 | 6.367 |
| Lowest pixel | 11.03 | 806.3 | -107 | 50.604 | 3.476 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Brussels | 50.835 | 4.331 | 22 | 10.54 | 846.7 | 31 (Hot & Dry) |
| Antwerpen | 51.222 | 4.413 | 10 | 10.55 | 851.3 | 32 (Hot & Moderate) |
| Liège | 50.630 | 5.580 | 64 | 10.35 | 902.9 | 22 (Moderate & Moderate) |
| Gent | 51.030 | 3.700 | 4 | 10.55 | 830.0 | 31 (Hot & Dry) |
| Charleroi | 50.420 | 4.450 | 141 | 9.99 | 883.7 | 22 (Moderate & Moderate) |
| Brugge | 51.220 | 3.230 | 7 | 10.74 | 837.6 | 31 (Hot & Dry) |
| Namur | 50.470 | 4.870 | 91 | 10.16 | 835.5 | 21 (Moderate & Dry) |
| Mons | 50.446 | 3.939 | 29 | 10.55 | 776.9 | 31 (Hot & Dry) |
| Hasselt | 50.929 | 5.338 | 42 | 10.45 | 815.8 | 31 (Hot & Dry) |
| Arlon | 49.683 | 5.817 | 425 | 8.73 | 1,058.3 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
