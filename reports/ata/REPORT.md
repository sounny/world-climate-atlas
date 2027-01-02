# Antarctica (ATA) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Antarctica  
**Mapped Area:** 12,372,367 km² (2,323,080 grid pixels; `87,235,701` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Polar Lambert Azimuthal Equal-Area (90°S)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Antarctica Thermo-Pluviometric Map](../../outputs_web/ata/map_4x5.jpg)

![Antarctica Climate-Topography Summary](../../outputs_web/ata/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-53.55°C` to `-1.31°C` (median `-36.19°C`, mean `-34.96°C`, tertiles `T1 = -42.20°C`, `T2 = -28.45°C`).
- **Annual Precipitation (BIO12):** `20.7` to `5,940.6 mm/yr` (median `161.2 mm/yr`, mean `346.9 mm/yr`, tertiles `P1 = 93.0 mm/yr`, `P2 = 280.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-2 m` to `4,681 m` (median `2,369 m`, mean `2,208 m`).
- **Dominant Bivariate Class:** **Cool & Dry (Class 11)** covers `28.06%` (3,472,063.0 km²).
- **Empty Matrix Cells (`0.00%`):** 13 (Cool & Wet).
- **Empirical Lapse Rate:** `-9.95°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.932` for BIO1 vs elevation, `r = -0.585` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 564 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 3,472,062.95 | 28.06% | -47.82 | 52.0 | 3,258.4 |
| 21 | Moderate & Dry | `#F2B980` | 633,536.04 | 5.12% | -39.31 | 65.7 | 2,508.8 |
| 31 | Hot & Dry | `#D95F02` | 18,523.29 | 0.15% | -24.57 | 74.6 | 835.8 |
| 12 | Cool & Moderate | `#8AB8D8` | 652,054.01 | 5.27% | -44.52 | 126.9 | 3,052.0 |
| 22 | Moderate & Moderate | `#9E93A6` | 2,496,011.09 | 20.17% | -36.20 | 171.8 | 2,365.2 |
| 32 | Hot & Moderate | `#994D32` | 976,057.19 | 7.89% | -24.74 | 194.7 | 873.1 |
| 13 | Cool & Wet | `#1C6BA0` | 0.00 | 0.00% | - | - | - |
| 23 | Moderate & Wet | `#2E4A6E` | 994,569.83 | 8.04% | -32.60 | 418.9 | 2,261.4 |
| 33 | Hot & Wet | `#2E1E36` | 3,129,552.46 | 25.29% | -20.83 | 942.9 | 1,087.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | -1.31 | 1,053.8 | 27 | -62.637 | -61.287 |
| Coldest pixel | -53.55 | 40.0 | 3,794 | -81.656 | 56.997 |
| Wettest pixel | -6.23 | 5,940.6 | 407 | -65.834 | -64.542 |
| Driest pixel | -52.28 | 20.7 | 4,018 | -81.642 | 75.563 |
| Highest pixel | -29.51 | 391.3 | 4,681 | -78.527 | -85.577 |
| Lowest pixel | -2.02 | 1,548.7 | -2 | -62.985 | -60.586 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| McMurdo Station | -77.732 | 166.869 | 97 | -18.17 | 304.6 | 33 (Hot & Wet) |
| Esperanza Base | -63.375 | -57.026 | 100 | -5.30 | 1,340.7 | 33 (Hot & Wet) |
| Casey Station | -66.286 | 110.536 | 20 | -9.43 | 878.4 | 33 (Hot & Wet) |
| Mirny Station | -66.576 | 93.006 | 79 | -11.56 | 1,461.4 | 33 (Hot & Wet) |
| Marambio Base | -64.233 | -56.650 | 21 | -6.34 | 778.7 | 33 (Hot & Wet) |
| Rothera Station | -67.565 | -68.124 | 8 | -6.20 | 1,675.3 | 33 (Hot & Wet) |
| Dumont d'Urville Station | -66.775 | 139.964 | 327 | -13.83 | 1,304.1 | 33 (Hot & Wet) |
| Belgrano II Base | -77.866 | -34.617 | 117 | -16.64 | 444.6 | 33 (Hot & Wet) |
| King Sejong Station | -62.225 | -58.772 | 39 | -2.22 | 1,226.8 | 33 (Hot & Wet) |
| Davis Station | -68.778 | 78.141 | 159 | -11.56 | 345.7 | 33 (Hot & Wet) |
| Novolazarevskaya Station | -71.301 | -11.850 | 234 | -13.08 | 1,250.6 | 33 (Hot & Wet) |
| Halley Station | -76.092 | -26.474 | 162 | -15.15 | 809.6 | 33 (Hot & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
