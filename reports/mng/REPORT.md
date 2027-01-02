# Mongolia (MNG) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 1,566,284 km² (1,649,242 grid pixels; `2,668,155` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (46.8°N, 103.1°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Mongolia Thermo-Pluviometric Map](../../outputs_web/mng/map_4x5.jpg)

![Mongolia Climate-Topography Summary](../../outputs_web/mng/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `-15.82°C` to `12.24°C` (median `1.20°C`, mean `1.07°C`, tertiles `T1 = -0.07°C`, `T2 = 2.64°C`).
- **Annual Precipitation (BIO12):** `26.1` to `1,185.5 mm/yr` (median `216.0 mm/yr`, mean `231.7 mm/yr`, tertiles `P1 = 145.6 mm/yr`, `P2 = 271.4 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `534 m` to `4,046 m` (median `1,373 m`, mean `1,487 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `27.90%` (436,970.0 km²).
- **Empirical Lapse Rate:** `-5.21°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.693` for BIO1 vs elevation, `r = 0.322` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 12,875.07 | 0.82% | -1.52 | 129.1 | 2,041.2 |
| 21 | Moderate & Dry | `#F2B980` | 72,249.33 | 4.61% | 1.64 | 116.1 | 1,593.5 |
| 31 | Hot & Dry | `#D95F02` | 436,969.98 | 27.90% | 5.69 | 99.7 | 1,266.6 |
| 12 | Cool & Moderate | `#8AB8D8` | 147,574.74 | 9.42% | -2.75 | 217.9 | 2,117.6 |
| 22 | Moderate & Moderate | `#9E93A6` | 289,457.93 | 18.48% | 1.39 | 219.8 | 1,245.3 |
| 32 | Hot & Moderate | `#994D32` | 85,061.72 | 5.43% | 3.90 | 170.2 | 1,186.9 |
| 13 | Cool & Wet | `#1C6BA0` | 361,645.53 | 23.09% | -3.75 | 411.8 | 1,924.5 |
| 23 | Moderate & Wet | `#2E4A6E` | 160,387.13 | 10.24% | 0.78 | 312.6 | 1,020.9 |
| 33 | Hot & Wet | `#2E1E36` | 62.68 | 0.00% | 2.90 | 289.6 | 1,443.2 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 12.24 | 27.5 | 534 | 43.820 | 95.644 |
| Coldest pixel | -15.82 | 799.1 | 3,802 | 49.146 | 87.845 |
| Wettest pixel | -9.65 | 1,185.5 | 2,502 | 51.156 | 101.956 |
| Driest pixel | 11.65 | 26.1 | 620 | 43.762 | 95.834 |
| Highest pixel | -12.66 | 409.2 | 4,046 | 46.616 | 93.600 |
| Lowest pixel | 12.24 | 27.5 | 534 | 43.820 | 95.644 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Ulaanbaatar | 47.919 | 106.915 | 1,296 | -0.32 | 228.2 | 12 (Cool & Moderate) |
| Erdenet | 49.053 | 104.118 | 1,252 | 0.55 | 340.7 | 23 (Moderate & Wet) |
| Darkhan | 49.462 | 105.972 | 712 | 1.95 | 301.9 | 23 (Moderate & Wet) |
| Ulaangom | 49.983 | 92.067 | 935 | 2.25 | 192.8 | 22 (Moderate & Moderate) |
| Olgiy | 48.934 | 89.950 | 1,946 | -1.88 | 135.2 | 11 (Cool & Dry) |
| Choibalsan | 48.067 | 114.506 | 753 | 1.82 | 234.5 | 22 (Moderate & Moderate) |
| Altai | 46.362 | 96.256 | 2,170 | 0.01 | 203.6 | 22 (Moderate & Moderate) |
| Dund-Us | 48.017 | 91.633 | 1,390 | 1.85 | 150.1 | 22 (Moderate & Moderate) |
| Arvaikheer | 46.250 | 102.767 | 1,856 | 0.22 | 316.2 | 23 (Moderate & Wet) |
| Mörön | 49.645 | 100.154 | 1,282 | 1.33 | 249.3 | 22 (Moderate & Moderate) |
| Bayankhongor | 46.300 | 100.983 | 2,289 | -2.53 | 311.4 | 13 (Cool & Wet) |
| Suchboatar | 50.250 | 106.200 | 707 | 0.90 | 323.1 | 23 (Moderate & Wet) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
