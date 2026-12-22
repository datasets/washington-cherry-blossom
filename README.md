Washington's cherry trees have reached peak bloom in March seven springs in a row, from 2020 to 2026, the longest run since records began in 1921. This dataset has the peak bloom date of the Yoshino cherry trees around the Tidal Basin for every spring from 1921 to 2026: the day when 70 percent of the blossoms were open, as recorded by the National Park Service.

## What stands out

- **Peak bloom now comes six days earlier**: around 29 March on average in 1997-2026, against 4 April in 1921-1950. No other 30-year stretch averages as early.
- **The earliest peak was 15 March 1990 and the latest 18 April 1958**, almost five weeks apart. The peaks of 2000 and 2024, both on 17 March, tie for second earliest.
- **Nine of the last ten springs came earlier than the long-run average** of 3 April. The exception was 2018, when the peak came on 5 April.
- **The festival used to miss the peak often**: the peak fell outside the festival dates in 36 of 56 years up to 1994, but in only 5 of 30 since, now that the festival runs for two weeks or more. In 1958 the festival ended on 30 March, 19 days before the trees peaked.

## Data

- `data/peak-bloom.csv`: one row per spring since 1921, with the date, the day of the year and a note.
- `data/bloom-stages.csv`: the dates of five bud stages before peak bloom, since 2004, and the days from green buds to peak (15 in 2026, 39 in 2018).
- `data/festival-dates.csv`: first and last day of the National Cherry Blossom Festival, 1934 to 2024.

## Caveats

- Our averages use calendar dates, so 17 March counts the same in every year. `day_of_year` runs a day higher after February in leap years.
- The change has not been steady. The 30-year average drifted later until 1985, to 6 April, before moving earlier. A straight line fitted by the US Environmental Protection Agency (EPA) to 1921-2024 gives a shift of about eight days.
- These dates alone do not say why. EPA says ["winter and early spring temperatures are believed to play a key role"](https://www.epa.gov/system/files/documents/2024-05/cherry-blossoms_documentation.pdf), without naming a single main cause.
- The 2020 festival dates are the planned ones. Live events were cancelled because of Covid-19 and the festival [went online](https://nationalcherryblossomfestival.org/wp-content/uploads/2020/09/NCBF_AnnualReview_2020_R01_Spreads-1.pdf).
- In 2017 a frost on 14-16 March killed about half of the blossoms. That year's date is for the ones that survived.

## Source and licence

National Park Service, [Bloom Watch](https://www.nps.gov/subjects/cherryblossom/bloom-watch.htm), for 2004 onwards. Earlier peak dates and the festival dates come from [EPA's cherry blossom indicator file](https://www.epa.gov/system/files/other-files/2022-07/cherry-blossoms_fig-1.csv) (June 2024), which holds National Park Service records; the two sources agree on every year they share. The Park Service says its material is generally [in the public domain](https://www.nps.gov/aboutus/disclaimer.htm) and appreciates credit.

For a much longer record, see [Kyoto's cherry blossom dates since 812](https://datahub.io/core/kyoto-cherry-blossom).

## Upkeep

Updated annually. A job reads the Bloom Watch page every Monday from March to May and adds the new peak date and bud stages once they are posted. If there is no date by 1 May, or the page's table changes shape, the job fails so that someone looks. Festival dates stop at 2024, because EPA's file does and its indicator page has been taken down.
