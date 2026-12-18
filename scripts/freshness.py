from verify import rows,validate,dt,ZoneInfo
validate()
assert dt.date.fromisoformat(rows('daily')[-1]['date'])>=dt.datetime.now(ZoneInfo('America/New_York')).date()
