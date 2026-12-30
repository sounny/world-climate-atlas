# Iran (IRN) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 1,621,956 km² (3,091,477 grid pixels; `2,253,373` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (32.6°N, 54.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Iran Thermo-Pluviometric Map](../../outputs_web/irn/map_4x5.jpg)

![Iran Climate-Topography Summary](../../outputs_web/irn/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-9.45°C` to `28.85°C` (median `17.98°C`, mean `17.72°C`, tertiles `T1 = 14.95°C`, `T2 = 20.64°C`).
- **Annual Precipitation (BIO12):** `28.4` to `2,242.6 mm/yr` (median `221.2 mm/yr`, mean `310.7 mm/yr`, tertiles `P1 = 164.7 mm/yr`, `P2 = 316.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-28 m` to `5,345 m` (median `1,227 m`, mean `1,250 m`).
- **Dominant Bivariate Class:** **Cool & Wet (Class 13)** covers `23.29%` (377,781.4 km²).
- **Empirical Lapse Rate:** `-6.76°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.824` for BIO1 vs elevation, `r = 0.375` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 5,685.15 | 0.35% | 13.99 | 148.6 | 1,738.2 |
| 21 | Moderate & Dry | `#F2B980` | 239,189.82 | 14.75% | 18.72 | 127.5 | 1,271.0 |
| 31 | Hot & Dry | `#D95F02` | 295,777.45 | 18.24% | 23.98 | 101.8 | 662.4 |
| 12 | Cool & Moderate | `#8AB8D8` | 157,034.23 | 9.68% | 12.97 | 259.6 | 1,748.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 203,676.51 | 12.56% | 17.29 | 211.7 | 1,335.2 |
| 32 | Hot & Moderate | `#994D32` | 179,941.16 | 11.09% | 24.88 | 220.4 | 599.9 |
| 13 | Cool & Wet | `#1C6BA0` | 377,781.41 | 23.29% | 10.12 | 596.6 | 1,923.4 |
| 23 | Moderate & Wet | `#2E4A6E` | 97,936.66 | 6.04% | 17.38 | 635.1 | 1,052.2 |
| 33 | Hot & Wet | `#2E1E36` | 64,933.82 | 4.00% | 23.47 | 482.9 | 519.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.85 | 167.7 | 226 | 27.312 | 55.090 |
| Coldest pixel | -9.45 | 862.4 | 4,619 | 38.266 | 47.836 |
| Wettest pixel | 3.06 | 2,242.6 | 3,601 | 32.438 | 50.038 |
| Driest pixel | 26.33 | 28.4 | 256 | 30.695 | 58.127 |
| Highest pixel | -9.07 | 1,387.1 | 5,345 | 35.958 | 52.108 |
| Lowest pixel | 17.75 | 526.9 | -28 | 36.818 | 53.618 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Tehran | 35.674 | 51.422 | 1,141 | 16.32 | 389.1 | 23 (Moderate & Wet) |
| Mashhad | 36.272 | 59.568 | 1,035 | 14.29 | 278.0 | 12 (Cool & Moderate) |
| Isfahan | 32.702 | 51.698 | 1,568 | 16.45 | 141.5 | 21 (Moderate & Dry) |
| Karaj | 35.802 | 50.968 | 1,300 | 14.75 | 439.6 | 13 (Cool & Wet) |
| Tabriz | 38.088 | 46.299 | 1,423 | 11.36 | 239.5 | 12 (Cool & Moderate) |
| Shiraz | 29.632 | 52.568 | 1,552 | 17.16 | 455.0 | 23 (Moderate & Wet) |
| Ahvaz | 31.282 | 48.718 | 13 | 26.25 | 229.8 | 32 (Hot & Moderate) |
| Qom | 34.652 | 50.948 | 906 | 19.47 | 156.1 | 21 (Moderate & Dry) |
| Kermanshah | 34.382 | 47.058 | 1,303 | 15.55 | 509.5 | 23 (Moderate & Wet) |
| Zahedan | 29.500 | 60.830 | 1,418 | 19.42 | 84.3 | 21 (Moderate & Dry) |
| Rasht | 37.300 | 49.630 | -9 | 15.94 | 1,375.2 | 23 (Moderate & Wet) |
| Kerman | 30.300 | 57.080 | 1,760 | 17.05 | 151.1 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
