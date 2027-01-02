# Spratly Islands (XSP) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 1.47 km² (290 grid pixels; `25` overlapping CHELSA ~1 km source cells, tier: `small`)  
**Projection:** Lambert Azimuthal Equal-Area (10.8°N, 114.5°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Spratly Islands Thermo-Pluviometric Map](../../outputs_web/xsp/map_4x5.jpg)

![Spratly Islands Climate-Topography Summary](../../outputs_web/xsp/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `27.05°C` to `27.15°C` (median `27.05°C`, mean `27.05°C`, tertiles `T1 = 27.05°C`, `T2 = 27.05°C`).
- **Annual Precipitation (BIO12):** `2136.2` to `2,482.7 mm/yr` (median `2,363.6 mm/yr`, mean `2,287.9 mm/yr`, tertiles `P1 = 2140.7 mm/yr`, `P2 = 2364.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `11 m` (median `2 m`, mean `3 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `33.45%` (0.5 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 21 (Moderate & Dry), 12 (Cool & Moderate), 22 (Moderate & Moderate), 13 (Cool & Wet), 23 (Moderate & Wet).
- **Scale Note:** This unit overlaps fewer than 100 native ~1 km CHELSA cells (`tier = small`), so within-country gradients reflect a coarse climatological sample.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 0.00 | 0.00% | - | - | - |
| 31 | Hot & Dry | `#D95F02` | 0.49 | 33.45% | 27.05 | 2,136.8 | 3.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 0.00 | 0.00% | - | - | - |
| 22 | Moderate & Moderate | `#9E93A6` | 0.00 | 0.00% | - | - | - |
| 32 | Hot & Moderate | `#994D32` | 0.49 | 33.10% | 27.05 | 2,326.6 | 2.5 |
| 13 | Cool & Wet | `#1C6BA0` | 0.00 | 0.00% | - | - | - |
| 23 | Moderate & Wet | `#2E4A6E` | 0.00 | 0.00% | - | - | - |
| 33 | Hot & Wet | `#2E1E36` | 0.49 | 33.45% | 27.06 | 2,400.7 | 2.3 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.15 | 2,474.9 | 0 | 10.817 | 115.822 |
| Coldest pixel | 27.05 | 2,411.3 | 2 | 11.454 | 114.355 |
| Wettest pixel | 27.15 | 2,482.7 | 0 | 10.730 | 115.804 |
| Driest pixel | 27.05 | 2,136.2 | 0 | 10.375 | 114.367 |
| Highest pixel | 27.05 | 2,136.3 | 11 | 10.377 | 114.368 |
| Lowest pixel | 27.05 | 2,374.6 | -0 | 11.080 | 115.023 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
