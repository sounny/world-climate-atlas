# Namibia (NAM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 824,084 km² (2,407,028 grid pixels; `1,044,305` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (22.1°S, 17.2°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Namibia Thermo-Pluviometric Map](../../outputs_web/nam/map_4x5.jpg)

![Namibia Climate-Topography Summary](../../outputs_web/nam/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `14.56°C` to `27.40°C` (median `21.55°C`, mean `21.24°C`, tertiles `T1 = 20.89°C`, `T2 = 21.95°C`).
- **Annual Precipitation (BIO12):** `14.5` to `722.9 mm/yr` (median `269.9 mm/yr`, mean `278.9 mm/yr`, tertiles `P1 = 176.6 mm/yr`, `P2 = 375.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-7 m` to `2,425 m` (median `1,143 m`, mean `1,090 m`).
- **Dominant Bivariate Class:** **Hot & Wet (Class 33)** covers `19.44%` (160,228.5 km²).
- **Empirical Lapse Rate:** `-0.56°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = 0.087` for BIO1 vs elevation, `r = 0.565` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 160,109.02 | 19.43% | 19.24 | 82.2 | 738.4 |
| 21 | Moderate & Dry | `#F2B980` | 75,565.92 | 9.17% | 21.37 | 111.8 | 838.3 |
| 31 | Hot & Dry | `#D95F02` | 39,019.76 | 4.73% | 22.55 | 127.2 | 807.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 64,328.46 | 7.81% | 19.79 | 285.5 | 1,508.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 123,406.05 | 14.97% | 21.51 | 259.2 | 1,238.8 |
| 32 | Hot & Moderate | `#994D32` | 86,959.85 | 10.55% | 22.80 | 280.0 | 1,091.2 |
| 13 | Cool & Wet | `#1C6BA0` | 50,257.23 | 6.10% | 19.99 | 423.0 | 1,540.8 |
| 23 | Moderate & Wet | `#2E4A6E` | 64,208.97 | 7.79% | 21.51 | 426.1 | 1,293.4 |
| 33 | Hot & Wet | `#2E1E36` | 160,228.50 | 19.44% | 22.67 | 498.9 | 1,124.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.40 | 295.3 | 389 | -17.087 | 12.838 |
| Coldest pixel | 14.56 | 186.7 | 2,057 | -27.178 | 18.727 |
| Wettest pixel | 18.08 | 722.9 | 1,847 | -19.598 | 17.725 |
| Driest pixel | 16.41 | 14.5 | 3 | -23.242 | 14.484 |
| Highest pixel | 15.50 | 134.7 | 2,425 | -21.147 | 14.575 |
| Lowest pixel | 15.25 | 53.5 | -7 | -28.526 | 16.310 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Windhoek | -22.570 | 17.084 | 1,667 | 19.11 | 309.9 | 12 (Cool & Moderate) |
| Rundu | -17.920 | 19.750 | 1,107 | 22.67 | 538.0 | 33 (Hot & Wet) |
| Walvis Bay | -22.957 | 14.505 | 3 | 16.83 | 17.2 | 11 (Cool & Dry) |
| Swakopmund | -22.669 | 14.535 | 15 | 18.05 | 20.0 | 11 (Cool & Dry) |
| Rehoboth | -23.320 | 17.080 | 1,393 | 21.25 | 232.8 | 22 (Moderate & Moderate) |
| Ongwediva | -17.780 | 15.770 | 1,097 | 23.15 | 467.2 | 33 (Hot & Wet) |
| Katima Mulilo | -17.500 | 24.260 | 946 | 23.25 | 602.4 | 33 (Hot & Wet) |
| Otjiwarongo | -20.459 | 16.640 | 1,460 | 20.95 | 398.7 | 23 (Moderate & Wet) |
| Grootfontein | -19.567 | 18.117 | 1,441 | 20.86 | 544.2 | 13 (Cool & Wet) |
| Okahandja | -21.980 | 16.910 | 1,341 | 21.75 | 305.8 | 22 (Moderate & Moderate) |
| Keetmanshoop | -26.574 | 18.130 | 991 | 21.37 | 144.4 | 21 (Moderate & Dry) |
| Gobabis | -22.455 | 18.963 | 1,430 | 20.85 | 334.7 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
