# French Southern Territories (ATF) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Antarctica  
**Mapped Area:** 7,878 km² (3,105 grid pixels; `16,396` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (49.0°S, 68.6°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![French Southern Territories Thermo-Pluviometric Map](../../outputs_web/atf/map_4x5.jpg)

![French Southern Territories Climate-Topography Summary](../../outputs_web/atf/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-1.56°C` to `26.03°C` (median `2.77°C`, mean `2.80°C`, tertiles `T1 = 2.28°C`, `T2 = 3.25°C`).
- **Annual Precipitation (BIO12):** `466.1` to `4,875.6 mm/yr` (median `2,051.5 mm/yr`, mean `2,088.4 mm/yr`, tertiles `P1 = 1453.3 mm/yr`, `P2 = 2510.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,159 m` (median `189 m`, mean `244 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `25.12%` (1,978.9 km²).
- **Empirical Lapse Rate:** `-5.39°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.508` for BIO1 vs elevation, `r = 0.636` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 15.22 | 0.19% | 2.16 | 1,408.9 | 439.4 |
| 21 | Moderate & Dry | `#F2B980` | 631.72 | 8.02% | 2.92 | 1,275.2 | 234.3 |
| 31 | Hot & Dry | `#D95F02` | 1,978.90 | 25.12% | 4.50 | 955.6 | 67.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 842.30 | 10.69% | 1.75 | 2,111.9 | 392.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 1,466.41 | 18.62% | 2.77 | 1,976.8 | 169.4 |
| 32 | Hot & Moderate | `#994D32` | 317.13 | 4.03% | 3.74 | 1,970.2 | 66.8 |
| 13 | Cool & Wet | `#1C6BA0` | 1,768.32 | 22.45% | 0.97 | 3,321.1 | 479.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 527.71 | 6.70% | 2.61 | 2,924.3 | 168.4 |
| 33 | Hot & Wet | `#2E1E36` | 329.82 | 4.19% | 4.37 | 3,077.0 | 304.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.03 | 960.8 | 4 | -11.582 | 47.296 |
| Coldest pixel | -1.56 | 4,145.4 | 1,010 | -49.318 | 69.101 |
| Wettest pixel | 0.29 | 4,875.6 | 604 | -49.218 | 68.837 |
| Driest pixel | 24.75 | 466.1 | 2 | -22.395 | 40.372 |
| Highest pixel | -1.16 | 2,650.6 | 1,159 | -49.573 | 69.477 |
| Lowest pixel | 4.15 | 667.3 | 0 | -49.146 | 70.475 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
