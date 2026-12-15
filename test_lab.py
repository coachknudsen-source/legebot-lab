import numpy as np, pandas as pd, lab
ok = lambda b, m: print(('ok - ' if b else 'FEJL: ') + m)
df = lab.syntetisk('BTC', n=60000)
F = lab.forbered(df)
p = dict(lb=20, stopATR=0.5, tp1R=2.0, volF=1.2, limitATR=0.25)
pd_ = dict(N=20, M=10, stopATR=2.0)
alle = []
for setup in (0, 1, 2, 3):
    ind, ud, pnl, d = lab.simuler(F, setup, pd_ if setup == 3 else p)
    alle.append((setup, ind, ud, pnl))
    print(f"  setup {setup}: {len(ind)} handler, netto {pnl.sum():+.4f}, mindste {pnl.min() if len(pnl) else 0:+.4f}, største {pnl.max() if len(pnl) else 0:+.4f}")
# 1) ingen snyd med fremtiden: afkort data – handler der er lukket før snittet skal være identiske
cut = 40000
F2 = lab.forbered(df.iloc[:cut].copy())
for setup, ind, ud, pnl in alle:
    i2, u2, p2, _ = lab.simuler(F2, setup, pd_ if setup == 3 else p)
    a = [(x, y, round(z, 10)) for x, y, z in zip(ind, ud, pnl) if y < cut - 700]
    b = [(x, y, round(z, 10)) for x, y, z in zip(i2, u2, p2) if y < cut - 700]
    ok(a == b, f'setup {setup}: samme handler når fremtiden fjernes ({len(a)} handler)')
# 2) permutation bevarer fordelingen
rng = np.random.default_rng(1)
P = lab.permuter(df, rng)
rc = np.sort(np.log(df.c / df.o).values); rc2 = np.sort(np.log(P.c / P.o).values)
ok(np.allclose(rc[1:], rc2[1:], atol=1e-9) and abs(np.log(P.c.iloc[-1] / df.c.iloc[-1])) < 1e-6, 'permutation bevarer fordeling og slutkurs')
ok(not np.allclose(P.c.values[:5000], df.c.values[:5000]), 'permutation ændrer rækkefølgen')
ok((P.h >= P[['o', 'c']].max(axis=1) - 1e-9).all() and (P.l <= P[['o', 'c']].min(axis=1) + 1e-9).all(), 'blandede lys er gyldige (høj ≥ åbn/luk ≥ lav)')
# delvis permutation: kun i vinduet
Q = lab.permuter(df, rng, 10000, 20000)
ok(np.allclose(Q.c.values[:10000], df.c.values[:10000]), 'delvis permutation rører ikke data før vinduet')
# 3) risiko: et tab er højst ca. 1 % (+ gebyrer og gap)
tab = np.concatenate([x[3][x[3] < 0] for x in alle])
ok(len(tab) == 0 or tab.min() > -0.02, f'største tab pr. handel {tab.min() if len(tab) else 0:+.4f} (ca. −1 % risiko)')
# 4) regime bruger kun afsluttede timelys
reg_full = F['reg'][:cut - 100]; reg_cut = F2['reg'][:cut - 100]
ok((reg_full == reg_cut).all(), 'regimet ændrer sig ikke, når fremtiden fjernes')
# 5) limit-ordrer: indgang til maker-gebyr, og en ordre der ikke fyldes, giver ingen handel
lab.VENT = 0
i0, _, p0, _ = lab.simuler(F, 0, p)
ok(len(i0) == 0, 'ventetid 0 lys: ingen limit-ordre fyldes')
lab.VENT = 2
# 6) BTC-filter: med BTC i bearish regime åbner pullback-køb (kun lange) intet
F3 = dict(F); F3['btcreg'] = np.full(len(F['t']), 2, np.int8)
n0 = len(lab.simuler(F3, 0, dict(p, btcF=0))[0]); n1 = len(lab.simuler(F3, 0, dict(p, btcF=1))[0])
ok(n0 > 0 and n1 == 0, f'BTC-filter stopper køb, når BTC er bearish ({n0} → {n1})')
D3 = dict(F['dag']); D3['btc'] = np.full(len(D3['c']), 1, np.int8); F4 = dict(F); F4['dag'] = D3
d_ = lab.simuler(F4, 3, dict(pd_, btcF=1))[3]
ok(len(d_) == 0 or (d_ == 1).all(), 'BTC-filter: ingen dagstrend-short, når BTC er bullish')
# 7) rigtig funding: højere funding gør lange handler dårligere og shorts bedre
dfh = lab.saet_funding(df, pd.DataFrame(dict(t=df['t'].values[::32], rate=np.full(len(df['t'].values[::32]), 0.001))))
Fh = lab.forbered(dfh)
a_ = lab.simuler(F, 3, pd_); b_ = lab.simuler(Fh, 3, pd_)
lang = a_[3] == 1
ok(len(a_[2]) == len(b_[2]) and (b_[2][lang] < a_[2][lang]).all() and (b_[2][~lang] > a_[2][~lang]).all(), 'funding trækkes fra lange og lægges til shorts')
ok(abs(Fh['fcum'][-1] - 0.001 * len(df['t'].values[::32])) < 1e-9, 'funding-historikken lægges ind i de rigtige lys')
# 4) nye idéer: ingen snyd med fremtiden
dfs = [lab.saet_funding(lab.syntetisk(m, n=60000), None) for m in lab.MOENTER[:7]]
FSa = [lab.forbered(d) for d in dfs]
FSb = [lab.forbered(d.iloc[:40000].copy()) for d in dfs]
pm = dict(L=14, K=7, k=2, kort=1)
gr = int(dfs[0]['t'].iloc[40000 - 700])
a = [x for x in lab.koer_alle(FSa, 4, pm) if x[0] < gr]
b = [x for x in lab.koer_alle(FSb, 4, pm) if x[0] < gr]
ok(len(a) > 0 and [(t, round(v, 10)) for t, v in a] == [(t, round(v, 10)) for t, v in b], f'momentum: samme handler når fremtiden fjernes ({len(a)} positioner)')
pf = dict(thr=0.00005, A=3, H=7, stopATR=2.0)
Fa, Fb_ = FSa[0], FSb[0]
i1, u1, p1, _ = lab.simuler(Fa, 5, pf); i2, u2, p2, _ = lab.simuler(Fb_, 5, pf)
a = [(x, y, round(z, 10)) for x, y, z in zip(i1, u1, p1) if y < 40000 - 700]
b = [(x, y, round(z, 10)) for x, y, z in zip(i2, u2, p2) if y < 40000 - 700]
ok(len(a) > 0 and a == b, f'funding-short: samme handler når fremtiden fjernes ({len(a)} handler)')
ok(p1.min() > -0.02, f'funding-short: største tab pr. handel {p1.min():+.4f} (ca. −1 % risiko)')
# 5) porteføljeregel: højst 3 åbne i samme retning
h = lab.portefoelje([(0, 10, 1, .01), (1, 10, 1, .01), (2, 10, 1, .01), (3, 10, 1, .01), (4, 10, -1, .01), (10, 20, 1, .01)])
ok(len(h) == 5, f'porteføljeregel: 4. lange position springes over, short og senere lang tages ({len(h)} af 6)')
# 6) trængsel: ingen snyd med fremtiden
dm = [lab.saet_metrics(d, lab.syntetisk_metrics(m, n=60000)) for d, m in zip(dfs[:2], lab.MOENTER[:2])]
Fa = lab.forbered(dm[0]); Fb2 = lab.forbered(dm[0].iloc[:40000].copy())
pt = dict(q=0.90, A=3, H=3, stopATR=2.0)
i1, u1, p1, _ = lab.simuler(Fa, 6, pt); i2, u2, p2, _ = lab.simuler(Fb2, 6, pt)
a = [(x, y, round(z, 10)) for x, y, z in zip(i1, u1, p1) if y < 40000 - 700]
b = [(x, y, round(z, 10)) for x, y, z in zip(i2, u2, p2) if y < 40000 - 700]
ok(len(a) > 0 and a == b, f'trængsel: samme handler når fremtiden fjernes ({len(a)} handler)')
ok(np.isnan(lab.forbered(lab.saet_metrics(dfs[0], None))['dag']['lsrank']).all(), 'trængsel: uden data ingen signaler')
