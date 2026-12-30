# Netherlands (NLD) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 37,688 km² (2,281,982 grid pixels; `73,155` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (52.3°N, 5.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Netherlands Thermo-Pluviometric Map](../../outputs_web/nld/map_4x5.jpg)

![Netherlands Climate-Topography Summary](../../outputs_web/nld/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.96°C` to `10.75°C` (median `10.15°C`, mean `10.08°C`, tertiles `T1 = 9.95°C`, `T2 = 10.25°C`).
- **Annual Precipitation (BIO12):** `781.7` to `1,065.0 mm/yr` (median `877.1 mm/yr`, mean `877.2 mm/yr`, tertiles `P1 = 865.8 mm/yr`, `P2 = 888.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-12 m` to `367 m` (median `3 m`, mean `10 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `24.01%` (9,047.7 km²).
- **Empirical Lapse Rate:** `-1.51°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.041` for BIO1 vs elevation, `r = -0.014` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,966.51 | 5.22% | 9.61 | 845.3 | 9.2 |
| 21 | Moderate & Dry | `#F2B980` | 1,548.33 | 4.11% | 10.08 | 859.3 | 20.5 |
| 31 | Hot & Dry | `#D95F02` | 9,047.69 | 24.01% | 10.42 | 839.0 | 13.3 |
| 12 | Cool & Moderate | `#8AB8D8` | 4,795.68 | 12.72% | 9.69 | 877.8 | 6.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,393.55 | 11.66% | 10.08 | 877.9 | 6.1 |
| 32 | Hot & Moderate | `#994D32` | 3,373.31 | 8.95% | 10.36 | 874.9 | 4.8 |
| 13 | Cool & Wet | `#1C6BA0` | 4,849.04 | 12.87% | 9.67 | 911.9 | 19.6 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,779.54 | 12.68% | 10.08 | 909.3 | 6.6 |
| 33 | Hot & Wet | `#2E1E36` | 2,933.96 | 7.78% | 10.31 | 917.2 | 1.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 10.75 | 840.8 | -0 | 51.563 | 3.531 |
| Coldest pixel | 8.96 | 1,047.5 | 344 | 50.746 | 6.030 |
| Wettest pixel | 8.97 | 1,065.0 | 338 | 50.745 | 6.039 |
| Driest pixel | 10.55 | 781.7 | 29 | 51.123 | 6.079 |
| Highest pixel | 9.07 | 1,030.7 | 367 | 50.743 | 6.024 |
| Lowest pixel | 10.35 | 849.8 | -12 | 51.717 | 5.117 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Amsterdam | 52.352 | 4.915 | 4 | 10.05 | 945.8 | 23 (Moderate & Wet) |
| The Hague | 52.080 | 4.270 | 7 | 10.35 | 939.3 | 33 (Hot & Wet) |
| Rotterdam | 51.922 | 4.478 | 6 | 10.25 | 920.4 | 33 (Hot & Wet) |
| Utrecht | 52.100 | 5.120 | 4 | 10.05 | 901.1 | 23 (Moderate & Wet) |
| Eindhoven | 51.430 | 5.500 | 27 | 10.45 | 826.1 | 31 (Hot & Dry) |
| Haarlem | 52.380 | 4.630 | 5 | 10.25 | 941.8 | 33 (Hot & Wet) |
| Groningen | 53.220 | 6.580 | 4 | 9.45 | 873.7 | 12 (Cool & Moderate) |
| Arnhem | 51.988 | 5.923 | 23 | 10.05 | 934.7 | 23 (Moderate & Wet) |
| 's-Hertogenbosch | 51.683 | 5.317 | 6 | 10.35 | 836.4 | 31 (Hot & Dry) |
| Leeuwarden | 53.250 | 5.783 | 1 | 9.75 | 870.0 | 12 (Cool & Moderate) |
| Maastricht | 50.853 | 5.677 | 63 | 10.41 | 846.4 | 31 (Hot & Dry) |
| Zwolle | 52.524 | 6.097 | 6 | 9.85 | 888.7 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
