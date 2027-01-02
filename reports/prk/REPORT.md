# North Korea (PRK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 122,723 km² (2,095,023 grid pixels; `190,320` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (40.1°N, 127.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![North Korea Thermo-Pluviometric Map](../../outputs_web/prk/map_4x5.jpg)

![North Korea Climate-Topography Summary](../../outputs_web/prk/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-6.84°C` to `12.15°C` (median `7.66°C`, mean `6.91°C`, tertiles `T1 = 5.70°C`, `T2 = 9.18°C`).
- **Annual Precipitation (BIO12):** `479.5` to `2,422.2 mm/yr` (median `1,034.2 mm/yr`, mean `1,063.8 mm/yr`, tertiles `P1 = 920.8 mm/yr`, `P2 = 1154.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-91 m` to `2,553 m` (median `444 m`, mean `586 m`).
- **Dominant Bivariate Class:** **Hot & Moderate (Class 32)** covers `15.30%` (18,773.1 km²).
- **Empirical Lapse Rate:** `-6.27°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.961` for BIO1 vs elevation, `r = 0.034` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 18,668.48 | 15.21% | 3.40 | 793.1 | 1,041.5 |
| 21 | Moderate & Dry | `#F2B980` | 14,621.01 | 11.91% | 7.32 | 733.7 | 341.5 |
| 31 | Hot & Dry | `#D95F02` | 7,618.10 | 6.21% | 10.75 | 815.6 | 57.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 13,393.98 | 10.91% | 1.89 | 1,024.2 | 1,322.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 8,740.52 | 7.12% | 7.79 | 1,062.4 | 446.1 |
| 32 | Hot & Moderate | `#994D32` | 18,773.10 | 15.30% | 10.46 | 1,031.5 | 94.3 |
| 13 | Cool & Wet | `#1C6BA0` | 8,845.14 | 7.21% | 2.27 | 1,348.5 | 1,312.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 17,546.06 | 14.30% | 7.71 | 1,439.7 | 557.7 |
| 33 | Hot & Wet | `#2E1E36` | 14,516.39 | 11.83% | 10.39 | 1,326.2 | 158.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 12.15 | 1,409.9 | 5 | 38.694 | 128.339 |
| Coldest pixel | -6.84 | 2,047.9 | 2,512 | 41.984 | 128.079 |
| Wettest pixel | 4.40 | 2,422.2 | 1,384 | 38.646 | 128.146 |
| Driest pixel | 6.54 | 479.5 | 314 | 42.446 | 129.403 |
| Highest pixel | -6.82 | 2,025.7 | 2,554 | 41.980 | 128.073 |
| Lowest pixel | 11.41 | 799.1 | -91 | 38.591 | 125.145 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Pyongyang | 39.021 | 125.753 | 15 | 11.15 | 933.3 | 32 (Hot & Moderate) |
| Nampo | 38.769 | 125.451 | 3 | 11.35 | 856.2 | 31 (Hot & Dry) |
| Hamhung | 39.912 | 127.543 | 13 | 10.65 | 880.1 | 31 (Hot & Dry) |
| Chongjin | 41.785 | 129.790 | 4 | 8.61 | 619.8 | 21 (Moderate & Dry) |
| Sunchon | 39.424 | 125.939 | 47 | 10.52 | 993.1 | 32 (Hot & Moderate) |
| Kaesong | 37.964 | 126.564 | 33 | 11.65 | 1,378.2 | 33 (Hot & Wet) |
| Wonsan | 39.160 | 127.431 | 50 | 10.78 | 1,373.6 | 33 (Hot & Wet) |
| Kanggye | 40.973 | 126.603 | 400 | 7.71 | 779.6 | 21 (Moderate & Dry) |
| Sinuiju | 40.086 | 124.421 | 5 | 9.85 | 1,016.2 | 32 (Hot & Moderate) |
| Hyeson | 41.393 | 128.193 | 791 | 4.67 | 628.1 | 11 (Cool & Dry) |
| Haeju | 38.039 | 125.714 | 48 | 11.35 | 1,053.9 | 32 (Hot & Moderate) |
| Kimchaek | 40.672 | 129.203 | 0 | 9.42 | 656.2 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
