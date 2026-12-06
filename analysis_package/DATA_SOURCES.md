# Official data sources

All endpoints below are public and were accessed in November–December 2025
(as recorded in the original analysis workspace). Access dates are stated in
the manuscript's Data availability statement.

| Source | Official endpoint | Used for |
|---|---|---|
| IARC GLOBOCAN 2024 | https://canapi.iarc.who.int/api/globocan/v3/2024/ | Age-standardized incidence (ASIR) by country, cancer and HDI group |
| IARC Causes of Cancer – infections | https://gco.iarc.who.int/causes/infections/home | Population-attributable fractions for infectious agents |
| IHME GBD 2023 | https://ghdx.healthdata.org/gbd-results-tool | Asbestos summary exposure value (SEV) |
| WHO Global Health Observatory | https://ghoapi.azureedge.net/api/ | HIV prevalence, smoking, obesity, diabetes, physical inactivity, HPV vaccination |
| UN Comtrade | https://comtradeapi.un.org/public/v1/preview/C/A/HS | Asbestos net imports (HS 2524), alternative exposure indicator |
| World Bank | https://api.worldbank.org/v2/country?format=json&per_page=300 | Country list and ISO3 mapping |
| NASA GIBS / CERES | https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/1.0.0/WMTSCapabilities.xml | Monthly surface UV index, raster extraction |

The `fetch_*.py` scripts record the exact API query parameters used. Raw
downloads are retained in this repository so that the analysis can be
reproduced without re-querying the APIs.
