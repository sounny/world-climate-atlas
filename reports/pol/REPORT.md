# Poland (POL) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 312,417 km² (3,958,544 grid pixels; `593,589` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (52.1°N, 19.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Poland Thermo-Pluviometric Map](../../outputs_web/pol/map_4x5.jpg)

![Poland Climate-Topography Summary](../../outputs_web/pol/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-2.45°C` to `9.75°C` (median `8.36°C`, mean `8.29°C`, tertiles `T1 = 8.05°C`, `T2 = 8.65°C`).
- **Annual Precipitation (BIO12):** `493.1` to `2,329.4 mm/yr` (median `619.7 mm/yr`, mean `647.7 mm/yr`, tertiles `P1 = 591.0 mm/yr`, `P2 = 653.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-78 m` to `2,315 m` (median `148 m`, mean `175 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `14.83%` (46,329.2 km²).
- **Empirical Lapse Rate:** `-4.84°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.552` for BIO1 vs elevation, `r = 0.783` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 13,639.49 | 4.37% | 7.77 | 574.1 | 130.5 |
| 21 | Moderate & Dry | `#F2B980` | 46,329.22 | 14.83% | 8.35 | 558.7 | 123.7 |
| 31 | Hot & Dry | `#D95F02` | 44,170.07 | 14.14% | 8.97 | 560.4 | 101.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 39,213.44 | 12.55% | 7.61 | 623.2 | 148.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 30,850.45 | 9.87% | 8.35 | 618.2 | 190.8 |
| 32 | Hot & Moderate | `#994D32` | 34,075.21 | 10.91% | 9.03 | 619.0 | 134.4 |
| 13 | Cool & Wet | `#1C6BA0` | 46,075.17 | 14.75% | 7.31 | 806.3 | 318.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 31,769.02 | 10.17% | 8.36 | 734.1 | 200.3 |
| 33 | Hot & Wet | `#2E1E36` | 26,294.90 | 8.42% | 8.92 | 714.9 | 197.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 9.75 | 608.2 | 36 | 52.029 | 14.743 |
| Coldest pixel | -2.45 | 2,318.4 | 2,315 | 49.182 | 20.087 |
| Wettest pixel | -1.81 | 2,329.4 | 2,208 | 49.187 | 20.060 |
| Driest pixel | 8.55 | 493.1 | 29 | 53.245 | 18.362 |
| Highest pixel | -2.45 | 2,318.4 | 2,315 | 49.182 | 20.087 |
| Lowest pixel | 9.19 | 590.8 | -78 | 51.242 | 19.273 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Warsaw | 52.231 | 21.005 | 118 | 8.45 | 583.7 | 21 (Moderate & Dry) |
| Katowice | 50.260 | 19.020 | 271 | 8.71 | 777.8 | 33 (Hot & Wet) |
| Łódź | 51.768 | 19.458 | 220 | 8.25 | 612.9 | 22 (Moderate & Moderate) |
| Kraków | 50.062 | 19.958 | 208 | 8.95 | 686.8 | 33 (Hot & Wet) |
| Gdańsk | 54.360 | 18.640 | 16 | 8.30 | 572.0 | 21 (Moderate & Dry) |
| Bytom | 50.350 | 18.910 | 283 | 8.65 | 771.3 | 33 (Hot & Wet) |
| Wrocław | 51.110 | 17.030 | 126 | 9.35 | 575.4 | 31 (Hot & Dry) |
| Poznań | 52.406 | 16.900 | 92 | 8.86 | 547.2 | 31 (Hot & Dry) |
| Gliwice | 50.330 | 18.670 | 271 | 8.83 | 721.0 | 33 (Hot & Wet) |
| Szczecin | 53.420 | 14.530 | 16 | 8.94 | 553.4 | 31 (Hot & Dry) |
| Bydgoszcz | 53.120 | 18.010 | 43 | 8.54 | 516.2 | 21 (Moderate & Dry) |
| Lublin | 51.250 | 22.573 | 176 | 8.37 | 579.2 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
