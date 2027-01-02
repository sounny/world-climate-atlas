# Madagascar (MDG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 591,798 km² (1,562,244 grid pixels; `738,746` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (19.4°S, 46.7°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Madagascar Thermo-Pluviometric Map](../../outputs_web/mdg/map_4x5.jpg)

![Madagascar Climate-Topography Summary](../../outputs_web/mdg/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.78°C` to `27.45°C` (median `22.86°C`, mean `22.39°C`, tertiles `T1 = 21.20°C`, `T2 = 24.14°C`).
- **Annual Precipitation (BIO12):** `351.6` to `5,199.8 mm/yr` (median `1,535.9 mm/yr`, mean `1,635.6 mm/yr`, tertiles `P1 = 1281.5 mm/yr`, `P2 = 1788.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `2,776 m` (median `423 m`, mean `539 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `17.91%` (105,963.4 km²).
- **Empirical Lapse Rate:** `-6.16°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.920` for BIO1 vs elevation, `r = 0.145` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 31,346.74 | 5.30% | 19.65 | 1,084.1 | 994.6 |
| 21 | Moderate & Dry | `#F2B980` | 83,661.90 | 14.14% | 22.95 | 841.3 | 442.8 |
| 31 | Hot & Dry | `#D95F02` | 82,257.26 | 13.90% | 25.26 | 847.3 | 161.0 |
| 12 | Cool & Moderate | `#8AB8D8` | 59,955.80 | 10.13% | 18.73 | 1,566.4 | 1,144.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 43,535.79 | 7.36% | 22.59 | 1,547.2 | 622.5 |
| 32 | Hot & Moderate | `#994D32` | 93,774.30 | 15.85% | 25.88 | 1,516.7 | 141.2 |
| 13 | Cool & Wet | `#1C6BA0` | 105,963.35 | 17.91% | 18.65 | 2,419.8 | 1,010.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 70,068.21 | 11.84% | 22.70 | 2,682.0 | 258.5 |
| 33 | Hot & Wet | `#2E1E36` | 21,234.34 | 3.59% | 25.20 | 2,167.2 | 168.0 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.45 | 1,608.8 | 26 | -16.426 | 47.006 |
| Coldest pixel | 8.78 | 2,071.6 | 2,543 | -22.220 | 46.904 |
| Wettest pixel | 20.57 | 5,199.8 | 620 | -15.589 | 50.068 |
| Driest pixel | 24.61 | 351.6 | 6 | -24.364 | 43.683 |
| Highest pixel | 9.14 | 2,641.9 | 2,776 | -14.024 | 48.972 |
| Lowest pixel | 25.85 | 1,620.5 | 0 | -13.027 | 48.536 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Antananarivo | -18.915 | 47.515 | 1,252 | 18.55 | 1,393.3 | 12 (Cool & Moderate) |
| Antsirabe | -19.850 | 47.033 | 1,519 | 17.23 | 1,293.3 | 12 (Cool & Moderate) |
| Fianarantsoa | -21.433 | 47.083 | 1,184 | 17.65 | 1,298.6 | 12 (Cool & Moderate) |
| Mahajanga | -15.670 | 46.345 | 17 | 26.75 | 1,508.9 | 32 (Hot & Moderate) |
| Toliara | -23.357 | 43.690 | 8 | 25.20 | 435.2 | 31 (Hot & Dry) |
| Sambava | -14.266 | 50.167 | 6 | 24.53 | 2,200.8 | 33 (Hot & Wet) |
| Ambatondrazaka | -17.833 | 48.417 | 787 | 20.83 | 1,230.3 | 11 (Cool & Dry) |
| Maroantsetra | -15.433 | 49.733 | 5 | 23.65 | 3,386.0 | 23 (Moderate & Wet) |
| Morondava | -20.283 | 44.283 | 3 | 25.85 | 773.3 | 31 (Hot & Dry) |
| Marovoay | -16.099 | 46.633 | 3 | 27.25 | 1,478.5 | 32 (Hot & Moderate) |
| Ambanja | -13.683 | 48.450 | 14 | 25.35 | 2,400.5 | 33 (Hot & Wet) |
| Mananjary | -21.217 | 48.333 | 9 | 23.86 | 2,427.0 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
