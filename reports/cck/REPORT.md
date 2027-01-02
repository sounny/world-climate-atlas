# Cocos Islands (CCK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 14 km² (43,023 grid pixels; `78` overlapping CHELSA ~1 km source cells, tier: `small`)  
**Projection:** Lambert Azimuthal Equal-Area (12.1°S, 96.9°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Cocos Islands Thermo-Pluviometric Map](../../outputs_web/cck/map_4x5.jpg)

![Cocos Islands Climate-Topography Summary](../../outputs_web/cck/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `26.05°C` to `26.15°C` (median `26.05°C`, mean `26.05°C`, tertiles `T1 = 26.05°C`, `T2 = 26.05°C`).
- **Annual Precipitation (BIO12):** `1924.8` to `2,074.3 mm/yr` (median `1,942.3 mm/yr`, mean `1,952.3 mm/yr`, tertiles `P1 = 1934.5 mm/yr`, `P2 = 1950.8 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-1 m` to `17 m` (median `4 m`, mean `4 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `33.33%` (4.5 km²).
- **Empty Matrix Cells (`0.00%`):** 11 (Cool & Dry), 21 (Moderate & Dry), 12 (Cool & Moderate), 22 (Moderate & Moderate), 13 (Cool & Wet), 23 (Moderate & Wet).
- **Scale Note:** This unit overlaps fewer than 100 native ~1 km CHELSA cells (`tier = small`), so within-country gradients reflect a coarse climatological sample.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.00 | 0.00% | - | - | - |
| 21 | Moderate & Dry | `#F2B980` | 0.00 | 0.00% | - | - | - |
| 31 | Hot & Dry | `#D95F02` | 4.51 | 33.33% | 26.05 | 1,929.2 | 5.2 |
| 12 | Cool & Moderate | `#8AB8D8` | 0.00 | 0.00% | - | - | - |
| 22 | Moderate & Moderate | `#9E93A6` | 0.00 | 0.00% | - | - | - |
| 32 | Hot & Moderate | `#994D32` | 4.51 | 33.33% | 26.05 | 1,943.0 | 3.7 |
| 13 | Cool & Wet | `#1C6BA0` | 0.00 | 0.00% | - | - | - |
| 23 | Moderate & Wet | `#2E4A6E` | 0.00 | 0.00% | - | - | - |
| 33 | Hot & Wet | `#2E1E36` | 4.51 | 33.33% | 26.06 | 1,984.8 | 4.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.15 | 2,074.3 | 0 | -11.815 | 96.825 |
| Coldest pixel | 26.05 | 1,972.0 | 0 | -12.073 | 96.840 |
| Wettest pixel | 26.15 | 2,074.3 | 0 | -11.815 | 96.825 |
| Driest pixel | 26.05 | 1,924.8 | 1 | -12.207 | 96.902 |
| Highest pixel | 26.05 | 1,952.8 | 16 | -12.150 | 96.823 |
| Lowest pixel | 26.05 | 1,970.2 | -1 | -12.077 | 96.843 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
