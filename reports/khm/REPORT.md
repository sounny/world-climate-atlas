# Cambodia (KHM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 181,699 km² (3,327,472 grid pixels; `220,027` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (12.7°N, 104.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cambodia Thermo-Pluviometric Map](../../outputs_web/khm/map_4x5.jpg)

![Cambodia Climate-Topography Summary](../../outputs_web/khm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `16.89°C` to `28.65°C` (median `27.47°C`, mean `27.14°C`, tertiles `T1 = 27.21°C`, `T2 = 27.81°C`).
- **Annual Precipitation (BIO12):** `1166.0` to `6,488.5 mm/yr` (median `1,762.5 mm/yr`, mean `1,960.5 mm/yr`, tertiles `P1 = 1591.0 mm/yr`, `P2 = 1984.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-8 m` to `1,782 m` (median `68 m`, mean `123 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `22.52%` (40,913.0 km²).
- **Empirical Lapse Rate:** `-6.11°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.955` for BIO1 vs elevation, `r = 0.580` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 4,568.85 | 2.51% | 26.88 | 1,516.2 | 118.9 |
| 21 | Moderate & Dry | `#F2B980` | 15,084.30 | 8.30% | 27.53 | 1,440.4 | 51.9 |
| 31 | Hot & Dry | `#D95F02` | 40,913.02 | 22.52% | 28.13 | 1,432.4 | 17.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 15,531.58 | 8.55% | 26.71 | 1,786.4 | 149.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 25,447.35 | 14.01% | 27.51 | 1,792.5 | 64.9 |
| 32 | Hot & Moderate | `#994D32` | 19,587.24 | 10.78% | 28.06 | 1,715.1 | 26.4 |
| 13 | Cool & Wet | `#1C6BA0` | 40,465.74 | 22.27% | 25.38 | 2,894.1 | 337.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 20,034.41 | 11.03% | 27.45 | 2,234.6 | 107.3 |
| 33 | Hot & Wet | `#2E1E36` | 66.07 | 0.04% | 27.84 | 2,007.1 | 86.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.65 | 1,620.0 | 6 | 12.755 | 104.455 |
| Coldest pixel | 16.89 | 2,507.7 | 1,706 | 12.038 | 104.171 |
| Wettest pixel | 22.52 | 6,488.5 | 822 | 12.054 | 102.829 |
| Driest pixel | 27.55 | 1,166.0 | 36 | 11.122 | 104.480 |
| Highest pixel | 16.98 | 2,505.0 | 1,782 | 12.034 | 104.171 |
| Lowest pixel | 28.25 | 1,390.3 | -8 | 11.652 | 104.843 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Phnom Penh | 11.552 | 104.915 | 14 | 28.15 | 1,399.7 | 31 (Hot & Dry) |
| Battambang | 13.100 | 103.200 | 14 | 28.15 | 1,359.0 | 31 (Hot & Dry) |
| Siem Reap | 13.367 | 103.850 | 20 | 28.05 | 1,437.7 | 31 (Hot & Dry) |
| Kampong Cham | 12.000 | 105.450 | 22 | 28.15 | 1,594.5 | 32 (Hot & Moderate) |
| Kompong Chhnang | 12.251 | 104.667 | 18 | 28.35 | 1,593.9 | 32 (Hot & Moderate) |
| Prey Veng | 11.484 | 105.324 | 12 | 28.15 | 1,495.9 | 31 (Hot & Dry) |
| Pursat | 12.534 | 103.917 | 19 | 28.03 | 1,484.5 | 31 (Hot & Dry) |
| Sisophon | 13.584 | 102.983 | 14 | 28.15 | 1,425.5 | 31 (Hot & Dry) |
| Kampot | 10.617 | 104.183 | 4 | 27.15 | 1,874.5 | 12 (Cool & Moderate) |
| Kampong Spoe | 11.452 | 104.519 | 33 | 27.90 | 1,245.9 | 31 (Hot & Dry) |
| Krong Koh Kong | 11.617 | 102.985 | 5 | 26.75 | 4,299.5 | 13 (Cool & Wet) |
| Stoeng Treng | 13.523 | 105.974 | 58 | 27.75 | 1,927.7 | 22 (Moderate & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
