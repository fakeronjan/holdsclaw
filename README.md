# HOLDSCLAW

fakeronjan WLS ratings for NCAA Division I women's basketball, every season since 1994. The site is [fakeronjan.com/ncaaw](https://fakeronjan.com/ncaaw/); this repo builds the data behind it (`docs/data/`).

Daily (GitHub Actions): `fetch.py` (current season from ESPN) -> `ratings.py` (ratings after every game day) -> `generate_data.py` (site JSON). Past seasons (`data/games_hist.csv.gz`, `data/teams_hist.csv`) come from Sports Reference and SportsDataverse, merged and checked in the ncaab-research workspace.

`data/games_hist.csv.gz` fixes (2026-12-10): postseason games inside the NCAA tournament bracket that the sources tagged as generic postseason (`POST`) are tagged `NCAA`, so every season's champion and runner-up come out right (the whole 2001 tournament and the 2003-2006 finals).
