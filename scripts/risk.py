from records import csv_bytes,summary,pick
def build(rows):
    scenarios=[]
    for k in ['base','extra_25c','stress','severe','10MW','5MW']:
        data=summary(rows,k)
        scenarios.append(dict(scenario=k,**pick(data,'first last days net annual_net research_sharpe cash_drawdown worst_day')))
    return {'data/risk/stress.csv':csv_bytes(scenarios),
        'data/risk/stress_daily.csv':csv_bytes([pick(r,'date base stress severe') for r in rows]),
        'data/risk/execution_daily.csv':csv_bytes([pick(r,'date base extra_25c 10MW 5MW') for r in rows])}

