# Switzerland (CHE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 41,235 km² (2,035,709 grid pixels; `71,470` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.8°N, 8.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Switzerland Thermo-Pluviometric Map](../../outputs_web/che/map_4x5.jpg)

![Switzerland Climate-Topography Summary](../../outputs_web/che/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-14.29°C` to `13.25°C` (median `6.45°C`, mean `4.94°C`, tertiles `T1 = 2.73°C`, `T2 = 8.78°C`).
- **Annual Precipitation (BIO12):** `611.2` to `3,497.4 mm/yr` (median `1,543.1 mm/yr`, mean `1,633.9 mm/yr`, tertiles `P1 = 1350.1 mm/yr`, `P2 = 1770.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `193 m` to `4,508 m` (median `1,088 m`, mean `1,309 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `23.15%` (9,545.7 km²).
- **Empirical Lapse Rate:** `-6.04°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.994` for BIO1 vs elevation, `r = 0.588` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,558.00 | 3.78% | -0.25 | 1,185.4 | 2,140.2 |
| 21 | Moderate & Dry | `#F2B980` | 2,641.28 | 6.41% | 6.44 | 1,139.6 | 1,060.0 |
| 31 | Hot & Dry | `#D95F02` | 9,545.69 | 23.15% | 9.97 | 1,167.1 | 501.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 3,527.20 | 8.55% | -1.50 | 1,575.2 | 2,327.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 6,609.14 | 16.03% | 6.66 | 1,554.6 | 1,041.2 |
| 32 | Hot & Moderate | `#994D32` | 3,608.63 | 8.75% | 9.88 | 1,507.0 | 554.2 |
| 13 | Cool & Wet | `#1C6BA0` | 8,659.78 | 21.00% | -1.45 | 2,271.7 | 2,306.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 4,494.52 | 10.90% | 5.30 | 2,063.2 | 1,257.8 |
| 33 | Hot & Wet | `#2E1E36` | 590.68 | 1.43% | 10.64 | 1,967.9 | 556.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 13.25 | 2,109.5 | 193 | 46.103 | 8.704 |
| Coldest pixel | -14.29 | 2,322.3 | 4,410 | 45.929 | 7.871 |
| Wettest pixel | -4.86 | 3,497.4 | 2,931 | 46.412 | 8.487 |
| Driest pixel | 5.41 | 611.2 | 1,233 | 46.634 | 10.462 |
| Highest pixel | -14.00 | 2,259.2 | 4,508 | 45.938 | 7.868 |
| Lowest pixel | 12.70 | 1,638.5 | 193 | 46.178 | 8.832 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bern | 46.917 | 7.467 | 566 | 9.48 | 1,206.0 | 31 (Hot & Dry) |
| Geneva | 46.210 | 6.140 | 398 | 11.29 | 1,092.2 | 31 (Hot & Dry) |
| Zürich | 47.382 | 8.548 | 483 | 9.98 | 1,127.8 | 31 (Hot & Dry) |
| Basel | 47.580 | 7.590 | 253 | 10.85 | 1,009.2 | 31 (Hot & Dry) |
| Lausanne | 46.530 | 6.650 | 594 | 10.59 | 1,533.2 | 32 (Hot & Moderate) |
| Luzern | 47.050 | 8.280 | 530 | 9.92 | 1,578.8 | 32 (Hot & Moderate) |
| Lugano | 46.000 | 8.967 | 270 | 13.07 | 1,907.0 | 33 (Hot & Wet) |
| Biel | 47.167 | 7.250 | 564 | 9.04 | 1,322.2 | 31 (Hot & Dry) |
| Saint Gallen | 47.423 | 9.362 | 718 | 8.54 | 1,494.8 | 22 (Moderate & Moderate) |
| Chur | 46.850 | 9.500 | 564 | 9.47 | 994.9 | 31 (Hot & Dry) |
| Schaffhausen | 47.706 | 8.633 | 455 | 9.77 | 986.3 | 31 (Hot & Dry) |
| Fribourg | 46.800 | 7.150 | 629 | 9.29 | 1,258.2 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
