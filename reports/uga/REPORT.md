# Uganda (UGA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Africa  
**Mapped Area:** 241,402 km² (3,636,564 grid pixels; `284,288` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (1.3°N, 32.4°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Uganda Thermo-Pluviometric Map](../../outputs_web/uga/map_4x5.jpg)

![Uganda Climate-Topography Summary](../../outputs_web/uga/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `0.25°C` to `26.95°C` (median `23.15°C`, mean `22.80°C`, tertiles `T1 = 22.25°C`, `T2 = 23.69°C`).
- **Annual Precipitation (BIO12):** `430.7` to `6,529.2 mm/yr` (median `1,256.5 mm/yr`, mean `1,309.5 mm/yr`, tertiles `P1 = 1127.4 mm/yr`, `P2 = 1393.0 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `614 m` to `4,723 m` (median `1,133 m`, mean `1,153 m`).
- **Dominant Bivariate Class:** **Moderate & Wet (Class 23)** covers `19.18%` (46,304.4 km²).
- **Empirical Lapse Rate:** `-6.08°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.902` for BIO1 vs elevation, `r = 0.296` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 4 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 27,400.40 | 11.35% | 21.08 | 983.5 | 1,350.9 |
| 21 | Moderate & Dry | `#F2B980` | 18,352.68 | 7.60% | 22.98 | 917.2 | 1,193.0 |
| 31 | Hot & Dry | `#D95F02` | 34,714.30 | 14.38% | 24.79 | 885.0 | 994.9 |
| 12 | Cool & Moderate | `#8AB8D8` | 34,313.22 | 14.21% | 20.82 | 1,252.8 | 1,289.2 |
| 22 | Moderate & Moderate | `#9E93A6` | 15,810.25 | 6.55% | 23.13 | 1,279.4 | 1,085.2 |
| 32 | Hot & Moderate | `#994D32` | 30,343.91 | 12.57% | 24.61 | 1,253.0 | 945.0 |
| 13 | Cool & Wet | `#1C6BA0` | 18,753.76 | 7.77% | 19.78 | 1,974.4 | 1,525.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 46,304.38 | 19.18% | 23.09 | 1,704.8 | 1,118.0 |
| 33 | Hot & Wet | `#2E1E36` | 15,409.24 | 6.38% | 24.42 | 1,583.6 | 939.9 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 26.95 | 961.8 | 642 | 2.895 | 31.281 |
| Coldest pixel | 0.25 | 6,493.1 | 4,393 | 0.389 | 29.896 |
| Wettest pixel | 1.22 | 6,529.2 | 4,681 | 0.373 | 29.880 |
| Driest pixel | 24.68 | 430.7 | 1,140 | 2.857 | 34.733 |
| Highest pixel | 0.90 | 6,504.4 | 4,723 | 0.368 | 29.877 |
| Lowest pixel | 26.74 | 1,040.6 | 614 | 3.583 | 32.020 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Kampala | 0.319 | 32.581 | 1,230 | 21.34 | 1,390.5 | 12 (Cool & Moderate) |
| Mbale | 1.090 | 34.170 | 1,111 | 22.15 | 2,364.8 | 13 (Cool & Wet) |
| Jinja | 0.440 | 33.200 | 1,174 | 22.04 | 1,367.0 | 12 (Cool & Moderate) |
| Arua | 3.020 | 30.900 | 1,194 | 22.54 | 1,135.5 | 22 (Moderate & Moderate) |
| Entebbe | 0.060 | 32.460 | 1,173 | 22.25 | 1,581.1 | 23 (Moderate & Wet) |
| Tororo | 0.710 | 34.170 | 1,164 | 21.75 | 1,743.5 | 13 (Cool & Wet) |
| Gulu | 2.780 | 32.280 | 1,076 | 23.67 | 1,602.0 | 23 (Moderate & Wet) |
| Lira | 2.260 | 32.890 | 1,093 | 23.55 | 1,440.2 | 23 (Moderate & Wet) |
| Mbarara | -0.600 | 30.650 | 1,446 | 20.57 | 992.8 | 11 (Cool & Dry) |
| Bombo | 0.583 | 32.533 | 1,200 | 20.54 | 1,382.4 | 12 (Cool & Moderate) |
| Kasese | 0.171 | 30.081 | 969 | 24.08 | 1,419.0 | 33 (Hot & Wet) |
| Masaka | -0.330 | 31.730 | 1,248 | 20.87 | 1,354.1 | 12 (Cool & Moderate) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
