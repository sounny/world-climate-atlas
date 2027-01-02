# Vietnam (VNM) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Asia  
**Mapped Area:** 329,531 km² (720,048 grid pixels; `409,906` overlapping CHELSA ~1 km source cells, tier: `full`)  
**Projection:** Lambert Azimuthal Equal-Area (16.6°N, 106.3°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Vietnam Thermo-Pluviometric Map](../../outputs_web/vnm/map_4x5.jpg)

![Vietnam Climate-Topography Summary](../../outputs_web/vnm/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `8.14°C` to `28.05°C` (median `23.86°C`, mean `23.68°C`, tertiles `T1 = 22.70°C`, `T2 = 25.06°C`).
- **Annual Precipitation (BIO12):** `832.4` to `4,912.5 mm/yr` (median `2,028.9 mm/yr`, mean `2,125.2 mm/yr`, tertiles `P1 = 1849.1 mm/yr`, `P2 = 2280.5 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-22 m` to `2,966 m` (median `248 m`, mean `388 m`).
- **Dominant Bivariate Class:** **Moderate & Moderate (Class 22)** covers `12.00%` (39,529.2 km²).
- **Empirical Lapse Rate:** `-6.09°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.870` for BIO1 vs elevation, `r = 0.186` for BIO12 vs elevation).

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 33,895.51 | 10.29% | 21.06 | 1,603.4 | 661.5 |
| 21 | Moderate & Dry | `#F2B980` | 36,603.89 | 11.11% | 23.87 | 1,684.5 | 194.8 |
| 31 | Hot & Dry | `#D95F02` | 39,344.31 | 11.94% | 26.94 | 1,611.6 | 54.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 37,429.95 | 11.36% | 20.52 | 2,055.7 | 811.1 |
| 22 | Moderate & Moderate | `#9E93A6` | 39,529.20 | 12.00% | 23.76 | 2,011.7 | 242.6 |
| 32 | Hot & Moderate | `#994D32` | 32,884.10 | 9.98% | 26.90 | 2,062.3 | 84.3 |
| 13 | Cool & Wet | `#1C6BA0` | 38,518.25 | 11.69% | 20.03 | 2,722.3 | 984.9 |
| 23 | Moderate & Wet | `#2E4A6E` | 33,710.62 | 10.23% | 23.85 | 2,731.2 | 344.0 |
| 33 | Hot & Wet | `#2E1E36` | 37,615.30 | 11.41% | 26.25 | 2,650.1 | 105.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 28.05 | 1,789.6 | 9 | 11.614 | 105.817 |
| Coldest pixel | 8.14 | 2,413.1 | 2,966 | 22.302 | 103.775 |
| Wettest pixel | 18.54 | 4,912.5 | 1,068 | 22.466 | 104.823 |
| Driest pixel | 26.45 | 832.4 | 2 | 11.227 | 108.831 |
| Highest pixel | 8.14 | 2,413.1 | 2,966 | 22.302 | 103.775 |
| Lowest pixel | 23.31 | 2,845.1 | -22 | 21.031 | 107.327 |

## Benchmark Cities (Natural Earth 10m)

| City | Lat (°N) | Lon (°E) | Elev. (m) | BIO1 (°C) | BIO12 (mm/yr) | Class |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| Hanoi | 21.035 | 105.848 | 19 | 24.05 | 1,885.0 | 22 (Moderate & Moderate) |
| Ho Chi Minh City | 10.762 | 106.703 | 9 | 27.45 | 1,840.1 | 31 (Hot & Dry) |
| Haiphong | 20.832 | 106.678 | 5 | 23.95 | 1,852.5 | 22 (Moderate & Moderate) |
| Can Tho | 10.050 | 105.770 | 6 | 27.05 | 1,711.8 | 31 (Hot & Dry) |
| Hue | 16.470 | 107.580 | 6 | 25.95 | 2,975.4 | 33 (Hot & Wet) |
| Qui Nhon | 13.780 | 109.180 | 5 | 26.25 | 2,478.9 | 33 (Hot & Wet) |
| Biên Hòa | 10.970 | 106.830 | 10 | 27.45 | 1,958.4 | 32 (Hot & Moderate) |
| Vinh | 18.700 | 105.680 | 8 | 24.86 | 2,146.9 | 22 (Moderate & Moderate) |
| Thái Nguyên | 21.600 | 105.830 | 30 | 23.63 | 1,982.8 | 22 (Moderate & Moderate) |
| Nha Trang | 12.250 | 109.170 | 3 | 26.85 | 1,606.2 | 31 (Hot & Dry) |
| Cà Mau | 9.177 | 105.150 | 5 | 27.15 | 2,436.3 | 33 (Hot & Wet) |
| Việt Trì | 21.330 | 105.430 | 10 | 24.25 | 1,727.1 | 21 (Moderate & Dry) |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Böhner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
