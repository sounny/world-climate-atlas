# World Climate Atlas (CHELSA v2.1, 1981-2010)

**Live Interactive Atlas:** https://sounny.github.io/world-climate-atlas/

Global thermo-pluviometric bivariate 3D relief atlas covering **252 countries and territories** (plus **9 standalone US regional and state plates**), built in Python by **Moulay Anwar Sounny-Slitine, PhD** (`sounny.com`).

Each country includes:
- `4:5` social poster (`map_4x5.png` locally, web preview committed in `outputs_web/{iso3}/map_4x5.jpg`)
- `A4` print poster PNG and vector-text PDF (`outputs_full/{iso3}/map_a4.pdf`, local Drive archive)
- 3-panel climate-topography summary chart (`summary_chart.jpg` committed in `outputs_web/{iso3}/`)
- Structured report (`reports/{iso3}/REPORT.md`), full metrics (`stats.json`), and 9-class table (`classes.csv`)

See [GLOBAL_SUMMARY.md](GLOBAL_SUMMARY.md) for global rankings and [DECISIONS.md](DECISIONS.md) for boundary, palette, projection, and storage decisions.

## Complete Country & Territory Index

| ISO3 | Country / Territory | Continent | Tier | Area (km²) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Dominant Class | Report |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| `AFG` | Afghanistan | Asia | `full` | 643,830 | 12.1 | 446 | 31 (Hot & Dry) | [Report](reports/afg/REPORT.md) |
| `XAD` | Akrotiri and Dhekelia | Asia | `full` | 234 | 20.5 | 421 | 32 (Hot & Moderate) | [Report](reports/xad/REPORT.md) |
| `ALB` | Albania | Europe | `full` | 28,728 | 12.1 | 1,408 | 31 (Hot & Dry) | [Report](reports/alb/REPORT.md) |
| `DZA` | Algeria | Africa | `full` | 2,308,000 | 23.3 | 75 | 13 (Cool & Wet) | [Report](reports/dza/REPORT.md) |
| `ASM` | American Samoa | Oceania | `full` | 203 | 25.8 | 5,493 | 13 (Cool & Wet) | [Report](reports/asm/REPORT.md) |
| `AND` | Andorra | Europe | `full` | 451 | 3.5 | 1,196 | 31 (Hot & Dry) | [Report](reports/and/REPORT.md) |
| `AGO` | Angola | Africa | `full` | 1,246,881 | 22.0 | 1,102 | 12 (Cool & Moderate) | [Report](reports/ago/REPORT.md) |
| `AIA` | Anguilla | North America | `full` | 80 | 26.0 | 1,229 | 31 (Hot & Dry) | [Report](reports/aia/REPORT.md) |
| `ATA` | Antarctica | Antarctica | `full` | 12,372,367 | -35.0 | 347 | 11 (Cool & Dry) | [Report](reports/ata/REPORT.md) |
| `ATG` | Antigua and Barbuda | North America | `full` | 436 | 25.9 | 1,317 | 13 (Cool & Wet) | [Report](reports/atg/REPORT.md) |
| `ARG` | Argentina | South America | `full` | 2,780,216 | 14.5 | 740 | 11 (Cool & Dry) | [Report](reports/arg/REPORT.md) |
| `ARM` | Armenia | Asia | `full` | 29,691 | 6.0 | 713 | 31 (Hot & Dry) | [Report](reports/arm/REPORT.md) |
| `ABW` | Aruba | North America | `full` | 182 | 26.4 | 520 | 13 (Cool & Wet) | [Report](reports/abw/REPORT.md) |
| `AUS` | Australia | Oceania | `full` | 7,697,206 | 22.0 | 504 | 21 (Moderate & Dry) | [Report](reports/aus/REPORT.md) |
| `AUT` | Austria | Europe | `full` | 83,950 | 6.2 | 1,199 | 13 (Cool & Wet) | [Report](reports/aut/REPORT.md) |
| `AZE` | Azerbaijan | Asia | `full` | 86,234 | 12.0 | 532 | 13 (Cool & Wet) | [Report](reports/aze/REPORT.md) |
| `BHS` | Bahamas | North America | `full` | 13,421 | 25.1 | 1,093 | 31 (Hot & Dry) | [Report](reports/bhs/REPORT.md) |
| `BHR` | Bahrain | Asia | `full` | 715 | 25.8 | 83 | 13 (Cool & Wet) | [Report](reports/bhr/REPORT.md) |
| `BGD` | Bangladesh | Asia | `full` | 139,491 | 25.2 | 2,515 | 31 (Hot & Dry) | [Report](reports/bgd/REPORT.md) |
| `BRB` | Barbados | North America | `full` | 435 | 25.8 | 1,646 | 13 (Cool & Wet) | [Report](reports/brb/REPORT.md) |
| `BLR` | Belarus | Europe | `full` | 207,071 | 6.8 | 672 | 13 (Cool & Wet) | [Report](reports/blr/REPORT.md) |
| `BEL` | Belgium | Europe | `full` | 30,707 | 9.8 | 938 | 13 (Cool & Wet) | [Report](reports/bel/REPORT.md) |
| `BLZ` | Belize | North America | `full` | 22,042 | 25.2 | 2,169 | 31 (Hot & Dry) | [Report](reports/blz/REPORT.md) |
| `BEN` | Benin | Africa | `full` | 115,290 | 27.4 | 1,085 | 31 (Hot & Dry) | [Report](reports/ben/REPORT.md) |
| `BMU` | Bermuda | North America | `full` | 68 | 21.5 | 1,616 | 31 (Hot & Dry) | [Report](reports/bmu/REPORT.md) |
| `BTN` | Bhutan | Asia | `full` | 38,762 | 8.9 | 2,317 | 11 (Cool & Dry) | [Report](reports/btn/REPORT.md) |
| `BOL` | Bolivia | South America | `full` | 1,084,387 | 20.0 | 1,397 | 11 (Cool & Dry) | [Report](reports/bol/REPORT.md) |
| `BES` | Bonaire, Sint Eustatius and Saba | North America | `full` | 324 | 26.4 | 626 | 31 (Hot & Dry) | [Report](reports/bes/REPORT.md) |
| `BIH` | Bosnia and Herzegovina | Europe | `full` | 51,069 | 9.7 | 1,279 | 31 (Hot & Dry) | [Report](reports/bih/REPORT.md) |
| `BWA` | Botswana | Africa | `full` | 577,875 | 22.0 | 401 | 33 (Hot & Wet) | [Report](reports/bwa/REPORT.md) |
| `BVT` | Bouvet Island | Antarctica | `full` | 50 | -2.1 | 2,786 | 31 (Hot & Dry) | [Report](reports/bvt/REPORT.md) |
| `BRA` | Brazil | South America | `full` | 8,511,040 | 24.7 | 1,830 | 23 (Moderate & Wet) | [Report](reports/bra/REPORT.md) |
| `IOT` | British Indian Ocean Territory | Africa | `full` | 64 | 26.4 | 2,941 | 22 (Moderate & Moderate) | [Report](reports/iot/REPORT.md) |
| `VGB` | British Virgin Islands | North America | `full` | 168 | 25.8 | 1,262 | 31 (Hot & Dry) | [Report](reports/vgb/REPORT.md) |
| `BRN` | Brunei | Asia | `full` | 5,777 | 26.1 | 3,905 | 13 (Cool & Wet) | [Report](reports/brn/REPORT.md) |
| `BGR` | Bulgaria | Europe | `full` | 111,590 | 10.9 | 674 | 13 (Cool & Wet) | [Report](reports/bgr/REPORT.md) |
| `BFA` | Burkina Faso | Africa | `full` | 272,947 | 28.5 | 774 | 13 (Cool & Wet) | [Report](reports/bfa/REPORT.md) |
| `BDI` | Burundi | Africa | `full` | 26,933 | 20.3 | 1,333 | 13 (Cool & Wet) | [Report](reports/bdi/REPORT.md) |
| `CPV` | Cabo Verde | Africa | `full` | 4,092 | 22.9 | 204 | 12 (Cool & Moderate) | [Report](reports/cpv/REPORT.md) |
| `KHM` | Cambodia | Asia | `full` | 181,699 | 27.1 | 1,961 | 31 (Hot & Dry) | [Report](reports/khm/REPORT.md) |
| `CMR` | Cameroon | Africa | `full` | 466,054 | 24.3 | 1,846 | 31 (Hot & Dry) | [Report](reports/cmr/REPORT.md) |
| `CAN` | Canada | North America | `full` | 9,986,470 | -4.0 | 727 | 11 (Cool & Dry) | [Report](reports/can/REPORT.md) |
| `CYM` | Cayman Islands | North America | `full` | 281 | 26.6 | 1,411 | 32 (Hot & Moderate) | [Report](reports/cym/REPORT.md) |
| `CAF` | Central African Republic | Africa | `full` | 620,209 | 25.5 | 1,423 | 31 (Hot & Dry) | [Report](reports/caf/REPORT.md) |
| `TCD` | Chad | Africa | `full` | 1,269,946 | 26.7 | 305 | 11 (Cool & Dry) | [Report](reports/tcd/REPORT.md) |
| `CHL` | Chile | South America | `full` | 752,324 | 8.6 | 1,733 | 31 (Hot & Dry) | [Report](reports/chl/REPORT.md) |
| `CHN` | China | Asia | `full` | 9,391,501 | 6.8 | 762 | 33 (Hot & Wet) | [Report](reports/chn/REPORT.md) |
| `CXR` | Christmas Island | Oceania | `full` | 139 | 25.6 | 2,032 | 31 (Hot & Dry) | [Report](reports/cxr/REPORT.md) |
| `XCL` | Clipperton Island | North America | `small` | 10 | 26.2 | 3,124 | 22 (Moderate & Moderate) | [Report](reports/xcl/REPORT.md) |
| `CCK` | Cocos Islands | Oceania | `small` | 14 | 26.1 | 1,952 | 31 (Hot & Dry) | [Report](reports/cck/REPORT.md) |
| `COL` | Colombia | South America | `full` | 1,137,601 | 23.6 | 3,113 | 31 (Hot & Dry) | [Report](reports/col/REPORT.md) |
| `COM` | Comoros | Africa | `full` | 1,674 | 23.3 | 1,768 | 13 (Cool & Wet) | [Report](reports/com/REPORT.md) |
| `COK` | Cook Islands | Oceania | `full` | 284 | 24.7 | 2,799 | 33 (Hot & Wet) | [Report](reports/cok/REPORT.md) |
| `CRI` | Costa Rica | North America | `full` | 51,193 | 22.8 | 3,716 | 31 (Hot & Dry) | [Report](reports/cri/REPORT.md) |
| `HRV` | Croatia | Europe | `full` | 57,088 | 11.7 | 1,162 | 13 (Cool & Wet) | [Report](reports/hrv/REPORT.md) |
| `CUB` | Cuba | North America | `full` | 111,067 | 25.2 | 1,401 | 31 (Hot & Dry) | [Report](reports/cub/REPORT.md) |
| `CUW` | Curaçao | North America | `full` | 437 | 26.4 | 666 | 13 (Cool & Wet) | [Report](reports/cuw/REPORT.md) |
| `CYP` | Cyprus | Asia | `full` | 5,720 | 18.4 | 581 | 31 (Hot & Dry) | [Report](reports/cyp/REPORT.md) |
| `CZE` | Czechia | Europe | `full` | 78,844 | 8.1 | 719 | 13 (Cool & Wet) | [Report](reports/cze/REPORT.md) |
| `CIV` | Côte d'Ivoire | Africa | `full` | 321,552 | 26.2 | 1,307 | 13 (Cool & Wet) | [Report](reports/civ/REPORT.md) |
| `COD` | Democratic Republic of the Congo | Africa | `full` | 2,328,905 | 23.8 | 1,671 | 11 (Cool & Dry) | [Report](reports/cod/REPORT.md) |
| `DNK` | Denmark | Europe | `full` | 43,153 | 8.5 | 785 | 31 (Hot & Dry) | [Report](reports/dnk/REPORT.md) |
| `DJI` | Djibouti | Africa | `full` | 22,371 | 28.2 | 199 | 13 (Cool & Wet) | [Report](reports/dji/REPORT.md) |
| `DMA` | Dominica | North America | `full` | 755 | 24.3 | 2,533 | 13 (Cool & Wet) | [Report](reports/dma/REPORT.md) |
| `DOM` | Dominican Republic | North America | `full` | 48,093 | 23.8 | 1,545 | 31 (Hot & Dry) | [Report](reports/dom/REPORT.md) |
| `ECU` | Ecuador | South America | `full` | 256,430 | 20.4 | 2,526 | 33 (Hot & Wet) | [Report](reports/ecu/REPORT.md) |
| `EGY` | Egypt | Africa | `full` | 983,826 | 22.5 | 12 | 13 (Cool & Wet) | [Report](reports/egy/REPORT.md) |
| `SLV` | El Salvador | North America | `full` | 20,426 | 25.7 | 1,609 | 32 (Hot & Moderate) | [Report](reports/slv/REPORT.md) |
| `GNQ` | Equatorial Guinea | Africa | `full` | 26,971 | 23.3 | 2,990 | 21 (Moderate & Dry) | [Report](reports/gnq/REPORT.md) |
| `ERI` | Eritrea | Africa | `full` | 120,468 | 26.6 | 316 | 31 (Hot & Dry) | [Report](reports/eri/REPORT.md) |
| `EST` | Estonia | Europe | `full` | 45,516 | 5.9 | 724 | 31 (Hot & Dry) | [Report](reports/est/REPORT.md) |
| `SWZ` | Eswatini | Africa | `full` | 17,380 | 19.5 | 826 | 31 (Hot & Dry) | [Report](reports/swz/REPORT.md) |
| `ETH` | Ethiopia | Africa | `full` | 1,129,018 | 23.1 | 916 | 31 (Hot & Dry) | [Report](reports/eth/REPORT.md) |
| `FLK` | Falkland Islands | South America | `full` | 12,399 | 6.5 | 639 | 13 (Cool & Wet) | [Report](reports/flk/REPORT.md) |
| `FRO` | Faroe Islands | Europe | `full` | 1,439 | 6.0 | 2,510 | 13 (Cool & Wet) | [Report](reports/fro/REPORT.md) |
| `FJI` | Fiji | Oceania | `full` | 18,984 | 24.1 | 2,632 | 13 (Cool & Wet) | [Report](reports/fji/REPORT.md) |
| `FIN` | Finland | Europe | `full` | 337,360 | 2.4 | 744 | 31 (Hot & Dry) | [Report](reports/fin/REPORT.md) |
| `FRA` | France | Europe | `full` | 549,701 | 11.0 | 980 | 13 (Cool & Wet) | [Report](reports/fra/REPORT.md) |
| `GUF` | French Guiana | South America | `full` | 83,302 | 25.6 | 2,644 | 31 (Hot & Dry) | [Report](reports/guf/REPORT.md) |
| `PYF` | French Polynesia | Oceania | `full` | 4,022 | 24.7 | 2,598 | 31 (Hot & Dry) | [Report](reports/pyf/REPORT.md) |
| `ATF` | French Southern Territories | Antarctica | `full` | 7,878 | 2.8 | 2,088 | 31 (Hot & Dry) | [Report](reports/atf/REPORT.md) |
| `GAB` | Gabon | Africa | `full` | 264,592 | 24.2 | 2,029 | 21 (Moderate & Dry) | [Report](reports/gab/REPORT.md) |
| `GMB` | Gambia | Africa | `full` | 10,666 | 27.8 | 812 | 13 (Cool & Wet) | [Report](reports/gmb/REPORT.md) |
| `GEO` | Georgia | Asia | `full` | 69,849 | 7.6 | 1,526 | 12 (Cool & Moderate) | [Report](reports/geo/REPORT.md) |
| `DEU` | Germany | Europe | `full` | 357,870 | 8.9 | 843 | 13 (Cool & Wet) | [Report](reports/deu/REPORT.md) |
| `GHA` | Ghana | Africa | `full` | 239,479 | 27.2 | 1,236 | 13 (Cool & Wet) | [Report](reports/gha/REPORT.md) |
| `GIB` | Gibraltar | Europe | `small` | 7.16 | 17.5 | 809 | 31 (Hot & Dry) | [Report](reports/gib/REPORT.md) |
| `GRC` | Greece | Europe | `full` | 132,724 | 14.3 | 738 | 13 (Cool & Wet) | [Report](reports/grc/REPORT.md) |
| `GRL` | Greenland | North America | `full` | 2,159,336 | -18.7 | 539 | 33 (Hot & Wet) | [Report](reports/grl/REPORT.md) |
| `GRD` | Grenada | North America | `full` | 360 | 25.5 | 1,894 | 31 (Hot & Dry) | [Report](reports/grd/REPORT.md) |
| `GLP` | Guadeloupe | North America | `full` | 1,649 | 25.2 | 1,805 | 31 (Hot & Dry) | [Report](reports/glp/REPORT.md) |
| `GUM` | Guam | Oceania | `full` | 550 | 26.5 | 2,617 | 31 (Hot & Dry) | [Report](reports/gum/REPORT.md) |
| `GTM` | Guatemala | North America | `full` | 109,147 | 22.5 | 2,215 | 13 (Cool & Wet) | [Report](reports/gtm/REPORT.md) |
| `GGY` | Guernsey | Europe | `full` | 88 | 11.7 | 887 | 31 (Hot & Dry) | [Report](reports/ggy/REPORT.md) |
| `GIN` | Guinea | Africa | `full` | 244,880 | 25.8 | 1,790 | 31 (Hot & Dry) | [Report](reports/gin/REPORT.md) |
| `GNB` | Guinea-Bissau | Africa | `full` | 33,900 | 27.5 | 1,501 | 31 (Hot & Dry) | [Report](reports/gnb/REPORT.md) |
| `GUY` | Guyana | South America | `full` | 209,754 | 25.1 | 2,270 | 31 (Hot & Dry) | [Report](reports/guy/REPORT.md) |
| `HTI` | Haiti | North America | `full` | 27,115 | 24.5 | 1,286 | 31 (Hot & Dry) | [Report](reports/hti/REPORT.md) |
| `HMD` | Heard Island and McDonald Islands | Antarctica | `full` | 363 | -1.3 | 1,843 | 13 (Cool & Wet) | [Report](reports/hmd/REPORT.md) |
| `HND` | Honduras | North America | `full` | 112,325 | 23.2 | 1,838 | 33 (Hot & Wet) | [Report](reports/hnd/REPORT.md) |
| `HUN` | Hungary | Europe | `full` | 93,040 | 10.9 | 622 | 13 (Cool & Wet) | [Report](reports/hun/REPORT.md) |
| `ISL` | Iceland | Europe | `full` | 102,239 | 1.2 | 1,683 | 13 (Cool & Wet) | [Report](reports/isl/REPORT.md) |
| `IND` | India | Asia | `full` | 3,153,530 | 23.7 | 1,355 | 13 (Cool & Wet) | [Report](reports/ind/REPORT.md) |
| `IDN` | Indonesia | Asia | `full` | 1,895,670 | 24.8 | 3,233 | 13 (Cool & Wet) | [Report](reports/idn/REPORT.md) |
| `IRN` | Iran | Asia | `full` | 1,621,956 | 17.7 | 311 | 13 (Cool & Wet) | [Report](reports/irn/REPORT.md) |
| `IRQ` | Iraq | Asia | `full` | 436,473 | 22.6 | 230 | 21 (Moderate & Dry) | [Report](reports/irq/REPORT.md) |
| `IRL` | Ireland | Europe | `full` | 70,312 | 9.7 | 1,344 | 13 (Cool & Wet) | [Report](reports/irl/REPORT.md) |
| `IMN` | Isle of Man | Europe | `full` | 579 | 9.5 | 1,068 | 31 (Hot & Dry) | [Report](reports/imn/REPORT.md) |
| `ISR` | Israel | Asia | `full` | 22,158 | 19.7 | 348 | 13 (Cool & Wet) | [Report](reports/isr/REPORT.md) |
| `ITA` | Italy | Europe | `full` | 300,913 | 12.5 | 949 | 13 (Cool & Wet) | [Report](reports/ita/REPORT.md) |
| `JAM` | Jamaica | North America | `full` | 11,002 | 24.9 | 1,670 | 31 (Hot & Dry) | [Report](reports/jam/REPORT.md) |
| `JPN` | Japan | Asia | `full` | 373,580 | 11.5 | 2,088 | 11 (Cool & Dry) | [Report](reports/jpn/REPORT.md) |
| `JEY` | Jersey | Europe | `full` | 125 | 11.7 | 980 | 31 (Hot & Dry) | [Report](reports/jey/REPORT.md) |
| `JOR` | Jordan | Asia | `full` | 89,189 | 18.9 | 123 | 13 (Cool & Wet) | [Report](reports/jor/REPORT.md) |
| `KAZ` | Kazakhstan | Asia | `full` | 2,730,628 | 6.7 | 274 | 13 (Cool & Wet) | [Report](reports/kaz/REPORT.md) |
| `KEN` | Kenya | Africa | `full` | 586,067 | 25.1 | 678 | 13 (Cool & Wet) | [Report](reports/ken/REPORT.md) |
| `KIR` | Kiribati | Oceania | `full` | 1,011 | 26.9 | 1,760 | 32 (Hot & Moderate) | [Report](reports/kir/REPORT.md) |
| `XKO` | Kosovo | Europe | `full` | 10,837 | 10.0 | 869 | 13 (Cool & Wet) | [Report](reports/xko/REPORT.md) |
| `KWT` | Kuwait | Asia | `full` | 17,425 | 25.8 | 122 | 12 (Cool & Moderate) | [Report](reports/kwt/REPORT.md) |
| `KGZ` | Kyrgyzstan | Asia | `full` | 197,455 | 0.2 | 723 | 31 (Hot & Dry) | [Report](reports/kgz/REPORT.md) |
| `LAO` | Laos | Asia | `full` | 229,879 | 22.8 | 2,078 | 21 (Moderate & Dry) | [Report](reports/lao/REPORT.md) |
| `LVA` | Latvia | Europe | `full` | 64,714 | 6.4 | 729 | 33 (Hot & Wet) | [Report](reports/lva/REPORT.md) |
| `LBN` | Lebanon | Asia | `full` | 10,239 | 14.4 | 918 | 33 (Hot & Wet) | [Report](reports/lbn/REPORT.md) |
| `LSO` | Lesotho | Africa | `full` | 30,548 | 10.7 | 947 | 13 (Cool & Wet) | [Report](reports/lso/REPORT.md) |
| `LBR` | Liberia | Africa | `full` | 95,927 | 25.0 | 2,364 | 12 (Cool & Moderate) | [Report](reports/lbr/REPORT.md) |
| `LBY` | Libya | Africa | `full` | 1,616,061 | 22.0 | 30 | 13 (Cool & Wet) | [Report](reports/lby/REPORT.md) |
| `LIE` | Liechtenstein | Europe | `full` | 160 | 5.7 | 1,523 | 13 (Cool & Wet) | [Report](reports/lie/REPORT.md) |
| `LTU` | Lithuania | Europe | `full` | 65,019 | 6.9 | 712 | 13 (Cool & Wet) | [Report](reports/ltu/REPORT.md) |
| `LUX` | Luxembourg | Europe | `full` | 2,582 | 8.9 | 915 | 13 (Cool & Wet) | [Report](reports/lux/REPORT.md) |
| `MDG` | Madagascar | Africa | `full` | 591,798 | 22.4 | 1,636 | 13 (Cool & Wet) | [Report](reports/mdg/REPORT.md) |
| `MWI` | Malawi | Africa | `full` | 117,923 | 22.0 | 1,154 | 33 (Hot & Wet) | [Report](reports/mwi/REPORT.md) |
| `MYS` | Malaysia | Asia | `full` | 330,363 | 25.3 | 3,283 | 31 (Hot & Dry) | [Report](reports/mys/REPORT.md) |
| `MDV` | Maldives | Asia | `full` | 278 | 27.1 | 1,850 | 31 (Hot & Dry) | [Report](reports/mdv/REPORT.md) |
| `MLI` | Mali | Africa | `full` | 1,251,186 | 28.4 | 305 | 11 (Cool & Dry) | [Report](reports/mli/REPORT.md) |
| `MLT` | Malta | Europe | `full` | 323 | 18.7 | 567 | 31 (Hot & Dry) | [Report](reports/mlt/REPORT.md) |
| `MHL` | Marshall Islands | Oceania | `full` | 288 | 26.8 | 2,557 | 33 (Hot & Wet) | [Report](reports/mhl/REPORT.md) |
| `MTQ` | Martinique | North America | `full` | 1,118 | 25.3 | 2,293 | 31 (Hot & Dry) | [Report](reports/mtq/REPORT.md) |
| `MRT` | Mauritania | Africa | `full` | 1,041,197 | 27.3 | 92 | 33 (Hot & Wet) | [Report](reports/mrt/REPORT.md) |
| `MUS` | Mauritius | Africa | `full` | 2,037 | 22.9 | 1,714 | 31 (Hot & Dry) | [Report](reports/mus/REPORT.md) |
| `MYT` | Mayotte | Africa | `full` | 392 | 25.5 | 1,505 | 13 (Cool & Wet) | [Report](reports/myt/REPORT.md) |
| `MEX` | Mexico | North America | `full` | 1,953,636 | 20.5 | 833 | 33 (Hot & Wet) | [Report](reports/mex/REPORT.md) |
| `FSM` | Micronesia | Oceania | `full` | 761 | 26.6 | 4,542 | 31 (Hot & Dry) | [Report](reports/fsm/REPORT.md) |
| `MDA` | Moldova | Europe | `full` | 33,907 | 9.9 | 559 | 31 (Hot & Dry) | [Report](reports/mda/REPORT.md) |
| `MCO` | Monaco | Europe | `small` | 2.39 | 15.8 | 817 | 31 (Hot & Dry) | [Report](reports/mco/REPORT.md) |
| `MNG` | Mongolia | Asia | `full` | 1,566,284 | 1.1 | 232 | 31 (Hot & Dry) | [Report](reports/mng/REPORT.md) |
| `MNE` | Montenegro | Europe | `full` | 13,336 | 9.0 | 2,102 | 21 (Moderate & Dry) | [Report](reports/mne/REPORT.md) |
| `MSR` | Montserrat | North America | `full` | 101 | 25.1 | 1,334 | 31 (Hot & Dry) | [Report](reports/msr/REPORT.md) |
| `MAR` | Morocco | Africa | `full` | 680,881 | 20.0 | 198 | 13 (Cool & Wet) | [Report](reports/mar/REPORT.md) |
| `MOZ` | Mozambique | Africa | `full` | 787,872 | 23.7 | 993 | 13 (Cool & Wet) | [Report](reports/moz/REPORT.md) |
| `MMR` | Myanmar | Asia | `full` | 670,659 | 23.3 | 2,433 | 31 (Hot & Dry) | [Report](reports/mmr/REPORT.md) |
| `NAM` | Namibia | Africa | `full` | 824,084 | 21.2 | 279 | 33 (Hot & Wet) | [Report](reports/nam/REPORT.md) |
| `NRU` | Nauru | Oceania | `small` | 22 | 27.1 | 2,329 | 22 (Moderate & Moderate) | [Report](reports/nru/REPORT.md) |
| `NPL` | Nepal | Asia | `full` | 147,661 | 12.6 | 2,173 | 32 (Hot & Moderate) | [Report](reports/npl/REPORT.md) |
| `NLD` | Netherlands | Europe | `full` | 37,688 | 10.1 | 877 | 31 (Hot & Dry) | [Report](reports/nld/REPORT.md) |
| `NCL` | New Caledonia | Oceania | `full` | 18,916 | 22.1 | 1,819 | 31 (Hot & Dry) | [Report](reports/ncl/REPORT.md) |
| `NZL` | New Zealand | Oceania | `full` | 269,221 | 10.0 | 1,782 | 32 (Hot & Moderate) | [Report](reports/nzl/REPORT.md) |
| `NIC` | Nicaragua | North America | `full` | 128,196 | 25.2 | 2,314 | 31 (Hot & Dry) | [Report](reports/nic/REPORT.md) |
| `NER` | Niger | Africa | `full` | 1,183,681 | 27.1 | 129 | 11 (Cool & Dry) | [Report](reports/ner/REPORT.md) |
| `NGA` | Nigeria | Africa | `full` | 908,956 | 26.9 | 1,222 | 13 (Cool & Wet) | [Report](reports/nga/REPORT.md) |
| `NIU` | Niue | Oceania | `full` | 267 | 24.9 | 2,954 | 23 (Moderate & Wet) | [Report](reports/niu/REPORT.md) |
| `NFK` | Norfolk Island | Oceania | `small` | 41 | 19.3 | 1,280 | 31 (Hot & Dry) | [Report](reports/nfk/REPORT.md) |
| `PRK` | North Korea | Asia | `full` | 122,723 | 6.9 | 1,064 | 32 (Hot & Moderate) | [Report](reports/prk/REPORT.md) |
| `MKD` | North Macedonia | Europe | `full` | 24,910 | 10.8 | 744 | 31 (Hot & Dry) | [Report](reports/mkd/REPORT.md) |
| `ZNC` | Northern Cyprus | Asia | `full` | 3,314 | 19.9 | 455 | 31 (Hot & Dry) | [Report](reports/znc/REPORT.md) |
| `MNP` | Northern Mariana Islands | Oceania | `full` | 504 | 26.2 | 2,221 | 32 (Hot & Moderate) | [Report](reports/mnp/REPORT.md) |
| `NOR` | Norway | Europe | `full` | 325,502 | 2.0 | 1,615 | 11 (Cool & Dry) | [Report](reports/nor/REPORT.md) |
| `OMN` | Oman | Asia | `full` | 309,150 | 27.6 | 68 | 32 (Hot & Moderate) | [Report](reports/omn/REPORT.md) |
| `PAK` | Pakistan | Asia | `full` | 874,457 | 20.1 | 406 | 13 (Cool & Wet) | [Report](reports/pak/REPORT.md) |
| `PLW` | Palau | Oceania | `full` | 483 | 26.8 | 3,933 | 13 (Cool & Wet) | [Report](reports/plw/REPORT.md) |
| `PSE` | Palestine | Asia | `full` | 6,220 | 19.2 | 559 | 31 (Hot & Dry) | [Report](reports/pse/REPORT.md) |
| `PAN` | Panama | North America | `full` | 75,522 | 24.5 | 3,268 | 13 (Cool & Wet) | [Report](reports/pan/REPORT.md) |
| `PNG` | Papua New Guinea | Oceania | `full` | 464,220 | 23.2 | 3,299 | 31 (Hot & Dry) | [Report](reports/png/REPORT.md) |
| `XPI` | Paracel Islands | Asia | `full` | 19 | 26.4 | 1,505 | 31 (Hot & Dry) | [Report](reports/xpi/REPORT.md) |
| `PRY` | Paraguay | South America | `full` | 399,291 | 23.6 | 1,303 | 13 (Cool & Wet) | [Report](reports/pry/REPORT.md) |
| `PER` | Peru | South America | `full` | 1,292,666 | 18.5 | 1,888 | 33 (Hot & Wet) | [Report](reports/per/REPORT.md) |
| `PHL` | Philippines | Asia | `full` | 296,845 | 25.4 | 2,772 | 31 (Hot & Dry) | [Report](reports/phl/REPORT.md) |
| `PCN` | Pitcairn Islands | Oceania | `full` | 54 | 22.8 | 1,901 | 22 (Moderate & Moderate) | [Report](reports/pcn/REPORT.md) |
| `POL` | Poland | Europe | `full` | 312,417 | 8.3 | 648 | 21 (Moderate & Dry) | [Report](reports/pol/REPORT.md) |
| `PRT` | Portugal | Europe | `full` | 92,039 | 15.1 | 938 | 31 (Hot & Dry) | [Report](reports/prt/REPORT.md) |
| `PRI` | Puerto Rico | North America | `full` | 8,971 | 24.9 | 1,908 | 31 (Hot & Dry) | [Report](reports/pri/REPORT.md) |
| `QAT` | Qatar | Asia | `full` | 11,583 | 27.0 | 94 | 31 (Hot & Dry) | [Report](reports/qat/REPORT.md) |
| `COG` | Republic of the Congo | Africa | `full` | 341,743 | 24.4 | 1,715 | 13 (Cool & Wet) | [Report](reports/cog/REPORT.md) |
| `ROU` | Romania | Europe | `full` | 238,355 | 9.5 | 692 | 13 (Cool & Wet) | [Report](reports/rou/REPORT.md) |
| `RUS` | Russia | Europe | `full` | 16,958,878 | -4.0 | 609 | 11 (Cool & Dry) | [Report](reports/rus/REPORT.md) |
| `RWA` | Rwanda | Africa | `full` | 25,280 | 19.2 | 1,222 | 13 (Cool & Wet) | [Report](reports/rwa/REPORT.md) |
| `REU` | Réunion | Africa | `full` | 2,513 | 18.3 | 3,076 | 31 (Hot & Dry) | [Report](reports/reu/REPORT.md) |
| `SHN` | Saint Helena, Ascension and Tristan da Cunha | Africa | `full` | 417 | 17.3 | 1,991 | 13 (Cool & Wet) | [Report](reports/shn/REPORT.md) |
| `KNA` | Saint Kitts and Nevis | North America | `full` | 267 | 25.2 | 1,325 | 31 (Hot & Dry) | [Report](reports/kna/REPORT.md) |
| `LCA` | Saint Lucia | North America | `full` | 614 | 25.8 | 2,154 | 31 (Hot & Dry) | [Report](reports/lca/REPORT.md) |
| `SPM` | Saint Pierre and Miquelon | North America | `full` | 227 | 5.4 | 1,560 | 13 (Cool & Wet) | [Report](reports/spm/REPORT.md) |
| `VCT` | Saint Vincent and the Grenadines | North America | `full` | 398 | 24.9 | 2,154 | 31 (Hot & Dry) | [Report](reports/vct/REPORT.md) |
| `BLM` | Saint-Barthélemy | North America | `small` | 21 | 25.9 | 1,155 | 13 (Cool & Wet) | [Report](reports/blm/REPORT.md) |
| `MAF` | Saint-Martin | North America | `full` | 56 | 25.8 | 1,261 | 31 (Hot & Dry) | [Report](reports/maf/REPORT.md) |
| `WSM` | Samoa | Oceania | `full` | 2,853 | 24.3 | 4,076 | 31 (Hot & Dry) | [Report](reports/wsm/REPORT.md) |
| `SMR` | San Marino | Europe | `full` | 61 | 13.5 | 873 | 31 (Hot & Dry) | [Report](reports/smr/REPORT.md) |
| `SAU` | Saudi Arabia | Asia | `full` | 1,923,422 | 25.5 | 90 | 31 (Hot & Dry) | [Report](reports/sau/REPORT.md) |
| `SEN` | Senegal | Africa | `full` | 196,894 | 28.6 | 649 | 32 (Hot & Moderate) | [Report](reports/sen/REPORT.md) |
| `SRB` | Serbia | Europe | `full` | 78,232 | 10.8 | 758 | 13 (Cool & Wet) | [Report](reports/srb/REPORT.md) |
| `SYC` | Seychelles | Africa | `full` | 489 | 25.8 | 1,944 | 21 (Moderate & Dry) | [Report](reports/syc/REPORT.md) |
| `SLE` | Sierra Leone | Africa | `full` | 72,606 | 25.6 | 2,635 | 12 (Cool & Moderate) | [Report](reports/sle/REPORT.md) |
| `SGP` | Singapore | Asia | `full` | 696 | 26.8 | 2,428 | 31 (Hot & Dry) | [Report](reports/sgp/REPORT.md) |
| `SXM` | Sint Maarten | North America | `small` | 38 | 25.8 | 1,214 | 31 (Hot & Dry) | [Report](reports/sxm/REPORT.md) |
| `SVK` | Slovakia | Europe | `full` | 49,100 | 8.2 | 774 | 31 (Hot & Dry) | [Report](reports/svk/REPORT.md) |
| `SVN` | Slovenia | Europe | `full` | 19,956 | 9.4 | 1,536 | 31 (Hot & Dry) | [Report](reports/svn/REPORT.md) |
| `SLB` | Solomon Islands | Oceania | `full` | 28,597 | 25.4 | 3,784 | 13 (Cool & Wet) | [Report](reports/slb/REPORT.md) |
| `SOM` | Somalia | Africa | `full` | 633,531 | 26.4 | 323 | 11 (Cool & Dry) | [Report](reports/som/REPORT.md) |
| `ZAF` | South Africa | Africa | `full` | 1,219,787 | 17.7 | 497 | 13 (Cool & Wet) | [Report](reports/zaf/REPORT.md) |
| `SGS` | South Georgia and the South Sandwich Islands | Antarctica | `full` | 4,115 | -1.8 | 3,240 | 13 (Cool & Wet) | [Report](reports/sgs/REPORT.md) |
| `KOR` | South Korea | Asia | `full` | 100,574 | 12.1 | 1,458 | 13 (Cool & Wet) | [Report](reports/kor/REPORT.md) |
| `SSD` | South Sudan | Africa | `full` | 628,094 | 27.3 | 1,035 | 13 (Cool & Wet) | [Report](reports/ssd/REPORT.md) |
| `ESP` | Spain | Europe | `full` | 506,367 | 13.8 | 710 | 13 (Cool & Wet) | [Report](reports/esp/REPORT.md) |
| `XSP` | Spratly Islands | Asia | `small` | 1.47 | 27.1 | 2,288 | 31 (Hot & Dry) | [Report](reports/xsp/REPORT.md) |
| `LKA` | Sri Lanka | Asia | `full` | 65,850 | 26.5 | 1,714 | 13 (Cool & Wet) | [Report](reports/lka/REPORT.md) |
| `SDN` | Sudan | Africa | `full` | 1,872,242 | 26.8 | 219 | 11 (Cool & Dry) | [Report](reports/sdn/REPORT.md) |
| `SUR` | Suriname | South America | `full` | 146,427 | 25.8 | 2,109 | 21 (Moderate & Dry) | [Report](reports/sur/REPORT.md) |
| `SJM` | Svalbard and Jan Mayen | Europe | `full` | 60,408 | -8.9 | 638 | 33 (Hot & Wet) | [Report](reports/sjm/REPORT.md) |
| `SWE` | Sweden | Europe | `full` | 451,394 | 3.4 | 836 | 31 (Hot & Dry) | [Report](reports/swe/REPORT.md) |
| `CHE` | Switzerland | Europe | `full` | 41,235 | 4.9 | 1,634 | 31 (Hot & Dry) | [Report](reports/che/REPORT.md) |
| `SYR` | Syria | Asia | `full` | 186,925 | 18.4 | 283 | 13 (Cool & Wet) | [Report](reports/syr/REPORT.md) |
| `STP` | São Tomé and Príncipe | Africa | `full` | 1,002 | 24.5 | 1,528 | 13 (Cool & Wet) | [Report](reports/stp/REPORT.md) |
| `TWN` | Taiwan | Asia | `full` | 36,420 | 19.6 | 3,098 | 31 (Hot & Dry) | [Report](reports/twn/REPORT.md) |
| `TJK` | Tajikistan | Asia | `full` | 142,114 | -0.2 | 644 | 23 (Moderate & Wet) | [Report](reports/tjk/REPORT.md) |
| `TZA` | Tanzania | Africa | `full` | 940,594 | 22.5 | 988 | 13 (Cool & Wet) | [Report](reports/tza/REPORT.md) |
| `THA` | Thailand | Asia | `full` | 514,307 | 26.2 | 1,654 | 31 (Hot & Dry) | [Report](reports/tha/REPORT.md) |
| `TLS` | Timor-Leste | Asia | `full` | 14,915 | 23.9 | 1,366 | 31 (Hot & Dry) | [Report](reports/tls/REPORT.md) |
| `TGO` | Togo | Africa | `full` | 56,907 | 26.7 | 1,220 | 13 (Cool & Wet) | [Report](reports/tgo/REPORT.md) |
| `TKL` | Tokelau | Oceania | `full` | 15 | 27.1 | 3,331 | 31 (Hot & Dry) | [Report](reports/tkl/REPORT.md) |
| `TON` | Tonga | Oceania | `full` | 762 | 24.4 | 2,281 | 33 (Hot & Wet) | [Report](reports/ton/REPORT.md) |
| `TTO` | Trinidad and Tobago | North America | `full` | 5,160 | 25.8 | 2,087 | 31 (Hot & Dry) | [Report](reports/tto/REPORT.md) |
| `TUN` | Tunisia | Africa | `full` | 154,881 | 20.0 | 237 | 13 (Cool & Wet) | [Report](reports/tun/REPORT.md) |
| `TKM` | Turkmenistan | Asia | `full` | 489,620 | 16.3 | 161 | 33 (Hot & Wet) | [Report](reports/tkm/REPORT.md) |
| `TCA` | Turks and Caicos Islands | North America | `full` | 991 | 25.8 | 1,142 | 31 (Hot & Dry) | [Report](reports/tca/REPORT.md) |
| `TUV` | Tuvalu | Oceania | `full` | 40 | 27.2 | 3,213 | 22 (Moderate & Moderate) | [Report](reports/tuv/REPORT.md) |
| `TUR` | Türkiye | Asia | `full` | 780,909 | 11.1 | 740 | 21 (Moderate & Dry) | [Report](reports/tur/REPORT.md) |
| `UGA` | Uganda | Africa | `full` | 241,402 | 22.8 | 1,309 | 23 (Moderate & Wet) | [Report](reports/uga/REPORT.md) |
| `UKR` | Ukraine | Europe | `full` | 601,460 | 8.6 | 607 | 31 (Hot & Dry) | [Report](reports/ukr/REPORT.md) |
| `ARE` | United Arab Emirates | Asia | `full` | 71,143 | 27.5 | 78 | 23 (Moderate & Wet) | [Report](reports/are/REPORT.md) |
| `GBR` | United Kingdom | Europe | `full` | 245,863 | 9.1 | 1,212 | 31 (Hot & Dry) | [Report](reports/gbr/REPORT.md) |
| `USA` | United States | North America | `full` | 9,334,195 | 9.3 | 877 | 33 (Hot & Wet) | [Report](reports/usa/REPORT.md) |
| `UMI` | United States Minor Outlying Islands | Oceania | `small` | 47 | 24.9 | 1,815 | 21 (Moderate & Dry) | [Report](reports/umi/REPORT.md) |
| `URY` | Uruguay | South America | `full` | 177,612 | 17.4 | 1,301 | 11 (Cool & Dry) | [Report](reports/ury/REPORT.md) |
| `UZB` | Uzbekistan | Asia | `full` | 447,557 | 13.1 | 228 | 21 (Moderate & Dry) | [Report](reports/uzb/REPORT.md) |
| `VUT` | Vanuatu | Oceania | `full` | 12,322 | 24.1 | 2,683 | 31 (Hot & Dry) | [Report](reports/vut/REPORT.md) |
| `VAT` | Vatican City | Europe | `microstate` | 0.56 | 16.0 | 788 | 31 (Hot & Dry) | [Report](reports/vat/REPORT.md) |
| `VEN` | Venezuela | South America | `full` | 912,569 | 25.2 | 2,154 | 13 (Cool & Wet) | [Report](reports/ven/REPORT.md) |
| `VNM` | Vietnam | Asia | `full` | 329,531 | 23.7 | 2,125 | 22 (Moderate & Moderate) | [Report](reports/vnm/REPORT.md) |
| `VIR` | Virgin Islands, U.S. | North America | `full` | 362 | 25.9 | 1,199 | 31 (Hot & Dry) | [Report](reports/vir/REPORT.md) |
| `WLF` | Wallis and Futuna | Oceania | `full` | 156 | 26.3 | 4,602 | 31 (Hot & Dry) | [Report](reports/wlf/REPORT.md) |
| `YEM` | Yemen | Asia | `full` | 452,200 | 25.4 | 156 | 13 (Cool & Wet) | [Report](reports/yem/REPORT.md) |
| `ZMB` | Zambia | Africa | `full` | 751,162 | 21.9 | 1,018 | 13 (Cool & Wet) | [Report](reports/zmb/REPORT.md) |
| `ZWE` | Zimbabwe | Africa | `full` | 390,038 | 21.3 | 682 | 13 (Cool & Wet) | [Report](reports/zwe/REPORT.md) |
| `ALA` | Åland | Europe | `full` | 1,488 | 6.2 | 589 | 13 (Cool & Wet) | [Report](reports/ala/REPORT.md) |

## US Regions & Featured States (9)

| Code | Region / State | Area (km²) | Mean BIO1 (°C) | Mean BIO12 (mm/yr) | Dominant Class | Report |
| :--- | :--- | ---: | ---: | ---: | :--- | :--- |
| `US-AK` | Alaska | 1,511,420 | -4.0 | 1,123 | 33 (Hot & Wet) | [Report](reports/us-ak/REPORT.md) |
| `US-CA` | California | 409,636 | 14.6 | 634 | 31 (Hot & Dry) | [Report](reports/us-ca/REPORT.md) |
| `US-FL` | Florida | 147,687 | 21.5 | 1,434 | 13 (Cool & Wet) | [Report](reports/us-fl/REPORT.md) |
| `US-HI` | Hawaii | 16,731 | 18.8 | 1,968 | 31 (Hot & Dry) | [Report](reports/us-hi/REPORT.md) |
| `US-MN` | Minnesota | 218,456 | 5.6 | 742 | 33 (Hot & Wet) | [Report](reports/us-mn/REPORT.md) |
| `US-NY` | New York | 126,337 | 7.9 | 1,225 | 13 (Cool & Wet) | [Report](reports/us-ny/REPORT.md) |
| `US-TX` | Texas | 686,285 | 18.7 | 756 | 11 (Cool & Dry) | [Report](reports/us-tx/REPORT.md) |
| `US-CONUS` | United States (Lower 48) | 7,806,044 | 11.8 | 827 | 33 (Hot & Wet) | [Report](reports/us-conus/REPORT.md) |
| `US-WI` | Wisconsin | 145,276 | 7.1 | 869 | 33 (Hot & Wet) | [Report](reports/us-wi/REPORT.md) |
