# Swaziland (SWZ) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 17,380 km² (3,331,098 grid pixels; `23,059` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (26.6°S, 31.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Swaziland Thermo-Pluviometric Map](../../outputs_web/swz/map_4x5.jpg)

![Swaziland Climate-Topography Summary](../../outputs_web/swz/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `12.47°C` to `22.85°C` (median `20.14°C`, mean `19.49°C`, tertiles `T1 = 18.38°C`, `T2 = 21.07°C`).
- **Annual Precipitation (BIO12):** `509.9` to `1,302.2 mm/yr` (median `814.2 mm/yr`, mean `826.2 mm/yr`, tertiles `P1 = 743.7 mm/yr`, `P2 = 882.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `40 m` to `1,849 m` (median `509 m`, mean `628 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `27.30%` (4,744.8 km²).
- **Empirical Lapse Rate:** `-5.45°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.993` for BIO1 vs elevation, `r = 0.827` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 13.98 | 0.08% | 17.91 | 734.3 | 861.2 |
| 21 | Moderate & Dry | `#F2B980` | 1,034.73 | 5.95% | 20.54 | 697.4 | 438.2 |
| 31 | Hot & Dry | `#D95F02` | 4,744.75 | 27.30% | 21.88 | 654.9 | 255.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,545.40 | 8.89% | 17.37 | 844.2 | 960.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 3,227.95 | 18.57% | 20.03 | 809.0 | 516.4 |
| 32 | Hot & Moderate | `#994D32` | 1,020.11 | 5.87% | 21.56 | 786.2 | 308.2 |
| 13 | Cool & Wet | `#1C6BA0` | 4,234.08 | 24.36% | 16.45 | 1,024.4 | 1,134.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,530.77 | 8.81% | 19.36 | 940.3 | 630.9 |
| 33 | Hot & Wet | `#2E1E36` | 28.61 | 0.16% | 21.26 | 889.0 | 343.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 22.85 | 573.5 | 78 | -26.788 | 31.971 |
| Coldest pixel | 12.47 | 1,166.1 | 1,808 | -26.171 | 31.054 |
| Wettest pixel | 14.45 | 1,302.2 | 1,473 | -26.280 | 31.112 |
| Driest pixel | 22.34 | 509.9 | 167 | -27.038 | 31.962 |
| Highest pixel | 12.67 | 1,091.2 | 1,849 | -25.921 | 31.127 |
| Lowest pixel | 22.53 | 739.6 | 40 | -26.833 | 32.116 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Mbabane | -26.317 | 31.133 | 1,202 | 16.08 | 1,256.1 | 13 (Cool & Wet) |
| Manzini | -26.495 | 31.388 | 627 | 19.23 | 869.0 | 22 (Moderate & Moderate) |
| Lobamba | -26.467 | 31.200 | 693 | 18.89 | 963.7 | 23 (Moderate & Wet) |
| Siteki | -26.455 | 31.952 | 655 | 19.68 | 861.8 | 22 (Moderate & Moderate) |
| Piggs Peak | -25.961 | 31.247 | 1,013 | 17.19 | 1,019.1 | 13 (Cool & Wet) |
| Golela | -27.296 | 31.900 | 155 | 22.21 | 561.0 | 31 (Hot & Dry) |
| Hlatikulu | -26.961 | 31.310 | 1,044 | 16.73 | 873.5 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
