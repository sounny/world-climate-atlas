# Timor-Leste (TLS) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 14,915 km² (682,940 grid pixels; `18,325` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.8°S, 125.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Timor-Leste Thermo-Pluviometric Map](../../outputs_web/tls/map_4x5.jpg)

![Timor-Leste Climate-Topography Summary](../../outputs_web/tls/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `10.31°C` to `27.25°C` (median `24.59°C`, mean `23.95°C`, tertiles `T1 = 23.64°C`, `T2 = 25.33°C`).
- **Annual Precipitation (BIO12):** `798.2` to `2,087.3 mm/yr` (median `1,354.6 mm/yr`, mean `1,365.5 mm/yr`, tertiles `P1 = 1240.6 mm/yr`, `P2 = 1475.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `2,925 m` (median `357 m`, mean `468 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `23.27%` (3,470.2 km²).
- **Empirical Lapse Rate:** `-5.84°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.990` for BIO1 vs elevation, `r = 0.549` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 381.33 | 2.56% | 22.73 | 1,176.0 | 714.7 |
| 21 | Moderate & Dry | `#F2B980` | 1,120.27 | 7.51% | 24.66 | 1,146.1 | 360.0 |
| 31 | Hot & Dry | `#D95F02` | 3,470.24 | 23.27% | 26.12 | 1,097.8 | 92.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 1,680.01 | 11.26% | 21.66 | 1,378.8 | 867.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 2,139.08 | 14.34% | 24.59 | 1,350.9 | 346.3 |
| 32 | Hot & Moderate | `#994D32` | 1,152.72 | 7.73% | 25.86 | 1,331.0 | 130.3 |
| 13 | Cool & Wet | `#1C6BA0` | 2,910.50 | 19.51% | 20.81 | 1,635.5 | 1,007.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 1,712.46 | 11.48% | 24.45 | 1,624.0 | 380.9 |
| 33 | Hot & Wet | `#2E1E36` | 348.87 | 2.34% | 25.73 | 1,558.9 | 150.1 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.25 | 938.0 | 0 | -8.537 | 125.534 |
| Coldest pixel | 10.31 | 1,696.2 | 2,684 | -8.913 | 125.488 |
| Wettest pixel | 17.57 | 2,087.3 | 1,599 | -8.805 | 125.395 |
| Driest pixel | 26.83 | 798.2 | 0 | -8.266 | 125.501 |
| Highest pixel | 10.70 | 1,684.1 | 2,925 | -8.906 | 125.493 |
| Lowest pixel | 26.85 | 830.1 | 0 | -8.160 | 125.596 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Dili | -8.559 | 125.579 | 7 | 27.25 | 983.5 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
