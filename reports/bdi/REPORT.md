# Burundi (BDI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 26,933 km² (2,841,147 grid pixels; `32,238` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (3.4°S, 29.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Burundi Thermo-Pluviometric Map](../../outputs_web/bdi/map_4x5.jpg)

![Burundi Climate-Topography Summary](../../outputs_web/bdi/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.29°C` to `25.85°C` (median `20.03°C`, mean `20.30°C`, tertiles `T1 = 19.43°C`, `T2 = 20.98°C`).
- **Annual Precipitation (BIO12):** `484.0` to `2,925.8 mm/yr` (median `1,224.8 mm/yr`, mean `1,333.0 mm/yr`, tertiles `P1 = 1097.6 mm/yr`, `P2 = 1366.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `770 m` to `2,678 m` (median `1,552 m`, mean `1,507 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `21.47%` (5,782.5 km²).
- **Empirical Lapse Rate:** `-6.23°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.990` for BIO1 vs elevation, `r = 0.459` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,054.34 | 3.91% | 18.86 | 997.4 | 1,760.6 |
| 21 | Moderate & Dry | `#F2B980` | 2,811.27 | 10.44% | 20.13 | 981.4 | 1,556.1 |
| 31 | Hot & Dry | `#D95F02` | 5,112.12 | 18.98% | 22.72 | 921.3 | 1,153.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 2,140.87 | 7.95% | 18.75 | 1,259.4 | 1,760.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,908.62 | 18.23% | 20.10 | 1,227.0 | 1,546.7 |
| 32 | Hot & Moderate | `#994D32` | 1,928.25 | 7.16% | 22.94 | 1,193.3 | 1,102.1 |
| 13 | Cool & Wet | `#1C6BA0` | 5,782.53 | 21.47% | 17.38 | 1,891.5 | 1,930.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,257.83 | 4.67% | 19.99 | 1,675.5 | 1,519.0 |
| 33 | Hot & Wet | `#2E1E36` | 1,937.37 | 7.19% | 23.44 | 1,712.0 | 985.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.85 | 745.6 | 770 | -3.472 | 29.238 |
| Coldest pixel | 12.29 | 2,647.6 | 2,647 | -3.646 | 29.529 |
| Wettest pixel | 14.08 | 2,925.8 | 2,353 | -3.655 | 29.471 |
| Driest pixel | 24.95 | 484.0 | 823 | -2.929 | 29.121 |
| Highest pixel | 12.39 | 2,656.0 | 2,678 | -3.642 | 29.529 |
| Lowest pixel | 25.39 | 936.4 | 770 | -3.350 | 29.292 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bujumbura | -3.376 | 29.360 | 798 | 25.13 | 1,489.3 | 33 (Hot & Wet) |
| Muyinga | -2.852 | 30.317 | 1,703 | 19.27 | 1,401.9 | 13 (Cool & Wet) |
| Ruyigi | -3.481 | 30.244 | 1,608 | 19.80 | 991.7 | 21 (Moderate & Dry) |
| Gitega | -3.426 | 29.844 | 1,640 | 19.90 | 1,180.5 | 22 (Moderate & Moderate) |
| Ngozi | -2.912 | 29.825 | 1,831 | 18.67 | 1,189.0 | 12 (Cool & Moderate) |
| Rutana | -3.931 | 29.993 | 1,770 | 18.94 | 1,013.2 | 11 (Cool & Dry) |
| Bururi | -3.951 | 29.617 | 1,848 | 17.08 | 1,985.9 | 13 (Cool & Wet) |
| Makamba | -4.133 | 29.800 | 1,481 | 20.29 | 1,289.2 | 22 (Moderate & Moderate) |
| Kayanza | -2.900 | 29.567 | 2,112 | 16.59 | 1,579.1 | 13 (Cool & Wet) |
| Muramvya | -3.261 | 29.612 | 1,919 | 17.60 | 2,383.2 | 13 (Cool & Wet) |
| Bubanza | -3.083 | 29.367 | 945 | 23.68 | 1,438.1 | 33 (Hot & Wet) |
| Karusi | -3.100 | 30.163 | 1,611 | 19.64 | 1,198.4 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
