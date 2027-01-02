# British Virgin Islands (VGB) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** North America  
**Mapped Area:** 168 km² (270,545 grid pixels; `433` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (18.5°N, 64.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![British Virgin Islands Thermo-Pluviometric Map](../../outputs_web/vgb/map_4x5.jpg)

![British Virgin Islands Climate-Topography Summary](../../outputs_web/vgb/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `23.95°C` to `26.10°C` (median `26.04°C`, mean `25.84°C`, tertiles `T1 = 25.96°C`, `T2 = 26.05°C`).
- **Annual Precipitation (BIO12):** `1176.4` to `1,423.5 mm/yr` (median `1,241.0 mm/yr`, mean `1,261.9 mm/yr`, tertiles `P1 = 1213.5 mm/yr`, `P2 = 1271.3 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-3 m` to `521 m` (median `28 m`, mean `74 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `24.94%` (42.0 km²).
- **Empirical Lapse Rate:** `-3.21°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.850` for BIO1 vs elevation, `r = 0.441` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.71 | 0.42% | 25.96 | 1,188.5 | 13.8 |
| 21 | Moderate & Dry | `#F2B980` | 13.42 | 7.97% | 26.02 | 1,190.8 | 22.0 |
| 31 | Hot & Dry | `#D95F02` | 42.00 | 24.94% | 26.05 | 1,189.6 | 7.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 17.96 | 10.67% | 25.50 | 1,242.6 | 164.8 |
| 22 | Moderate & Moderate | `#9E93A6` | 11.41 | 6.77% | 26.01 | 1,241.5 | 49.9 |
| 32 | Hot & Moderate | `#994D32` | 26.76 | 15.89% | 26.05 | 1,237.9 | 49.6 |
| 13 | Cool & Wet | `#1C6BA0` | 37.46 | 22.24% | 25.40 | 1,367.3 | 166.2 |
| 23 | Moderate & Wet | `#2E4A6E` | 8.85 | 5.25% | 26.01 | 1,334.0 | 53.8 |
| 33 | Hot & Wet | `#2E1E36` | 9.83 | 5.84% | 26.05 | 1,331.5 | 32.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.10 | 1,211.1 | 0 | 18.306 | -64.620 |
| Coldest pixel | 23.95 | 1,304.2 | 428 | 18.413 | -64.654 |
| Wettest pixel | 26.03 | 1,423.5 | 4 | 18.429 | -64.612 |
| Driest pixel | 26.05 | 1,176.4 | 0 | 18.690 | -64.272 |
| Highest pixel | 24.10 | 1,293.1 | 521 | 18.410 | -64.656 |
| Lowest pixel | 26.05 | 1,234.3 | -3 | 18.505 | -64.362 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
