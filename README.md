# Parking Sessions SQL Analysis

A small end-to-end SQL analysis project in Jupyter, built to practice **CTEs** and **window functions** on a realistic business dataset: digital parking sessions (inspired by the parking-payments domain).

> **The data is fully synthetic** — generated in code with a fixed seed (`generate_data.py`, seed=42). It does not come from any real company, and the findings demonstrate method, not a real market.

## Business questions

1. How does monthly revenue change month over month?
2. Which cities lead in each month?
3. How often does a user come back to park?
4. Who are the heaviest users, and how concentrated is revenue?
5. What is the channel mix (app / web / call center) each month?
6. Do new users return for a second session within 30 days?

## SQL techniques used

- **CTEs** (`WITH ... AS`) to break each query into readable, testable steps
- **`LAG()`** for month-over-month change and time between a user's sessions
- **`RANK()` / `ROW_NUMBER()` with `PARTITION BY`** for top-3 cities per month and each user's first/second session
- **Running total** with `SUM(...) OVER (ORDER BY day)`
- **Share of group** with `SUM(n) OVER (PARTITION BY month)` for channel percentages
- A retention-style self-join (first vs. second session) with `LEFT JOIN` so non-returning users stay in the denominator

## Data model

Two tables in SQLite (in-memory in the notebook):

- `users(user_id, city, joined_at)` — 300 users
- `parking_sessions(session_id, user_id, city, started_at, duration_min, amount_ils, channel)` — 5,783 sessions, Sep–Nov 2026, five Israeli cities, amounts in ILS

## How to run

```bash
pip install pandas matplotlib jupyter
jupyter notebook parking_sql_analysis.ipynb
```

The notebook imports `generate_data.py` to build the dataset deterministically, so every run reproduces the same numbers. Running `python generate_data.py` also writes a standalone `parking.db` if you want to query it with any SQLite tool.

## Key findings (synthetic data)

- 5,783 sessions by 300 users; total revenue ₪116,600; average ₪20.2 per session, average duration 109 minutes.
- Monthly revenue is fairly stable: Sep ₪37,693 → Oct ₪40,377 (+₪2,684) → Nov ₪38,530 (−₪1,847), driven mostly by session count.
- No dominant city: Haifa leads revenue (₪24,716), Petah Tikva leads sessions (1,228); all five cities sit between ₪21,612 and ₪24,716.
- The app is the main channel: 59.0% of sessions (3,410), vs. 20.6% web and 20.5% call center.
- Users return quickly: 4.1 days on average between sessions; 94.0% of users (282/300) had a second session within 30 days (average 7.3 days); only 4 users parked once.
- Revenue is not top-heavy: the top 10 users contribute 7.6% of revenue, the top 30 contribute 20.5%.

## Limitations

The data is synthetic and uniform — no seasonality, no per-city pricing, no real churn. With real data I would additionally check peak hours, channel-mix drift over time, and whether fast second sessions predict long-term retention.
