# Finland (FIN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 337,360 km² (1,533,918 grid pixels; `919,606` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (64.5°N, 26.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Finland Thermo-Pluviometric Map](../../outputs_web/fin/map_4x5.jpg)

![Finland Climate-Topography Summary](../../outputs_web/fin/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-5.41°C` to `6.55°C` (median `2.71°C`, mean `2.38°C`, tertiles `T1 = 1.45°C`, `T2 = 3.60°C`).
- **Annual Precipitation (BIO12):** `493.2` to `1,067.7 mm/yr` (median `735.1 mm/yr`, mean `743.5 mm/yr`, tertiles `P1 = 707.0 mm/yr`, `P2 = 769.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-40 m` to `1,292 m` (median `136 m`, mean `156 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `16.68%` (56,269.6 km²).
- **Empirical Lapse Rate:** `-7.28°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.805` for BIO1 vs elevation, `r = 0.289` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 30,206.58 | 8.95% | -0.33 | 656.7 | 256.8 |
| 21 | Moderate & Dry | `#F2B980` | 25,977.25 | 7.70% | 3.15 | 682.5 | 101.5 |
| 31 | Hot & Dry | `#D95F02` | 56,269.60 | 16.68% | 4.30 | 671.5 | 76.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 29,823.23 | 8.84% | -0.02 | 740.6 | 245.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 38,228.00 | 11.33% | 2.92 | 736.7 | 130.2 |
| 32 | Hot & Moderate | `#994D32` | 44,402.20 | 13.16% | 4.49 | 733.0 | 92.6 |
| 13 | Cool & Wet | `#1C6BA0` | 51,652.97 | 15.31% | 0.38 | 837.1 | 252.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 49,018.83 | 14.53% | 2.15 | 818.9 | 153.1 |
| 33 | Hot & Wet | `#2E1E36` | 11,781.63 | 3.49% | 4.60 | 789.6 | 93.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 6.55 | 592.1 | 1 | 59.788 | 21.361 |
| Coldest pixel | -5.41 | 1,049.0 | 1,292 | 69.287 | 21.353 |
| Wettest pixel | 0.28 | 1,067.7 | 344 | 65.793 | 27.998 |
| Driest pixel | -0.30 | 493.2 | 162 | 69.405 | 25.841 |
| Highest pixel | -5.41 | 1,049.0 | 1,292 | 69.287 | 21.353 |
| Lowest pixel | 1.95 | 848.0 | -40 | 65.783 | 24.700 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Helsinki | 60.164 | 24.933 | 17 | 5.24 | 666.7 | 31 (Hot & Dry) |
| Tampere | 61.500 | 23.750 | 103 | 4.44 | 689.6 | 31 (Hot & Dry) |
| Turku | 60.454 | 22.255 | 20 | 5.45 | 753.7 | 32 (Hot & Moderate) |
| Oulu | 65.000 | 25.470 | 8 | 2.66 | 677.8 | 21 (Moderate & Dry) |
| Lahti | 60.994 | 25.665 | 116 | 4.48 | 673.2 | 31 (Hot & Dry) |
| Jyväskylä | 62.260 | 25.750 | 103 | 3.78 | 677.5 | 31 (Hot & Dry) |
| Kuopio | 62.894 | 27.695 | 82 | 3.35 | 721.5 | 22 (Moderate & Moderate) |
| Pori | 61.479 | 21.775 | 10 | 5.21 | 625.8 | 31 (Hot & Dry) |
| Lappeenranta | 61.067 | 28.183 | 81 | 4.43 | 718.2 | 32 (Hot & Moderate) |
| Joensuu | 62.600 | 29.767 | 80 | 3.21 | 721.2 | 22 (Moderate & Moderate) |
| Hämeenlinna | 60.997 | 24.472 | 87 | 4.75 | 674.5 | 31 (Hot & Dry) |
| Kokkola | 63.833 | 23.117 | 10 | 3.75 | 597.8 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
