import sys, pandas as pd
d = sys.argv[1]
df = pd.read_csv(f'{d}/ED_Site3_ThermistorRecords_2017.csv')
df.columns = ['date', 'time'] + list(df.columns[2:])
df['t'] = pd.to_datetime(df['date'] + ' ' + df['time'], format='%d/%m/%Y %H:%M:%S')
df = df.set_index('t').drop(columns=['date', 'time']).apply(pd.to_numeric, errors='coerce')
for c in df.columns:
    s = df[c].dropna()
    late = s[s.index > s.index.max() - pd.Timedelta(days=7)]
    rm = late.rolling('1h').mean()
    n = rm[(rm.index.hour >= 20) | (rm.index.hour < 4)]
    print(c, round(n.min(), 3))
