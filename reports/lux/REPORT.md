# Luxembourg (LUX) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 2,582 km² (2,332,268 grid pixels; `4,900` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (49.8°N, 6.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Luxembourg Thermo-Pluviometric Map](../../outputs_web/lux/map_4x5.jpg)

![Luxembourg Climate-Topography Summary](../../outputs_web/lux/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `7.55°C` to `10.25°C` (median `9.06°C`, mean `8.93°C`, tertiles `T1 = 8.81°C`, `T2 = 9.24°C`).
- **Annual Precipitation (BIO12):** `754.9` to `1,091.1 mm/yr` (median `909.4 mm/yr`, mean `914.6 mm/yr`, tertiles `P1 = 879.5 mm/yr`, `P2 = 943.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `129 m` to `573 m` (median `336 m`, mean `350 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `25.08%` (647.5 km²).
- **Empirical Lapse Rate:** `-4.25°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.945` for BIO1 vs elevation, `r = 0.743` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 44.09 | 1.71% | 8.63 | 863.2 | 396.0 |
| 21 | Moderate & Dry | `#F2B980` | 225.68 | 8.74% | 9.06 | 849.4 | 326.9 |
| 31 | Hot & Dry | `#D95F02` | 590.88 | 22.89% | 9.46 | 841.9 | 264.1 |
| 12 | Cool & Moderate | `#8AB8D8` | 169.02 | 6.55% | 8.53 | 915.2 | 405.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 441.15 | 17.09% | 9.06 | 908.9 | 336.6 |
| 32 | Hot & Moderate | `#994D32` | 250.47 | 9.70% | 9.45 | 906.2 | 279.5 |
| 13 | Cool & Wet | `#1C6BA0` | 647.53 | 25.08% | 8.20 | 995.7 | 455.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 193.82 | 7.51% | 9.01 | 972.6 | 351.8 |
| 33 | Hot & Wet | `#2E1E36` | 19.30 | 0.75% | 9.31 | 956.1 | 301.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 10.25 | 837.7 | 140 | 49.538 | 6.362 |
| Coldest pixel | 7.55 | 1,051.4 | 532 | 50.163 | 6.029 |
| Wettest pixel | 7.80 | 1,091.1 | 541 | 49.959 | 5.781 |
| Driest pixel | 9.85 | 754.9 | 158 | 49.821 | 6.471 |
| Highest pixel | 7.60 | 1,054.0 | 573 | 50.176 | 6.019 |
| Lowest pixel | 10.03 | 815.1 | 129 | 49.713 | 6.506 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Luxembourg | 49.612 | 6.130 | 320 | 9.37 | 853.2 | 31 (Hot & Dry) |
| Diekirch | 49.883 | 6.167 | 323 | 9.04 | 853.0 | 21 (Moderate & Dry) |
| Grevenmacher | 49.680 | 6.426 | 245 | 9.70 | 830.0 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
