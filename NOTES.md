# What I checked, and what the agent got wrong

DRAFT written from this session's work. Rewrite it in your own words before handing in.

## What the agent got wrong
Nothing in the final code was wrong when I checked it, but there were three near-misses the tests
alone would not have shown:
- Fixing the wear formula (`//` to `/`) is not enough for the missing-reading test. The code also
  treated a missing `last_service_km` as 0, so a car at 92,000 km would still read as 600% worn.
  Two separate bugs were behind three failing tests.
- A missing reading is not the same as a reading of 0. VOS-4471 and VOS-1902 really have
  `last_service_km = 0`, so the check has to be "is it missing", not "is it falsy".
- Fixing `//` in the report is not enough either: the report printed the average with `%d`, which
  would still show 59.67 as 59. The quietly wrong number was in fleet_utils.py: `MILES_PER_KM = 1.609`
  is kilometres per mile, so 100 km showed as 160.9 miles instead of 62.1. No test covers it.

## What I checked before I accepted its work
- Ran pytest before the fix (3 failed) and after (4 passed, including the new missing-reading test).
- Ran verify.py: the 15000 km interval and 80% threshold are unchanged in the code and in settings.cfg.
- Ran print_report on fleet_sample.json and checked the numbers by hand: 3 cars due, average wear
  109.2% over the 4 cars that have a reading, VOS-7788 not flagged.
- Checked that a config value containing "=" is no longer cut off.

## What the data actually said
Total mileage and age do not predict breakdowns: both have a correlation of about 0.00 with
`broke_down`, and the averages are almost identical (53,448 vs 53,302 km, 5.9 vs 5.9 years).
What does matter is `km_since_service` (correlation 0.40), then `avg_daily_km` (0.25) and
`load_factor` (0.22). The last two move together (0.88), so analyze.py uses `km_since_service`
and `avg_daily_km`. Of the 30 highest-risk cars, 60% broke down, against 22% for the whole fleet.
With only 120 cars and 26 breakdowns this is a ranking aid, not a proven model.
