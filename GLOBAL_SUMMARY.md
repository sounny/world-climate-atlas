# World Climate Atlas - Global Summary (1981-2010)

**Author:** Moulay Anwar Sounny-Slitine, PhD (`sounny.com`)  
**Coverage:** `252` land countries and territories (`full`: `241`, `small`: `10`, `microstate`: `1`)  
**Data:** CHELSA v2.1 (`BIO1` and `BIO12`, `1981-2010`), Copernicus DEM GLO-90, GADM 4.1 (`MAR+ESH` unified for Morocco; `XCA` Caspian Sea excluded)

![Global Overview Charts](data/global_overview_charts.jpg)

## Matrix Sparsity Among Full-Resolution Countries

- Countries with **`0.00%` Cool & Dry (`11`)**: `16` of `241` full units.
- Countries with **`0.00%` Hot & Wet (`33`)**: `10` of `241` full units.

## Global Rankings (Full-Resolution Countries, `>= 100` CHELSA Cells)

### Largest Internal Temperature Range (`BIO1` max - min)
| Rank | Country | Range (°C) | Mean (°C) |
| ---: | :--- | ---: | ---: |
| 1 | [Pakistan](reports/pak/REPORT.md) | 63.9 | 20.1 |
| 2 | [United States](reports/usa/REPORT.md) | 58.9 | 9.3 |
| 3 | [India](reports/ind/REPORT.md) | 55.5 | 23.7 |
| 4 | [China](reports/chn/REPORT.md) | 52.3 | 6.8 |
| 5 | [Antarctica](reports/ata/REPORT.md) | 52.2 | -35.0 |
| 6 | [Afghanistan](reports/afg/REPORT.md) | 51.5 | 12.1 |
| 7 | [Nepal](reports/npl/REPORT.md) | 50.8 | 12.6 |
| 8 | [Tajikistan](reports/tjk/REPORT.md) | 47.9 | -0.2 |
| 9 | [Kyrgyzstan](reports/kgz/REPORT.md) | 46.1 | 0.2 |
| 10 | [Argentina](reports/arg/REPORT.md) | 44.5 | 14.5 |

### Highest Mean Annual Precipitation (`BIO12`)
| Rank | Country | Mean (mm/yr) | Max (mm/yr) |
| ---: | :--- | ---: | ---: |
| 1 | [American Samoa](reports/asm/REPORT.md) | 5,493 | 6,512 |
| 2 | [Wallis and Futuna](reports/wlf/REPORT.md) | 4,602 | 6,520 |
| 3 | [Micronesia](reports/fsm/REPORT.md) | 4,542 | 6,041 |
| 4 | [Samoa](reports/wsm/REPORT.md) | 4,076 | 5,718 |
| 5 | [Palau](reports/plw/REPORT.md) | 3,933 | 4,281 |
| 6 | [Brunei](reports/brn/REPORT.md) | 3,905 | 6,222 |
| 7 | [Solomon Islands](reports/slb/REPORT.md) | 3,784 | 5,583 |
| 8 | [Costa Rica](reports/cri/REPORT.md) | 3,716 | 6,549 |
| 9 | [Tokelau](reports/tkl/REPORT.md) | 3,331 | 3,614 |
| 10 | [Papua New Guinea](reports/png/REPORT.md) | 3,299 | 6,553 |

### Lowest Mean Annual Precipitation (`BIO12`)
| Rank | Country | Mean (mm/yr) | Min (mm/yr) |
| ---: | :--- | ---: | ---: |
| 1 | [Egypt](reports/egy/REPORT.md) | 12.3 | 0.4 |
| 2 | [Libya](reports/lby/REPORT.md) | 30.3 | 0.8 |
| 3 | [Oman](reports/omn/REPORT.md) | 67.9 | 27.5 |
| 4 | [Algeria](reports/dza/REPORT.md) | 74.6 | 5.2 |
| 5 | [United Arab Emirates](reports/are/REPORT.md) | 78.0 | 49.1 |
| 6 | [Bahrain](reports/bhr/REPORT.md) | 83.3 | 79.2 |
| 7 | [Saudi Arabia](reports/sau/REPORT.md) | 89.6 | 7.9 |
| 8 | [Mauritania](reports/mrt/REPORT.md) | 92.5 | 22.3 |
| 9 | [Qatar](reports/qat/REPORT.md) | 93.9 | 66.1 |
| 10 | [Kuwait](reports/kwt/REPORT.md) | 122.1 | 103.4 |

### Temperature-Elevation Slope (Latitude-Confounded for Large/Polar Units)

> **Methodological caveat:** Unadjusted regression of 200 m elevation-bin medians against elevation conflates latitudinal cooling with adiabatic lapse rate for wide-latitude and polar units. Values steeper than the dry adiabatic lapse rate (`-9.8 °C / 1,000 m`), such as Australia (`-10.59 °C/km`) and Antarctica (`-9.95 °C/km`), reflect latitude confounding rather than pure atmospheric lapse rate.

| Rank | Country | Slope (°C / 1,000 m) | Max Elev. (m) |
| ---: | :--- | ---: | ---: |
| 1 | [Australia](reports/aus/REPORT.md) | -10.59 | 2,069 |
| 2 | [Antarctica](reports/ata/REPORT.md) | -9.95 | 4,681 |
| 3 | [Pakistan](reports/pak/REPORT.md) | -8.30 | 7,743 |
| 4 | [Sweden](reports/swe/REPORT.md) | -8.01 | 1,899 |
| 5 | [Iraq](reports/irq/REPORT.md) | -7.71 | 3,513 |
| 6 | [Afghanistan](reports/afg/REPORT.md) | -7.66 | 7,295 |
| 7 | [Finland](reports/fin/REPORT.md) | -7.28 | 1,292 |
| 8 | [India](reports/ind/REPORT.md) | -7.21 | 7,866 |
| 9 | [Uruguay](reports/ury/REPORT.md) | -7.17 | 490 |
| 10 | [Brazil](reports/bra/REPORT.md) | -7.09 | 2,541 |

## CHELSA v2.1 BIO12 uint16 Saturation Disclosure (`6,553.5 mm/yr` Ceiling)

CHELSA v2.1 distributes `BIO12` as `uint16` with scale `0.1` and nodata sentinel `65535` (`6,553.5 mm/yr`). Where valid `BIO1` pixels coincide with `BIO12 == 65535`, hyper-wet cells exceed or hit the `uint16` ceiling and are filled from nearest valid neighbors during rasterization, so peak and mean rainfall figures in those units represent lower bounds.

Affected country/territory units detected (`31`): Venezuela (6,553.4 mm/yr, 4,205 native capped cells), Colombia (6,553.3 mm/yr, 48,690 native capped cells), India (6,553.2 mm/yr, 13,919 native capped cells), Papua New Guinea (6,553.1 mm/yr, 15,660 native capped cells), Bangladesh (6,553.1 mm/yr, 2,566 native capped cells), Peru (6,552.8 mm/yr, 566 native capped cells), Malaysia (6,552.7 mm/yr, 1,936 native capped cells), Ecuador (6,552.4 mm/yr, 2,790 native capped cells), Democratic Republic of the Congo (6,551.7 mm/yr, 628 native capped cells), Myanmar (6,551.6 mm/yr, 414 native capped cells), Cameroon (6,551.3 mm/yr, 11 native capped cells), Philippines (6,550.7 mm/yr, 820 native capped cells), Costa Rica (6,549.4 mm/yr, 1,542 native capped cells), Ethiopia (6,543.1 mm/yr, 537 native capped cells), Iceland (6,543.1 mm/yr, 42 native capped cells), Chile (6,537.0 mm/yr, 65,585 native capped cells), United States (6,536.9 mm/yr, 22,782 native capped cells), Indonesia (6,531.2 mm/yr, 56,804 native capped cells), and 13 additional units (see individual reports).
