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
