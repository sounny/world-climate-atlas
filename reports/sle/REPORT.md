# Sierra Leone (SLE) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 72,606 km² (3,757,533 grid pixels; `87,182` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (8.6°N, 11.8°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Sierra Leone Thermo-Pluviometric Map](../../outputs_web/sle/map_4x5.jpg)

![Sierra Leone Climate-Topography Summary](../../outputs_web/sle/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.12°C` to `27.50°C` (median `25.60°C`, mean `25.62°C`, tertiles `T1 = 25.37°C`, `T2 = 25.89°C`).
- **Annual Precipitation (BIO12):** `1563.3` to `4,152.7 mm/yr` (median `2,622.1 mm/yr`, mean `2,634.8 mm/yr`, tertiles `P1 = 2459.9 mm/yr`, `P2 = 2834.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `0 m` to `1,915 m` (median `112 m`, mean `197 m`).
- **Dominant Bivariate Class:** **Cool & Moderate (Class 12)** covers `15.48%` (11,240.5 km²).
- **Empirical Lapse Rate:** `-4.47°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.694` for BIO1 vs elevation, `r = -0.425` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 6,939.94 | 9.56% | 25.09 | 2,298.3 | 398.3 |
| 21 | Moderate & Dry | `#F2B980` | 9,056.19 | 12.47% | 25.61 | 2,090.8 | 329.4 |
| 31 | Hot & Dry | `#D95F02` | 8,205.89 | 11.30% | 26.72 | 2,025.9 | 136.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 11,240.46 | 15.48% | 24.82 | 2,638.5 | 365.9 |
| 22 | Moderate & Moderate | `#9E93A6` | 4,753.89 | 6.55% | 25.60 | 2,645.1 | 104.3 |
| 32 | Hot & Moderate | `#994D32` | 8,207.67 | 11.30% | 26.30 | 2,618.4 | 74.2 |
| 13 | Cool & Wet | `#1C6BA0` | 6,021.62 | 8.29% | 24.72 | 3,063.4 | 278.1 |
| 23 | Moderate & Wet | `#2E4A6E` | 10,391.94 | 14.31% | 25.63 | 3,194.4 | 39.4 |
| 33 | Hot & Wet | `#2E1E36` | 7,788.46 | 10.73% | 26.12 | 3,136.9 | 16.8 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.50 | 1,583.2 | 57 | 9.797 | -12.501 |
| Coldest pixel | 18.12 | 2,920.2 | 1,646 | 9.221 | -11.113 |
| Wettest pixel | 24.20 | 4,152.7 | 456 | 8.396 | -13.188 |
| Driest pixel | 27.45 | 1,563.3 | 61 | 9.838 | -12.463 |
| Highest pixel | 19.48 | 2,900.6 | 1,915 | 9.227 | -11.116 |
| Lowest pixel | 26.45 | 3,025.4 | 0 | 9.025 | -13.218 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Freetown | 8.472 | -13.236 | 63 | 25.90 | 3,554.5 | 33 (Hot & Wet) |
| Bo | 7.970 | -11.740 | 106 | 25.55 | 2,607.1 | 22 (Moderate & Moderate) |
| Kenema | 7.880 | -11.190 | 181 | 25.25 | 2,600.3 | 12 (Cool & Moderate) |
| Makeni | 8.880 | -12.050 | 94 | 26.45 | 2,654.5 | 32 (Hot & Moderate) |
| Koidu | 8.441 | -10.850 | 262 | 25.64 | 2,202.3 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
