# New York (US-NY) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** US Regions & States  
**Mapped Area:** 126,337 km² (1,749,187 grid pixels; `203,558` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (43.0°N, 75.6°W)  
**Boundaries:** GADM 4.1 ADM1 (US State)

---

## Visual Plates

![New York Thermo-Pluviometric Map](../../outputs_web/us-ny/map_4x5.jpg)

![New York Climate-Topography Summary](../../outputs_web/us-ny/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `0.62°C` to `12.63°C` (median `7.95°C`, mean `7.95°C`, tertiles `T1 = 7.40°C`, `T2 = 8.59°C`).
- **Annual Precipitation (BIO12):** `804.1` to `2,056.1 mm/yr` (median `1,216.6 mm/yr`, mean `1,224.5 mm/yr`, tertiles `P1 = 1151.3 mm/yr`, `P2 = 1285.2 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-53 m` to `1,555 m` (median `350 m`, mean `345 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `19.34%` (24,432.4 km²).
- **Empirical Lapse Rate:** `-6.51°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.745` for BIO1 vs elevation, `r = 0.493` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 6,223.86 | 4.93% | 6.65 | 1,067.5 | 345.2 |
| 21 | Moderate & Dry | `#F2B980` | 15,821.75 | 12.52% | 7.96 | 1,045.5 | 308.4 |
| 31 | Hot & Dry | `#D95F02` | 20,066.62 | 15.88% | 9.14 | 1,022.6 | 186.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 11,455.98 | 9.07% | 6.38 | 1,222.6 | 462.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 14,196.45 | 11.24% | 8.01 | 1,219.0 | 375.4 |
| 32 | Hot & Moderate | `#994D32` | 16,459.80 | 13.03% | 10.07 | 1,212.9 | 140.7 |
| 13 | Cool & Wet | `#1C6BA0` | 24,432.39 | 19.34% | 6.14 | 1,455.3 | 558.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 12,094.03 | 9.57% | 7.88 | 1,372.3 | 408.5 |
| 33 | Hot & Wet | `#2E1E36` | 5,585.89 | 4.42% | 9.98 | 1,354.2 | 218.5 |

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
| Buffalo | 42.882 | -78.882 | 180 | 9.35 | 1,143.8 | 31 (Hot & Dry) |
| Albany | 42.654 | -73.758 | 50 | 9.91 | 1,078.0 | 31 (Hot & Dry) |
| Rochester | 43.172 | -77.622 | 147 | 9.15 | 976.5 | 31 (Hot & Dry) |
| Syracuse | 43.050 | -76.150 | 124 | 9.30 | 1,111.9 | 31 (Hot & Dry) |
| Poughkeepsie | 41.700 | -73.921 | 62 | 10.77 | 1,235.6 | 32 (Hot & Moderate) |
| Niagara Falls | 43.095 | -79.037 | 178 | 9.15 | 1,033.8 | 31 (Hot & Dry) |
| Schenectady | 42.815 | -73.940 | 79 | 9.45 | 1,094.6 | 31 (Hot & Dry) |
| Binghamton | 42.099 | -75.918 | 259 | 9.25 | 998.2 | 31 (Hot & Dry) |
| Utica | 43.101 | -75.233 | 143 | 8.62 | 1,187.0 | 32 (Hot & Moderate) |
| Elmira | 42.090 | -76.808 | 266 | 9.35 | 850.7 | 31 (Hot & Dry) |
| Ithaca | 42.441 | -76.497 | 132 | 9.66 | 919.1 | 31 (Hot & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
