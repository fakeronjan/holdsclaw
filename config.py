"""The only file that differs between the KENYON (men) and HOLDSCLAW (women) repos."""
MODEL = 'HOLDSCLAW'
G = 'women'
ESPN = 'womens-college-basketball'
PAGE = 'ncaaw'
WINDOW, PRIOR_W, CAP = 300, 0.15, 45.0   # tuned 12/6/2026 (ncaab-research/engine/tune_women_r2.csv)
# Short-season tags (copy pending Ronjan's approval)
DISRUPTED = {
    '2020': {'tag': 'COVID', 'category': 'covid',
             'note': 'The 2019-20 season ended on March 12, 2020, when the NCAA tournament was cancelled'},
    '2021': {'tag': 'COVID', 'category': 'covid',
             'note': 'The 2020-21 season started late (November 25) with shorter schedules, and the whole NCAA tournament was played in the San Antonio area'},
}
D1_ONLY_RECORDS_THROUGH = None

# NCAA finals before the data window (season, champion, runner-up), so 👑 / 🥈 counts are all-time
# like DUNCAN's (cumulative through each season). NCAA tournaments only (1982 on), not the AIAW.
PRE_FINALS = [
    (1982, 'louisiana-tech', 'cheyney'), (1983, 'southern-california', 'louisiana-tech'),
    (1984, 'southern-california', 'tennessee'), (1985, 'old-dominion', 'georgia'), (1986, 'texas', 'southern-california'),
    (1987, 'tennessee', 'louisiana-tech'), (1988, 'louisiana-tech', 'auburn'), (1989, 'tennessee', 'auburn'),
    (1990, 'stanford', 'auburn'), (1991, 'tennessee', 'virginia'), (1992, 'stanford', 'western-kentucky'),
    (1993, 'texas-tech', 'ohio-state'),
]
GOAT_CHAMPS = 30   # GOAT "end of playoffs, champions only": a round top N like every fleet site
