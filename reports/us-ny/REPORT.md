# New York (US-NY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 135,201 km² (1,871,920 grid pixels; `217,527` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (43.0°N, 75.6°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![New York Thermo-Pluviometric Map](../../outputs_web/us-ny/map_4x5.jpg)

![New York Climate-Topography Summary](../../outputs_web/us-ny/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `0.62°C` to `12.63°C` (median `8.06°C`, mean `7.99°C`, tertiles `T1 = 7.45°C`, `T2 = 8.65°C`).
- **Annual Precipitation (BIO12):** `804.1` to `2,056.1 mm/yr` (median `1,205.5 mm/yr`, mean `1,211.8 mm/yr`, tertiles `P1 = 1134.7 mm/yr`, `P2 = 1275.1 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-53 m` to `1,555 m` (median `321 m`, mean `327 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.49%` (26,349.8 km²).
- **Empirical Lapse Rate:** `-6.47°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.735` for BIO1 vs elevation, `r = 0.532` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 6,547.94 | 4.84% | 6.81 | 1,055.6 | 304.0 |
| 21 | Moderate & Dry | `#F2B980` | 16,971.16 | 12.55% | 8.11 | 1,027.2 | 270.1 |
| 31 | Hot & Dry | `#D95F02` | 21,547.97 | 15.94% | 9.09 | 1,004.6 | 165.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 12,169.36 | 9.00% | 6.47 | 1,210.5 | 450.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 15,605.44 | 11.54% | 8.10 | 1,205.1 | 341.4 |
| 32 | Hot & Moderate | `#994D32` | 17,292.20 | 12.79% | 10.00 | 1,202.9 | 135.4 |
| 13 | Cool & Wet | `#1C6BA0` | 26,349.78 | 19.49% | 6.19 | 1,446.6 | 553.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 12,490.47 | 9.24% | 7.94 | 1,361.8 | 399.5 |
| 33 | Hot & Wet | `#2E1E36` | 6,226.96 | 4.61% | 10.03 | 1,344.6 | 210.4 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 12.63 | 1,191.0 | 0 | 40.497 | -74.246 |
| Coldest pixel | 0.62 | 1,626.9 | 1,539 | 44.112 | -73.921 |
| Wettest pixel | 4.54 | 2,056.1 | 1,214 | 41.997 | -74.388 |
| Driest pixel | 9.21 | 804.1 | 186 | 42.597 | -77.720 |
| Highest pixel | 0.68 | 1,622.2 | 1,555 | 44.112 | -73.925 |
| Lowest pixel | 11.42 | 1,292.6 | -53 | 41.249 | -73.983 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| New York | 40.722 | -73.996 | 22 | 12.25 | 1,199.7 | 32 (Hot & Moderate) |
| Buffalo | 42.882 | -78.882 | 180 | 9.35 | 1,143.8 | 32 (Hot & Moderate) |
| Albany | 42.654 | -73.758 | 50 | 9.91 | 1,078.0 | 31 (Hot & Dry) |
| Rochester | 43.172 | -77.622 | 147 | 9.15 | 976.5 | 31 (Hot & Dry) |
| Syracuse | 43.050 | -76.150 | 124 | 9.30 | 1,111.9 | 31 (Hot & Dry) |
| Poughkeepsie | 41.700 | -73.921 | 62 | 10.77 | 1,235.6 | 32 (Hot & Moderate) |
| Niagara Falls | 43.095 | -79.037 | 178 | 9.15 | 1,033.8 | 31 (Hot & Dry) |
| Schenectady | 42.815 | -73.940 | 79 | 9.45 | 1,094.6 | 31 (Hot & Dry) |
| Binghamton | 42.099 | -75.918 | 259 | 9.25 | 998.2 | 31 (Hot & Dry) |
| Utica | 43.101 | -75.233 | 143 | 8.62 | 1,187.0 | 22 (Moderate & Moderate) |
| Elmira | 42.090 | -76.808 | 266 | 9.35 | 850.7 | 31 (Hot & Dry) |
| Ithaca | 42.441 | -76.497 | 132 | 9.66 | 919.1 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
