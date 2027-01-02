# Mali (MLI) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 1,251,186 km² (2,421,119 grid pixels; `1,539,476` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (17.4°N, 3.5°W)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mali Thermo-Pluviometric Map](../../outputs_web/mli/map_4x5.jpg)

![Mali Climate-Topography Summary](../../outputs_web/mli/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `24.26°C` to `30.85°C` (median `28.45°C`, mean `28.44°C`, tertiles `T1 = 27.85°C`, `T2 = 29.03°C`).
- **Annual Precipitation (BIO12):** `16.7` to `1,680.9 mm/yr` (median `125.0 mm/yr`, mean `304.8 mm/yr`, tertiles `P1 = 62.3 mm/yr`, `P2 = 329.7 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `21 m` to `1,074 m` (median `302 m`, mean `318 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `22.37%` (279,886.1 km²).
- **Empirical Lapse Rate:** `-4.08°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.289` for BIO1 vs elevation, `r = -0.022` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 279,886.07 | 22.37% | 27.16 | 32.9 | 321.3 |
| 21 | Moderate & Dry | `#F2B980` | 133,370.63 | 10.66% | 28.23 | 39.2 | 329.7 |
| 31 | Hot & Dry | `#D95F02` | 3,805.57 | 0.30% | 29.07 | 52.4 | 342.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 25,906.19 | 2.07% | 27.48 | 74.1 | 340.4 |
| 22 | Moderate & Moderate | `#9E93A6` | 141,359.53 | 11.30% | 28.55 | 105.5 | 347.7 |
| 32 | Hot & Moderate | `#994D32` | 249,796.03 | 19.96% | 29.71 | 183.2 | 313.5 |
| 13 | Cool & Wet | `#1C6BA0` | 98,357.74 | 7.86% | 27.28 | 1,073.2 | 388.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 155,243.35 | 12.41% | 28.49 | 716.9 | 313.4 |
| 33 | Hot & Wet | `#2E1E36` | 163,461.18 | 13.06% | 29.52 | 533.9 | 238.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 30.85 | 230.1 | 273 | 16.262 | 0.722 |
| Coldest pixel | 24.26 | 481.0 | 944 | 15.173 | -2.540 |
| Wettest pixel | 24.76 | 1,680.9 | 781 | 12.003 | -10.764 |
| Driest pixel | 27.05 | 16.7 | 239 | 23.250 | -2.071 |
| Highest pixel | 25.96 | 394.4 | 1,074 | 15.265 | -1.669 |
| Lowest pixel | 30.75 | 531.1 | 21 | 14.695 | -12.009 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Bamako | 12.652 | -8.002 | 334 | 27.84 | 902.7 | 13 (Cool & Wet) |
| Sikasso | 11.320 | -5.680 | 377 | 27.23 | 1,078.4 | 13 (Cool & Wet) |
| Ségou | 13.440 | -6.260 | 290 | 28.65 | 619.4 | 23 (Moderate & Wet) |
| Gao | 16.267 | -0.050 | 254 | 30.55 | 169.8 | 32 (Hot & Moderate) |
| Mopti | 14.490 | -4.180 | 265 | 29.75 | 474.5 | 33 (Hot & Wet) |
| Koutiala | 12.390 | -5.470 | 356 | 27.89 | 877.6 | 23 (Moderate & Wet) |
| Kayes | 14.450 | -11.440 | 33 | 30.45 | 582.9 | 33 (Hot & Wet) |
| Timbuktu | 16.767 | -3.017 | 262 | 29.35 | 161.0 | 32 (Hot & Moderate) |
| Kati | 12.750 | -8.080 | 496 | 27.14 | 888.6 | 13 (Cool & Wet) |
| Markala | 13.670 | -6.070 | 286 | 28.95 | 577.0 | 23 (Moderate & Wet) |
| Kita | 13.050 | -9.483 | 348 | 28.01 | 966.3 | 23 (Moderate & Wet) |
| San | 13.300 | -4.900 | 283 | 28.79 | 671.5 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
