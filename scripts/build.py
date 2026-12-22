"""Build the peak bloom date of Washington DC's Tidal Basin Yoshino cherry trees for every spring since 1921.

1921-2024: National Park Service (NPS) dates in EPA's cherry blossom indicator file (June 2024 edition, the last), read
from archive/ because EPA has taken the indicator page down. 2004 onwards: the table on the NPS Bloom Watch page, which
gains each new spring. The two must agree wherever they overlap. Years NPS later drops from its page are kept.

Writes data/peak-bloom.csv, data/bloom-stages.csv, data/festival-dates.csv. Standard library only.
Run: python3 scripts/build.py
"""
import csv
import html
import re
import urllib.request
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EPA = ROOT / "archive" / "epa-cherry-blossoms_fig-1_2024-06.csv"
NPS = "https://www.nps.gov/subjects/cherryblossom/bloom-watch.htm"
STAGES = ["Green Buds", "Florets Visible", "Extension of Florets", "Peduncle Elongation", "Puffy White", "Peak Bloom"]
STAGE_COLS = ["green_buds_date", "florets_visible_date", "florets_extended_date", "peduncle_elongation_date",
              "puffy_white_date", "peak_bloom_date"]
NOTES = {2017: "Late frost on 14-16 March killed about half of the blossoms; date is for the surviving blossoms"}


def us_date(s, year):
    # Month and day only: EPA's file writes the 1920s bloom dates with 2020s years (1921 as 3/20/2021)
    month, day, _ = map(int, s.split("/"))
    return date(int(year), month, day)


def read_epa():
    with open(EPA, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    pick = lambda kind, name: [r[2:] for r in rows if r[:2] == [kind, name]]
    years = pick("x-axis", "Year")[0]
    peak = {int(y): us_date(d, y) for y, d in zip(years, pick("Data - date", "Yoshino cherry tree peak bloom date")[0]) if d}
    doy = {int(y): int(d) for y, d in zip(years, pick("Data", "Yoshino cherry tree peak bloom date")[0]) if d}
    assert sorted(peak) == list(range(1921, 2025)), "EPA years"
    assert all(d.timetuple().tm_yday == doy[y] for y, d in peak.items()), "EPA dates and days of year differ"
    starts = pick("Data - date", "Cherry blossom festival start date")[0]
    ends = pick("Data - date", "Cherry blossom festival duration")[0]
    festival = [(int(y), us_date(a, y), us_date(b, y)) for y, a, b in zip(years, starts, ends) if a]
    assert len(festival) == 86 and festival[0][0] == 1934 and all(a < b for y, a, b in festival), "festival"
    return peak, festival


def read_nps():
    req = urllib.request.Request(NPS, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    page = urllib.request.urlopen(req, timeout=120).read().decode("utf-8")
    assert re.search(r"70%", page), "NPS definition of peak bloom not found"
    out, header = {}, None
    for tr in re.findall(r"(?s)<tr[^>]*>(.*?)</tr>", page):
        cells = [" ".join(html.unescape(re.sub(r"<[^>]+>", " ", c)).split())
                 for c in re.findall(r"(?s)<t[dh][^>]*>(.*?)</t[dh]>", tr)]
        if cells and cells[0] == "Year":
            header = cells[1:]
        elif cells and re.fullmatch(r"\d{4}", cells[0]):
            assert header == STAGES and len(cells) == 7, (header, cells)
            y, dates = int(cells[0]), []
            for c in cells[1:]:
                # Only a plain "Mar 26" that has already happened counts: blanks, forecasts and ranges are left out
                m = re.fullmatch(r"([A-Z][a-z]{2})[a-z]*\.? (\d{1,2})\*?", c)
                d = datetime.strptime(f"{m[1]} {m[2]} {y}", "%b %d %Y").date() if m else None
                assert m or y == date.today().year, f"unreadable date {c!r} in {y}"
                dates.append(d if d and d <= date.today() else None)
            known = [d for d in dates if d]
            assert known == sorted(known), f"stages out of order in {y}"
            assert y not in out, f"{y} twice"
            out[y] = dates
    assert len(out) >= 20, f"only {len(out)} years on the NPS page"
    return out


def published(name):
    path = ROOT / "data" / name
    if not path.exists():
        return {}
    with open(path, newline="") as f:
        return {int(r["year"]): r for r in csv.DictReader(f)}


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(["" if v is None else v for v in r] for r in rows)


def main():
    peak, festival = read_epa()
    stages = {y: [date.fromisoformat(r[c]) if r[c] else None for c in STAGE_COLS]
              for y, r in published("bloom-stages.csv").items()}
    stages.update(read_nps())
    for y, dates in stages.items():
        if y in peak:
            assert dates[-1] == peak[y], f"{y}: NPS page says {dates[-1]}, EPA file says {peak[y]}"
        elif dates[-1]:
            peak[y] = dates[-1]
    years = sorted(peak)
    assert years == list(range(1921, years[-1] + 1)), "gap in the years"
    assert all(date(y, 3, 1) <= d <= date(y, 5, 5) for y, d in peak.items()), "peak outside spring"
    today = date.today()
    due = today.year if today >= date(today.year, 5, 1) else today.year - 1
    assert years[-1] >= due, f"no {due} peak bloom date on {NPS}: check the page by hand"

    write("peak-bloom.csv", ["year", "peak_bloom_date", "day_of_year", "note"],
          [(y, peak[y], peak[y].timetuple().tm_yday, NOTES.get(y)) for y in years])
    write("bloom-stages.csv", ["year", *STAGE_COLS, "days_green_buds_to_peak"],
          [(y, *d, (d[-1] - d[0]).days if d[0] and d[-1] else None) for y, d in sorted(stages.items())])
    write("festival-dates.csv", ["year", "start_date", "end_date", "days"],
          [(y, a, b, (b - a).days + 1) for y, a, b in festival])
    print(f"{len(years)} springs {years[0]}-{years[-1]}, {len(stages)} with bud stages, {len(festival)} festivals")


if __name__ == "__main__":
    main()
