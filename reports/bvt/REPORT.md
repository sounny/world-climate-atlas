# Bouvet Island (BVT) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Antarctica  
**Mapped Area:** 50 km² (1,716,493 grid pixels; `194` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (54.4°S, 3.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Bouvet Island Thermo-Pluviometric Map](../../outputs_web/bvt/map_4x5.jpg)

![Bouvet Island Climate-Topography Summary](../../outputs_web/bvt/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-3.55°C` to `-0.55°C` (median `-2.05°C`, mean `-2.09°C`, tertiles `T1 = -2.53°C`, `T2 = -1.64°C`).
- **Annual Precipitation (BIO12):** `1653.2` to `3,757.4 mm/yr` (median `2,794.5 mm/yr`, mean `2,786.4 mm/yr`, tertiles `P1 = 2537.2 mm/yr`, `P2 = 3049.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `739 m` (median `342 m`, mean `349 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `29.20%` (14.5 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 33 (Hot & Wet).
- **Empirical Lapse Rate:** `-3.69°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.977` for BIO1 vs elevation, `r = 0.907` for BIO12 vs elevation).
- **Coastline / DEM Alignment Note:** GADM 4.1 Bouvet Island polygon (77.1 km2) extends ~36% east beyond the island shoreline in Copernicus DEM GLO-90; mapped land mask is clipped to valid DEM land (> 0.5 m, hole-filled), yielding 49.6 km2 (real area ~49 km2).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 2.05 | 4.13% | -1.86 | 2,407.1 | 302.5 |
| 31 | Hot & Dry | `#D95F02` | 14.48 | 29.20% | -1.18 | 2,237.7 | 130.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 2.10 | 4.24% | -2.77 | 2,923.7 | 547.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 12.37 | 24.96% | -2.03 | 2,801.5 | 344.0 |
| 32 | Hot & Moderate | `#994D32` | 2.05 | 4.13% | -1.52 | 2,606.3 | 220.8 |
| 13 | Cool & Wet | `#1C6BA0` | 14.42 | 29.09% | -3.03 | 3,335.3 | 559.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 2.10 | 4.24% | -2.41 | 3,118.1 | 419.0 |
| 33 | Hot & Wet | `#2E1E36` | 0.00 | 0.00% | - | - | - |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | -0.55 | 1,675.7 | 2 | -54.412 | 3.287 |
| Coldest pixel | -3.55 | 3,709.2 | 658 | -54.404 | 3.354 |
| Wettest pixel | -3.55 | 3,757.4 | 701 | -54.413 | 3.354 |
| Driest pixel | -0.60 | 1,653.2 | 0 | -54.407 | 3.285 |
| Highest pixel | -3.30 | 3,580.8 | 739 | -54.407 | 3.351 |
| Lowest pixel | -1.33 | 2,154.2 | 0 | -54.453 | 3.327 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
