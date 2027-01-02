# Papua New Guinea (PNG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 464,220 km² (868,794 grid pixels; `558,960` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (6.5°S, 145.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Papua New Guinea Thermo-Pluviometric Map](../../outputs_web/png/map_4x5.jpg)

![Papua New Guinea Climate-Topography Summary](../../outputs_web/png/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `3.19°C` to `27.16°C` (median `25.23°C`, mean `23.17°C`, tertiles `T1 = 23.14°C`, `T2 = 25.93°C`).
- **Annual Precipitation (BIO12):** `1162.8` to `6,553.1 mm/yr` (median `3,122.6 mm/yr`, mean `3,298.7 mm/yr`, tertiles `P1 = 2715.8 mm/yr`, `P2 = 3543.9 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-101 m` to `4,328 m` (median `201 m`, mean `606 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `18.95%` (87,991.9 km²).
- **Empirical Lapse Rate:** `-5.26°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.994` for BIO1 vs elevation, `r = 0.340` for BIO12 vs elevation).
- **CHELSA v2.1 Rainfall Ceiling Note:** 15,660 native ~1 km BIO12 source cell(s) hit the uint16 maximum/nodata sentinel (`65535`, i.e., `6,553.5 mm/yr`) where BIO1 is valid. Those cells are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in hyper-wet zones represent lower bounds.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 22,485.55 | 4.84% | 18.69 | 2,313.6 | 1,457.2 |
| 21 | Moderate & Dry | `#F2B980` | 44,262.58 | 9.53% | 25.27 | 2,323.5 | 187.9 |
| 31 | Hot & Dry | `#D95F02` | 87,991.91 | 18.95% | 26.25 | 2,212.0 | 31.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 45,782.74 | 9.86% | 18.39 | 3,142.7 | 1,520.5 |
| 22 | Moderate & Moderate | `#9E93A6` | 64,272.59 | 13.85% | 25.00 | 3,113.0 | 235.2 |
| 32 | Hot & Moderate | `#994D32` | 44,684.70 | 9.63% | 26.35 | 3,108.1 | 45.6 |
| 13 | Cool & Wet | `#1C6BA0` | 86,471.75 | 18.63% | 18.01 | 4,548.6 | 1,564.7 |
| 23 | Moderate & Wet | `#2E4A6E` | 46,204.86 | 9.95% | 24.71 | 4,572.5 | 302.1 |
| 33 | Hot & Wet | `#2E1E36` | 22,063.43 | 4.75% | 26.34 | 4,276.4 | 67.5 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 27.16 | 3,830.7 | 3 | -5.936 | 147.019 |
| Coldest pixel | 3.19 | 5,977.0 | 4,236 | -5.780 | 145.026 |
| Wettest pixel | 21.49 | 6,553.1 | 894 | -5.298 | 151.161 |
| Driest pixel | 26.16 | 1,162.8 | 18 | -9.597 | 147.354 |
| Highest pixel | 3.20 | 5,971.7 | 4,328 | -5.780 | 145.032 |
| Lowest pixel | 26.86 | 4,329.2 | -101 | -3.129 | 152.637 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Port Moresby | -9.465 | 147.192 | 68 | 26.12 | 1,325.2 | 31 (Hot & Dry) |
| Lae | -6.733 | 146.990 | 7 | 26.05 | 2,990.3 | 32 (Hot & Moderate) |
| Madang | -5.225 | 145.785 | 7 | 26.45 | 3,345.9 | 32 (Hot & Moderate) |
| Mt. Hagen | -5.863 | 144.217 | 1,741 | 17.77 | 3,199.8 | 12 (Cool & Moderate) |
| Arawa | -6.228 | 155.566 | 10 | 25.89 | 3,468.2 | 22 (Moderate & Moderate) |
| Goroka | -6.083 | 145.386 | 1,575 | 18.82 | 2,136.3 | 11 (Cool & Dry) |
| Popondetta | -8.769 | 148.248 | 107 | 25.44 | 2,968.0 | 22 (Moderate & Moderate) |
| Mendi | -6.144 | 143.645 | 1,977 | 16.25 | 3,740.4 | 13 (Cool & Wet) |
| Kavieng | -2.581 | 150.813 | 5 | 27.05 | 3,139.5 | 32 (Hot & Moderate) |
| Kimbe | -5.550 | 150.143 | 48 | 26.30 | 3,632.7 | 33 (Hot & Wet) |
| Daru | -9.109 | 143.234 | 14 | 26.16 | 1,880.4 | 31 (Hot & Dry) |
| Alotau | -10.302 | 150.459 | 47 | 25.44 | 2,693.1 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
