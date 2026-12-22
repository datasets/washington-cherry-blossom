# Provenance

All files fetched 23 December 2026 with User-Agent `DataHub (+https://datahub.io)`.

| File | URL | sha256 |
|---|---|---|
| `epa-cherry-blossoms_fig-1_2024-06.csv` | https://www.epa.gov/system/files/other-files/2022-07/cherry-blossoms_fig-1.csv | `ef55c7b822833aefafb76acbe814582d65f3bb01391678fcf9be0c0bc0c01f85` |
| `nps-bloom-watch_2026-12-23.html` | https://www.nps.gov/subjects/cherryblossom/bloom-watch.htm | `f32353eaf442f10d7b366aa57336e0046ee56ced32575b1a641a4b1013a1477e` |

- The EPA file is the June 2024 edition (1921-2024), although its address says 2022-07. The build reads it from this folder because EPA has taken the indicator page down; it survives at https://19january2025snapshot.epa.gov/climate-indicators/cherry-blossoms/index.html.
- In its "Data - date" row EPA's file writes the 1920s bloom dates with the wrong century (1921 appears as 3/20/2021). The build takes month and day from it, the year from the year row, and checks the result against EPA's day-of-year row.
- EPA technical documentation (method, sources, trend): https://www.epa.gov/system/files/documents/2024-05/cherry-blossoms_documentation.pdf
- Checks made on 23 December 2026: EPA's April 2021 edition (https://www.epa.gov/sites/default/files/2021-04/cherry-blossoms_fig-1.csv) has the same 101 dates for 1921-2021; the NPS table has the same dates as EPA for 2004-2024; George Mason University's competition file (https://github.com/GMU-CherryBlossomCompetition/peak-bloom-prediction) has the same 106 dates for 1921-2026. The GMU file is a cross-check only, not a source.

## Terms

- NPS (https://www.nps.gov/aboutus/disclaimer.htm): "material created by the National Park Service and presented on this website, unless otherwise indicated, is generally considered in the public domain. It may be distributed or copied as permitted by applicable law." NPS says acknowledgement as the source is appreciated.
- EPA file: a work of a US federal agency, holding NPS dates and festival dates from NPS and the festival's organisers. EPA's general disclaimer (https://www.epa.gov/web-policies-and-procedures/epa-disclaimers) says its documents "may be freely distributed and used for non-commercial, scientific and educational purposes" and that commercial use of some documents may be protected by copyright; the file carries no copyright notice.
- robots.txt on both sites allows these addresses.
