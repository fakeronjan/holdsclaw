"""The only file that differs between the KENYON (men) and HOLDSCLAW (women) repos."""
MODEL = 'HOLDSCLAW'
G = 'women'
ESPN = 'womens-college-basketball'
PAGE = 'ncaaw'
WINDOW, PRIOR_W, CAP = 300, 0.15, 45.0   # tuned 12/6/2026 (ncaab-research/engine/tune_women_r2.csv)
