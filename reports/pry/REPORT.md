# Paraguay (PRY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 399,291 km² (2,833,683 grid pixels; `510,244` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (23.2°S, 58.4°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Paraguay Thermo-Pluviometric Map](../../outputs_web/pry/map_4x5.jpg)

![Paraguay Climate-Topography Summary](../../outputs_web/pry/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.99°C` to `25.95°C` (median `23.85°C`, mean `23.58°C`, tertiles `T1 = 23.05°C`, `T2 = 24.25°C`).
- **Annual Precipitation (BIO12):** `692.5` to `2,321.5 mm/yr` (median `1,286.2 mm/yr`, mean `1,303.4 mm/yr`, tertiles `P1 = 1062.3 mm/yr`, `P2 = 1551.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `45 m` to `809 m` (median `140 m`, mean `163 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `27.66%` (110,438.3 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry).
- **Empirical Lapse Rate:** `-4.09°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.209` for BIO1 vs elevation, `r = 0.074` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 46,029.99 | 11.53% | 23.96 | 829.7 | 185.3 |
| 31 | Hot & Dry | `#D95F02` | 87,067.02 | 21.81% | 24.95 | 899.7 | 186.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 21,797.05 | 5.46% | 22.54 | 1,453.0 | 87.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 57,176.87 | 14.32% | 23.60 | 1,333.9 | 100.1 |
| 32 | Hot & Moderate | `#994D32` | 54,123.09 | 13.55% | 24.91 | 1,178.8 | 110.6 |
| 13 | Cool & Wet | `#1C6BA0` | 110,438.30 | 27.66% | 21.91 | 1,768.6 | 208.3 |
| 23 | Moderate & Wet | `#2E4A6E` | 22,643.21 | 5.67% | 23.47 | 1,625.8 | 160.2 |
| 33 | Hot & Wet | `#2E1E36` | 15.50 | 0.00% | 24.35 | 1,581.2 | 152.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 25.95 | 1,016.5 | 123 | -19.590 | -59.529 |
| Coldest pixel | 18.99 | 2,065.9 | 757 | -25.901 | -56.163 |
| Wettest pixel | 20.86 | 2,321.5 | 195 | -27.246 | -55.687 |
| Driest pixel | 24.15 | 692.5 | 195 | -22.486 | -61.361 |
| Highest pixel | 19.08 | 2,078.3 | 809 | -25.901 | -56.159 |
| Lowest pixel | 21.55 | 1,488.9 | 45 | -27.154 | -58.607 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Asunción | -25.291 | -57.626 | 122 | 22.51 | 1,469.5 | 12 (Cool & Moderate) |
| San Lorenzo | -25.340 | -57.520 | 125 | 22.47 | 1,620.8 | 13 (Cool & Wet) |
| Encarnación | -27.347 | -55.874 | 80 | 21.55 | 1,811.2 | 13 (Cool & Wet) |
| Ciudad del Este | -25.517 | -54.616 | 189 | 22.15 | 1,848.7 | 13 (Cool & Wet) |
| Pedro Juan Caballero | -22.545 | -55.760 | 631 | 21.75 | 1,716.1 | 13 (Cool & Wet) |
| Coronel Oviedo | -25.450 | -56.440 | 160 | 22.35 | 1,759.3 | 13 (Cool & Wet) |
| Concepción | -23.406 | -57.434 | 84 | 23.85 | 1,385.4 | 22 (Moderate & Moderate) |
| Villarrica | -25.750 | -56.433 | 141 | 22.05 | 1,698.0 | 13 (Cool & Wet) |
| Itá | -25.510 | -57.360 | 122 | 22.34 | 1,535.2 | 12 (Cool & Moderate) |
| Ypacaraí | -25.410 | -57.280 | 78 | 22.64 | 1,535.6 | 12 (Cool & Moderate) |
| Pilar | -26.869 | -58.300 | 57 | 21.85 | 1,486.0 | 12 (Cool & Moderate) |
| Caacupé | -25.387 | -57.140 | 176 | 22.06 | 1,818.0 | 13 (Cool & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
