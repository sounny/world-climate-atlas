# Argentina (ARG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** South America  
**Mapped Area:** 2,780,216 km² (1,235,922 grid pixels; `4,019,143` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (35.4°S, 65.2°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Argentina Thermo-Pluviometric Map](../../outputs_web/arg/map_4x5.jpg)

![Argentina Climate-Topography Summary](../../outputs_web/arg/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-20.24°C` to `24.25°C` (median `15.65°C`, mean `14.54°C`, tertiles `T1 = 13.26°C`, `T2 = 17.65°C`).
- **Annual Precipitation (BIO12):** `57.2` to `6,427.3 mm/yr` (median `724.9 mm/yr`, mean `740.5 mm/yr`, tertiles `P1 = 425.2 mm/yr`, `P2 = 930.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-108 m` to `6,565 m` (median `274 m`, mean `705 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `21.43%` (595,779.9 km²).
- **Empirical Lapse Rate:** `-4.08°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.696` for BIO1 vs elevation, `r = -0.173` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 595,779.90 | 21.43% | 8.63 | 281.3 | 1,251.2 |
| 21 | Moderate & Dry | `#F2B980` | 252,543.25 | 9.08% | 15.12 | 289.9 | 479.4 |
| 31 | Hot & Dry | `#D95F02` | 78,415.59 | 2.82% | 19.34 | 258.2 | 596.5 |
| 12 | Cool & Moderate | `#8AB8D8` | 208,554.12 | 7.50% | 5.60 | 617.8 | 2,229.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 372,797.44 | 13.41% | 15.65 | 703.0 | 321.7 |
| 32 | Hot & Moderate | `#994D32` | 345,387.18 | 12.42% | 21.37 | 738.0 | 284.2 |
| 13 | Cool & Wet | `#1C6BA0` | 122,404.72 | 4.40% | 4.40 | 1,619.8 | 1,977.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 300,397.03 | 10.80% | 16.01 | 1,033.5 | 205.6 |
| 33 | Hot & Wet | `#2E1E36` | 503,937.00 | 18.13% | 20.25 | 1,276.1 | 117.7 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 24.25 | 863.0 | 254 | -22.355 | -62.535 |
| Coldest pixel | -20.24 | 1,287.5 | 6,331 | -32.657 | -70.012 |
| Wettest pixel | -8.20 | 6,427.3 | 2,308 | -49.945 | -73.556 |
| Driest pixel | 7.26 | 57.2 | 3,446 | -25.847 | -68.060 |
| Highest pixel | -15.19 | 409.0 | 6,565 | -27.768 | -68.782 |
| Lowest pixel | 11.42 | 227.0 | -108 | -49.591 | -68.339 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Buenos Aires | -34.611 | -58.432 | 28 | 16.85 | 1,177.7 | 23 (Moderate & Wet) |
| Córdoba | -31.398 | -64.184 | 418 | 17.31 | 876.6 | 22 (Moderate & Moderate) |
| Rosario | -32.949 | -60.668 | 30 | 17.65 | 1,072.6 | 33 (Hot & Wet) |
| Mendoza | -32.881 | -68.819 | 722 | 16.55 | 235.9 | 21 (Moderate & Dry) |
| Tucumán | -26.814 | -65.219 | 448 | 19.54 | 1,180.8 | 33 (Hot & Wet) |
| La Plata | -34.923 | -57.954 | 23 | 16.66 | 1,114.6 | 23 (Moderate & Wet) |
| Mar del Plata | -38.000 | -57.580 | 18 | 14.25 | 941.1 | 23 (Moderate & Wet) |
| Salta | -24.783 | -65.417 | 1,187 | 17.38 | 787.4 | 22 (Moderate & Moderate) |
| Santa Fe | -31.624 | -60.690 | 21 | 18.65 | 1,125.1 | 33 (Hot & Wet) |
| San Juan | -31.550 | -68.520 | 626 | 17.81 | 93.6 | 31 (Hot & Dry) |
| San Luis | -33.300 | -66.350 | 723 | 17.49 | 1,111.5 | 23 (Moderate & Wet) |
| Resistencia | -27.460 | -58.990 | 53 | 21.25 | 1,489.4 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
