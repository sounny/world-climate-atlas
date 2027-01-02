# Montenegro (MNE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Europe  
**Mapped Area:** 13,336 km² (2,210,963 grid pixels; `21,795` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (42.8°N, 19.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Montenegro Thermo-Pluviometric Map](../../outputs_web/mne/map_4x5.jpg)

![Montenegro Climate-Topography Summary](../../outputs_web/mne/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `0.16°C` to `17.05°C` (median `8.49°C`, mean `8.97°C`, tertiles `T1 = 7.05°C`, `T2 = 9.80°C`).
- **Annual Precipitation (BIO12):** `830.6` to `3,826.3 mm/yr` (median `2,140.0 mm/yr`, mean `2,101.5 mm/yr`, tertiles `P1 = 1760.6 mm/yr`, `P2 = 2403.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `2,439 m` (median `1,065 m`, mean `1,025 m`).
- **Dominant Bivariate Class:** **Moderate & Dry (Class 21)** covers `15.18%` (2,023.9 km²).
- **Empirical Lapse Rate:** `-6.56°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.985` for BIO1 vs elevation, `r = 0.164` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 1,275.52 | 9.56% | 5.97 | 1,482.2 | 1,402.4 |
| 21 | Moderate & Dry | `#F2B980` | 2,023.91 | 15.18% | 8.42 | 1,248.1 | 1,007.8 |
| 31 | Hot & Dry | `#D95F02` | 1,145.78 | 8.59% | 14.39 | 1,416.1 | 284.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,656.46 | 12.42% | 4.90 | 2,116.8 | 1,590.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,214.26 | 9.11% | 8.39 | 2,136.6 | 1,092.0 |
| 32 | Hot & Moderate | `#994D32` | 1,574.49 | 11.81% | 13.50 | 2,100.6 | 424.5 |
| 13 | Cool & Wet | `#1C6BA0` | 1,513.24 | 11.35% | 4.92 | 2,859.5 | 1,624.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,207.04 | 9.05% | 8.61 | 2,872.0 | 1,122.8 |
| 33 | Hot & Wet | `#2E1E36` | 1,724.94 | 12.93% | 12.24 | 2,773.3 | 619.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 17.05 | 1,618.4 | 4 | 42.246 | 19.130 |
| Coldest pixel | 0.16 | 2,443.6 | 2,410 | 43.113 | 19.062 |
| Wettest pixel | 9.04 | 3,826.3 | 1,189 | 42.404 | 18.854 |
| Driest pixel | 9.75 | 830.6 | 776 | 43.345 | 19.362 |
| Highest pixel | 0.98 | 2,386.2 | 2,440 | 43.128 | 19.035 |
| Lowest pixel | 16.65 | 1,387.5 | -1 | 41.935 | 19.310 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Podgorica | 42.466 | 19.266 | 36 | 15.81 | 2,224.0 | 32 (Hot & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
