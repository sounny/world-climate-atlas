# Norfolk Island (NFK) - Thermo-Pluviometric Profile (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Continent:** Oceania  
**Mapped Area:** 41 km² (1,028,057 grid pixels; `79` overlapping CHELSA ~1 km source cells, tier: `small`)  
**Projection:** Lambert Azimuthal Equal-Area (29.0°S, 168.0°E)  
**Boundaries:** GADM 4.1 ADM0

---

## Visual Plates

![Norfolk Island Thermo-Pluviometric Map](../../outputs_web/nfk/map_4x5.jpg)

![Norfolk Island Climate-Topography Summary](../../outputs_web/nfk/summary_chart.jpg)

---

## Executive Summary

- **Annual Mean Temperature (BIO1):** `18.55°C` to `19.79°C` (median `19.33°C`, mean `19.34°C`, tertiles `T1 = 19.25°C`, `T2 = 19.45°C`).
- **Annual Precipitation (BIO12):** `1186.3` to `1,352.4 mm/yr` (median `1,284.5 mm/yr`, mean `1,280.3 mm/yr`, tertiles `P1 = 1254.7 mm/yr`, `P2 = 1312.6 mm/yr`).
- **Elevation (Copernicus DEM GLO-90):** `-0 m` to `309 m` (median `95 m`, mean `93 m`).
- **Dominant Bivariate Class:** **Hot & Dry (Class 31)** covers `19.88%` (8.1 km²).
- **Empirical Lapse Rate:** `-2.22°C per 1,000 m` across 200 m elevation bins (pixel Pearson `r = -0.886` for BIO1 vs elevation, `r = 0.291` for BIO12 vs elevation).
- **Scale Note:** This unit overlaps fewer than 100 native ~1 km CHELSA cells (`tier = small`), so within-country gradients reflect a coarse climatological sample.

## Equal-Area Tertile Matrix (3x3)

| Code | Class Label | Hex | Area (km²) | Share (%) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Mean Elev. (m) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| 11 | Cool & Dry | `#E4E1DB` | 0.36 | 0.88% | 19.20 | 1,252.0 | 116.7 |
| 21 | Moderate & Dry | `#F2B980` | 5.11 | 12.57% | 19.35 | 1,234.9 | 91.4 |
| 31 | Hot & Dry | `#D95F02` | 8.08 | 19.88% | 19.59 | 1,214.2 | 49.7 |
| 12 | Cool & Moderate | `#8AB8D8` | 7.76 | 19.10% | 19.04 | 1,286.7 | 147.3 |
| 22 | Moderate & Moderate | `#9E93A6` | 3.46 | 8.50% | 19.33 | 1,282.6 | 94.0 |
| 32 | Hot & Moderate | `#994D32` | 2.33 | 5.74% | 19.56 | 1,276.3 | 36.4 |
| 13 | Cool & Wet | `#1C6BA0` | 4.99 | 12.27% | 19.16 | 1,327.4 | 124.0 |
| 23 | Moderate & Wet | `#2E4A6E` | 5.42 | 13.34% | 19.33 | 1,339.4 | 95.5 |
| 33 | Hot & Wet | `#2E1E36` | 3.14 | 7.72% | 19.56 | 1,335.5 | 52.6 |

## Empirical Climate & Terrain Extrema

| Extreme | BIO1 (°C) | BIO12 (mm/yr) | Elev. (m) | Lat (°N) | Lon (°E) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Hottest pixel | 19.79 | 1,217.3 | 0 | -29.008 | 167.914 |
| Coldest pixel | 18.55 | 1,281.0 | 225 | -29.013 | 167.937 |
| Wettest pixel | 19.35 | 1,352.4 | 62 | -29.029 | 167.979 |
| Driest pixel | 19.75 | 1,186.3 | 0 | -29.053 | 167.919 |
| Highest pixel | 18.67 | 1,278.3 | 309 | -29.016 | 167.937 |
| Lowest pixel | 19.64 | 1,193.5 | -0 | -29.127 | 167.950 |

## Data Sources & Citations

- Karger, D. N., Conrad, O., Bohner, J., Kawohl, T., Kreft, H., Soria-Auza, R. W., Zimmermann, N. E., Linder, H. P., & Kessler, M. (2017). Climatologies at high resolution for the earth's land surface areas. *Scientific Data*, 4, 170122. https://doi.org/10.1038/sdata.2017.122
- Karger, D. N., et al. (2021). Climatologies at high resolution for the earth's land surface areas Version 2.1 (CHELSA V2.1). EnviDat. https://doi.org/10.16904/envidat.228.v2.1
- European Space Agency (ESA) & Airbus (2024). Copernicus DEM GLO-90 (90 m Global Digital Elevation Model). https://doi.org/10.5270/ESA-c5d3d65
- GADM (2022). Database of Global Administrative Areas, Version 4.1. https://gadm.org
- Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291-1298. https://doi.org/10.1109/TVCG.2009.113
