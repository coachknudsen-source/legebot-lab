# Legebot-laboratoriet – strategikort

Genereret 2026-12-20T11:11Z · data 2022-12-01 til 2026-12-19 (in-sample til 2025-12-14) · kilde: Binance Vision USDT-M futures (15-minutters lys og rigtig funding) som stedfortræder for WEEX · markeder: BTC, ETH, SOL, XRP, ADA, DOGE, LINK, DOT, AVAX, LTC, BCH, ATOM, UNI, AAVE, TRX, BNB, NEAR, FIL, ETC, XLM, ICP, APT, ARB, OP, INJ, SUI, SEI, TIA, HBAR, VET, ALGO, SAND, MANA, AXS, CRV, LDO, RUNE, EGLD, THETA, GALA
Permutationstest: grundig (søndag) · kørselstid 11376 sek.

Afkast er summen af handlernes resultat i % af formuen med 1 % risiko pr. handel, efter WEEX-gebyrer (maker 0,02 %, taker 0,08 %), prisforskel og funding. Købt og holdt er lige vægtet og kun i de perioder, hvor markedet var i regimet. Porteføljeregel som i botten: højst 3 åbne positioner i samme retning ad gangen på tværs af mønterne.

## Regime: bullish
**Ingen strategi bestod alle 4 tests. Profilen Forsigtig handler ikke her; Normal og Aggressiv handler kun med halv risiko.**

### VINDER: Pullback-køb i bullish regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Køb, når en optrend laver et dyk, der fejer stop under et oplagt bund, og kursen derefter bryder op igen.
- **Hvorfor edgen findes:** Tradere sætter stop under oplagte bunde. Når de bliver ramt, sælges der i panik til de tålmodige købere – ofte lige før trenden fortsætter. **Hvem betaler:** De tradere, hvis stop bliver fejet, og dem der shorter for sent i en optrend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 40 lys (15 min) + strukturskift, volumen ≥ 1.2× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre 0.25 × ATR under/over lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 0.5 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 1.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (3.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** -33.7 % på 570 handler · 31 % vundne · profitfaktor 0.84 · største fald -46.8 % · købt og holdt i regimet +33.9 % (fald -61.9 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=1.0, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.5115)
- **Værste måned:** -8.9 % · **længste tabsrække:** 16 · **holder på tværs af indstillinger:** 0 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 18.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=1.000) – kan være held; på usete data klarede blandede markeder sig lige så godt i 51 % af forsøgene (p=0.511); kun 0 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (16) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Pullback-køb i bullish regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Køb, når en optrend laver et dyk, der fejer stop under et oplagt bund, og kursen derefter bryder op igen.
- **Hvorfor edgen findes:** Tradere sætter stop under oplagte bunde. Når de bliver ramt, sælges der i panik til de tålmodige købere – ofte lige før trenden fortsætter. **Hvem betaler:** De tradere, hvis stop bliver fejet, og dem der shorter for sent i en optrend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 40 lys (15 min) + strukturskift, volumen ≥ 1.5× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre til lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 1.0 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 2.0R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (4.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** -33.7 % på 570 handler · 31 % vundne · profitfaktor 0.84 · største fald -46.8 % · købt og holdt i regimet +33.9 % (fald -61.9 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=1.0, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.5115)
- **Værste måned:** -8.9 % · **længste tabsrække:** 16 · **holder på tværs af indstillinger:** 0 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 18.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=1.000) – kan være held; på usete data klarede blandede markeder sig lige så godt i 51 % af forsøgene (p=0.511); kun 0 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (16) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Pullback-køb i bullish regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Køb, når en optrend laver et dyk, der fejer stop under et oplagt bund, og kursen derefter bryder op igen.
- **Hvorfor edgen findes:** Tradere sætter stop under oplagte bunde. Når de bliver ramt, sælges der i panik til de tålmodige købere – ofte lige før trenden fortsætter. **Hvem betaler:** De tradere, hvis stop bliver fejet, og dem der shorter for sent i en optrend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 20 lys (15 min) + strukturskift, volumen ≥ 1.5× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre 0.25 × ATR under/over lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 0.5 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 1.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (3.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** -33.7 % på 570 handler · 31 % vundne · profitfaktor 0.84 · største fald -46.8 % · købt og holdt i regimet +33.9 % (fald -61.9 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=1.0, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.5115)
- **Værste måned:** -8.9 % · **længste tabsrække:** 16 · **holder på tværs af indstillinger:** 14 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 18.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=1.000) – kan være held; på usete data klarede blandede markeder sig lige så godt i 51 % af forsøgene (p=0.511); kun 14 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (16) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Regime: flat
**Ingen strategi bestod alle 4 tests. Profilen Forsigtig handler ikke her; Normal og Aggressiv handler kun med halv risiko.**

### VINDER: Range-handel i flat regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Køb ved range-bunden og short ved range-toppen, når et sweep af niveauet bliver afvist.
- **Hvorfor edgen findes:** I et sidelæns marked bliver udbrud ofte afvist. Sweep af range-kanten fanger dem, der jagter udbruddet. **Hvem betaler:** Tradere, der køber udbrud over toppen eller sælger brud under bunden i et marked uden trend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 40 lys (15 min) + strukturskift, volumen ≥ 1.2× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre 0.25 × ATR under/over lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 0.5 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 1.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (3.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5.
- **Resultat uden for træningsdata (walk-forward):** -14.6 % på 277 handler · 30 % vundne · profitfaktor 0.82 · største fald -18.6 % · købt og holdt i regimet -60.2 % (fald -118.9 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.995, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.7792)
- **Værste måned:** -4.8 % · **længste tabsrække:** 13 · **holder på tværs af indstillinger:** 17 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 15.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=0.995) – kan være held; på usete data klarede blandede markeder sig lige så godt i 78 % af forsøgene (p=0.779); kun 17 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (13) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Range-handel i flat regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Køb ved range-bunden og short ved range-toppen, når et sweep af niveauet bliver afvist.
- **Hvorfor edgen findes:** I et sidelæns marked bliver udbrud ofte afvist. Sweep af range-kanten fanger dem, der jagter udbruddet. **Hvem betaler:** Tradere, der køber udbrud over toppen eller sælger brud under bunden i et marked uden trend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 40 lys (15 min) + strukturskift, volumen ≥ 1.2× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre 0.25 × ATR under/over lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 0.5 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 1.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (3.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** -14.6 % på 277 handler · 30 % vundne · profitfaktor 0.82 · største fald -18.6 % · købt og holdt i regimet -60.2 % (fald -118.9 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.995, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.7792)
- **Værste måned:** -4.8 % · **længste tabsrække:** 13 · **holder på tværs af indstillinger:** 17 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 15.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=0.995) – kan være held; på usete data klarede blandede markeder sig lige så godt i 78 % af forsøgene (p=0.779); kun 17 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (13) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Range-handel i flat regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Køb ved range-bunden og short ved range-toppen, når et sweep af niveauet bliver afvist.
- **Hvorfor edgen findes:** I et sidelæns marked bliver udbrud ofte afvist. Sweep af range-kanten fanger dem, der jagter udbruddet. **Hvem betaler:** Tradere, der køber udbrud over toppen eller sælger brud under bunden i et marked uden trend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 40 lys (15 min) + strukturskift, volumen ≥ 1.5× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre 0.25 × ATR under/over lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 0.5 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 1.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (3.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5.
- **Resultat uden for træningsdata (walk-forward):** -14.6 % på 277 handler · 30 % vundne · profitfaktor 0.82 · største fald -18.6 % · købt og holdt i regimet -60.2 % (fald -118.9 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.9204, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.7792)
- **Værste måned:** -4.8 % · **længste tabsrække:** 13 · **holder på tværs af indstillinger:** 33 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 15.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 92 % af forsøgene (p=0.920) – kan være held; på usete data klarede blandede markeder sig lige så godt i 78 % af forsøgene (p=0.779); kun 33 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (13) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Regime: bearish
**Ingen strategi bestod alle 4 tests. Profilen Forsigtig handler ikke her; Normal og Aggressiv handler kun med halv risiko.**

### VINDER: Breakdown-short i bearish regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Short, når en nedtrend laver et hop, der fejer stop over en oplagt top, og kursen derefter bryder ned igen.
- **Hvorfor edgen findes:** Shortere sætter stop over oplagte toppe. Når de bliver købt ud, er der ingen købere tilbage, og nedtrenden fortsætter. **Hvem betaler:** Shortere, der bliver fejet ud, og købere der "køber dykket" i en nedtrend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 10 lys (15 min) + strukturskift, volumen ≥ 1.2× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre til lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 1.0 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 2.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (5.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** -8.2 % på 233 handler · 34 % vundne · profitfaktor 0.89 · største fald -21.7 % · købt og holdt i regimet -46.2 % (fald -109.5 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.9005, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.5285)
- **Værste måned:** -3.9 % · **længste tabsrække:** 14 · **holder på tværs af indstillinger:** 17 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 16.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 90 % af forsøgene (p=0.900) – kan være held; på usete data klarede blandede markeder sig lige så godt i 53 % af forsøgene (p=0.528); kun 17 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (14) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Breakdown-short i bearish regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Short, når en nedtrend laver et hop, der fejer stop over en oplagt top, og kursen derefter bryder ned igen.
- **Hvorfor edgen findes:** Shortere sætter stop over oplagte toppe. Når de bliver købt ud, er der ingen købere tilbage, og nedtrenden fortsætter. **Hvem betaler:** Shortere, der bliver fejet ud, og købere der "køber dykket" i en nedtrend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 10 lys (15 min) + strukturskift, volumen ≥ 1.2× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre til lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 1.0 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 2.0R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (4.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** -8.2 % på 233 handler · 34 % vundne · profitfaktor 0.89 · største fald -21.7 % · købt og holdt i regimet -46.2 % (fald -109.5 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=1.0, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.5285)
- **Værste måned:** -3.9 % · **længste tabsrække:** 14 · **holder på tværs af indstillinger:** 14 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 16.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=1.000) – kan være held; på usete data klarede blandede markeder sig lige så godt i 53 % af forsøgene (p=0.528); kun 14 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (14) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Breakdown-short i bearish regime – IKKE BESTÅET · karakter 1/5
- **Idé:** Short, når en nedtrend laver et hop, der fejer stop over en oplagt top, og kursen derefter bryder ned igen.
- **Hvorfor edgen findes:** Shortere sætter stop over oplagte toppe. Når de bliver købt ud, er der ingen købere tilbage, og nedtrenden fortsætter. **Hvem betaler:** Shortere, der bliver fejet ud, og købere der "køber dykket" i en nedtrend.
- **Indgang:** Sweep af det laveste/højeste niveau de seneste 10 lys (15 min) + strukturskift, volumen ≥ 1.2× normalt, bekræftet af EMA21 eller VWAP. Limit-ordre til lukkekursen (maker-gebyr); annulleres efter 2 lys uden fyld.
- **Stop:** Bag sweep-lunten + 1.0 × ATR(15 min). Markedsordre (taker-gebyr).
- **Exit:** TP1 ved 2.5R med limit-ordre: halvdelen lukkes og stop flyttes til break-even inkl. gebyrer. TP2 ved næste 4H-niveau (5.0R uden niveau).
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. R:R efter gebyr ≥ 2,5.
- **Resultat uden for træningsdata (walk-forward):** -8.2 % på 233 handler · 34 % vundne · profitfaktor 0.89 · største fald -21.7 % · købt og holdt i regimet -46.2 % (fald -109.5 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.6368, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.5285)
- **Værste måned:** -3.9 % · **længste tabsrække:** 14 · **holder på tværs af indstillinger:** 67 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 16.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 64 % af forsøgene (p=0.637) – kan være held; på usete data klarede blandede markeder sig lige så godt i 53 % af forsøgene (p=0.528); lange tabsrækker (14) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Regime: alle (dagstrend)
**Ingen strategi bestod alle 4 tests. Profilen Forsigtig handler ikke her; Normal og Aggressiv handler kun med halv risiko.**

### VINDER: Dagstrend (udbrud på dagslys) – IKKE BESTÅET · karakter 3/5
- **Idé:** Køb, når dagens lukkekurs bryder over de seneste N dages top, og short, når den bryder under bunden. Hold så længe trenden varer.
- **Hvorfor edgen findes:** Kryptomarkeder har lange trends, fordi nyheder og flow spreder sig langsomt. Få, store gevinster betaler for mange små tab, og de få handler holder gebyrerne nede. **Hvem betaler:** Dem, der sælger for tidligt i en optrend eller køber for tidligt i en nedtrend, og dem der handler mod trenden.
- **Indgang:** Dagens lukkekurs bryder over de seneste 55 dages top (køb) eller under bunden (short). Markedsordre næste dag.
- **Stop:** 2.0 × ATR(20 dage) fra indgangen. Stoppet følger med trenden for hver dag, der lukker.
- **Exit:** Når lukkekursen bryder de seneste 20 dages kanal den anden vej, eller stoppet rammes.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position.
- **Resultat uden for træningsdata (walk-forward):** +11.9 % på 210 handler · 39 % vundne · profitfaktor 1.13 · største fald -21.6 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.2886, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✔ · walk-forward-permutation ✔ (p=0.004)
- **Værste måned:** -6.0 % · **længste tabsrække:** 10 · **holder på tværs af indstillinger:** 75 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 12.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 29 % af forsøgene (p=0.289) – kan være held; lange tabsrækker (10) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Dagstrend (udbrud på dagslys) – IKKE BESTÅET · karakter 3/5
- **Idé:** Køb, når dagens lukkekurs bryder over de seneste N dages top, og short, når den bryder under bunden. Hold så længe trenden varer.
- **Hvorfor edgen findes:** Kryptomarkeder har lange trends, fordi nyheder og flow spreder sig langsomt. Få, store gevinster betaler for mange små tab, og de få handler holder gebyrerne nede. **Hvem betaler:** Dem, der sælger for tidligt i en optrend eller køber for tidligt i en nedtrend, og dem der handler mod trenden.
- **Indgang:** Dagens lukkekurs bryder over de seneste 55 dages top (køb) eller under bunden (short). Markedsordre næste dag.
- **Stop:** 2.0 × ATR(20 dage) fra indgangen. Stoppet følger med trenden for hver dag, der lukker.
- **Exit:** Når lukkekursen bryder de seneste 10 dages kanal den anden vej, eller stoppet rammes.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position.
- **Resultat uden for træningsdata (walk-forward):** +11.9 % på 210 handler · 39 % vundne · profitfaktor 1.13 · største fald -21.6 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.2985, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✔ · walk-forward-permutation ✔ (p=0.004)
- **Værste måned:** -6.0 % · **længste tabsrække:** 10 · **holder på tværs af indstillinger:** 75 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 12.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 30 % af forsøgene (p=0.299) – kan være held; lange tabsrækker (10) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Dagstrend (udbrud på dagslys) – IKKE BESTÅET · karakter 3/5
- **Idé:** Køb, når dagens lukkekurs bryder over de seneste N dages top, og short, når den bryder under bunden. Hold så længe trenden varer.
- **Hvorfor edgen findes:** Kryptomarkeder har lange trends, fordi nyheder og flow spreder sig langsomt. Få, store gevinster betaler for mange små tab, og de få handler holder gebyrerne nede. **Hvem betaler:** Dem, der sælger for tidligt i en optrend eller køber for tidligt i en nedtrend, og dem der handler mod trenden.
- **Indgang:** Dagens lukkekurs bryder over de seneste 55 dages top (køb) eller under bunden (short). Markedsordre næste dag.
- **Stop:** 2.0 × ATR(20 dage) fra indgangen. Stoppet følger med trenden for hver dag, der lukker.
- **Exit:** Når lukkekursen bryder de seneste 20 dages kanal den anden vej, eller stoppet rammes.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. BTC-filter: ingen køb, når BTC er bearish, og ingen short, når BTC er bullish.
- **Resultat uden for træningsdata (walk-forward):** +11.9 % på 210 handler · 39 % vundne · profitfaktor 1.13 · største fald -21.6 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.194, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✔ · walk-forward-permutation ✔ (p=0.004)
- **Værste måned:** -6.0 % · **længste tabsrække:** 10 · **holder på tværs af indstillinger:** 75 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 12.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 19 % af forsøgene (p=0.194) – kan være held; lange tabsrækker (10) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Regime: NY IDÉ: ugentlig momentum
*Ny idé under afprøvning. Legebotten handler den ikke endnu – består den alle 4 tests, skal den bygges ind i botten først.*
**Ingen variant bestod alle 4 tests.**

### VINDER: Ugentlig momentum (stærkeste mod svageste) – IKKE BESTÅET · karakter 1/5
- **Idé:** Hver uge købes de mønter, der er steget mest de seneste L dage, og (valgfrit) de svageste shortes. Holdes K dage.
- **Hvorfor edgen findes:** Penge jagter vindere: nyheder, omtale og nye købere spreder sig langsomt fra mønt til mønt, så styrke har tendens til at fortsætte i uger. **Hvem betaler:** Dem, der køber de svage mønter "fordi de er billige", og dem der sælger vinderne for tidligt.
- **Indgang:** Hver 7. dag: køb de 3 mønter, der er steget mest de seneste 30 dage, og short de 3 svageste. Markedsordre på næste dags åbning.
- **Stop:** Intet stop – positionerne holdes hele perioden og byttes ved næste skifte.
- **Exit:** Efter 7 dage på åbningen.
- **Størrelse:** Testet med 5 % af formuen pr. position.
- **Resultat uden for træningsdata (walk-forward):** -16.0 % på 324 handler · 46 % vundne · profitfaktor 0.85 · største fald -23.4 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.995, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.7073)
- **Værste måned:** -3.9 % · **længste tabsrække:** 8 · **holder på tværs af indstillinger:** 60 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 10.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=0.995) – kan være held; på usete data klarede blandede markeder sig lige så godt i 71 % af forsøgene (p=0.707); lange tabsrækker (8) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Ugentlig momentum (stærkeste mod svageste) – IKKE BESTÅET · karakter 1/5
- **Idé:** Hver uge købes de mønter, der er steget mest de seneste L dage, og (valgfrit) de svageste shortes. Holdes K dage.
- **Hvorfor edgen findes:** Penge jagter vindere: nyheder, omtale og nye købere spreder sig langsomt fra mønt til mønt, så styrke har tendens til at fortsætte i uger. **Hvem betaler:** Dem, der køber de svage mønter "fordi de er billige", og dem der sælger vinderne for tidligt.
- **Indgang:** Hver 7. dag: køb de 2 mønter, der er steget mest de seneste 30 dage, og short de 2 svageste. Markedsordre på næste dags åbning.
- **Stop:** Intet stop – positionerne holdes hele perioden og byttes ved næste skifte.
- **Exit:** Efter 7 dage på åbningen.
- **Størrelse:** Testet med 5 % af formuen pr. position.
- **Resultat uden for træningsdata (walk-forward):** -16.0 % på 324 handler · 46 % vundne · profitfaktor 0.85 · største fald -23.4 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.9502, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.7073)
- **Værste måned:** -3.9 % · **længste tabsrække:** 8 · **holder på tværs af indstillinger:** 60 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 10.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 95 % af forsøgene (p=0.950) – kan være held; på usete data klarede blandede markeder sig lige så godt i 71 % af forsøgene (p=0.707); lange tabsrækker (8) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Ugentlig momentum (stærkeste mod svageste) – IKKE BESTÅET · karakter 1/5
- **Idé:** Hver uge købes de mønter, der er steget mest de seneste L dage, og (valgfrit) de svageste shortes. Holdes K dage.
- **Hvorfor edgen findes:** Penge jagter vindere: nyheder, omtale og nye købere spreder sig langsomt fra mønt til mønt, så styrke har tendens til at fortsætte i uger. **Hvem betaler:** Dem, der køber de svage mønter "fordi de er billige", og dem der sælger vinderne for tidligt.
- **Indgang:** Hver 14. dag: køb de 2 mønter, der er steget mest de seneste 60 dage, og short de 2 svageste. Markedsordre på næste dags åbning.
- **Stop:** Intet stop – positionerne holdes hele perioden og byttes ved næste skifte.
- **Exit:** Efter 14 dage på åbningen.
- **Størrelse:** Testet med 5 % af formuen pr. position.
- **Resultat uden for træningsdata (walk-forward):** -16.0 % på 324 handler · 46 % vundne · profitfaktor 0.85 · største fald -23.4 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.9652, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.7073)
- **Værste måned:** -3.9 % · **længste tabsrække:** 8 · **holder på tværs af indstillinger:** 50 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 10.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 97 % af forsøgene (p=0.965) – kan være held; på usete data klarede blandede markeder sig lige så godt i 71 % af forsøgene (p=0.707); kun 50 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (8) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Regime: NY IDÉ: funding-short
*Ny idé under afprøvning. Legebotten handler den ikke endnu – består den alle 4 tests, skal den bygges ind i botten først.*
**Ingen variant bestod alle 4 tests.**

### VINDER: Funding-short (short når lange betaler dyrt) – IKKE BESTÅET · karakter 1/5
- **Idé:** Når funding har været ekstremt høj i et par dage, shortes mønten. Shorten modtager funding, mens den holdes.
- **Hvorfor edgen findes:** Ekstrem høj funding betyder, at for mange har købt med gearing. Den slags positioner bliver ofte tvunget ud, og imens betaler de lange shorterne. **Hvem betaler:** Gearede købere, der betaler funding og bliver tvunget ud, når kursen vender.
- **Indgang:** Gennemsnitlig funding over de seneste 1 dage er over 0.03 % pr. 8 timer: short på næste dags åbning (markedsordre).
- **Stop:** 2.0 × ATR(20 dage) over indgangen.
- **Exit:** Efter 3 dage på åbningen, eller når stoppet rammes. Shorten modtager funding imens.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position.
- **Resultat uden for træningsdata (walk-forward):** -35.2 % på 73 handler · 32 % vundne · profitfaktor 0.18 · største fald -37.2 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=1.0, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.6953)
- **Værste måned:** -16.9 % · **længste tabsrække:** 17 · **holder på tværs af indstillinger:** 0 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 19.
- **HVORFOR DET KAN FEJLE:** kun 73 handler uden for træningsdata – tilfældigheder fylder meget; et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=1.000) – kan være held; på usete data klarede blandede markeder sig lige så godt i 70 % af forsøgene (p=0.695); kun 0 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (17) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Funding-short (short når lange betaler dyrt) – IKKE BESTÅET · karakter 1/5
- **Idé:** Når funding har været ekstremt høj i et par dage, shortes mønten. Shorten modtager funding, mens den holdes.
- **Hvorfor edgen findes:** Ekstrem høj funding betyder, at for mange har købt med gearing. Den slags positioner bliver ofte tvunget ud, og imens betaler de lange shorterne. **Hvem betaler:** Gearede købere, der betaler funding og bliver tvunget ud, når kursen vender.
- **Indgang:** Gennemsnitlig funding over de seneste 1 dage er over 0.03 % pr. 8 timer: short på næste dags åbning (markedsordre).
- **Stop:** 3.0 × ATR(20 dage) over indgangen.
- **Exit:** Efter 3 dage på åbningen, eller når stoppet rammes. Shorten modtager funding imens.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position.
- **Resultat uden for træningsdata (walk-forward):** -35.2 % på 73 handler · 32 % vundne · profitfaktor 0.18 · største fald -37.2 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.99, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.6953)
- **Værste måned:** -16.9 % · **længste tabsrække:** 17 · **holder på tværs af indstillinger:** 0 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 19.
- **HVORFOR DET KAN FEJLE:** kun 73 handler uden for træningsdata – tilfældigheder fylder meget; et blandet marked klarede sig lige så godt i 99 % af forsøgene (p=0.990) – kan være held; på usete data klarede blandede markeder sig lige så godt i 70 % af forsøgene (p=0.695); kun 0 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (17) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Funding-short (short når lange betaler dyrt) – IKKE BESTÅET · karakter 1/5
- **Idé:** Når funding har været ekstremt høj i et par dage, shortes mønten. Shorten modtager funding, mens den holdes.
- **Hvorfor edgen findes:** Ekstrem høj funding betyder, at for mange har købt med gearing. Den slags positioner bliver ofte tvunget ud, og imens betaler de lange shorterne. **Hvem betaler:** Gearede købere, der betaler funding og bliver tvunget ud, når kursen vender.
- **Indgang:** Gennemsnitlig funding over de seneste 1 dage er over 0.03 % pr. 8 timer: short på næste dags åbning (markedsordre).
- **Stop:** 2.0 × ATR(20 dage) over indgangen.
- **Exit:** Efter 7 dage på åbningen, eller når stoppet rammes. Shorten modtager funding imens.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position.
- **Resultat uden for træningsdata (walk-forward):** -35.2 % på 73 handler · 32 % vundne · profitfaktor 0.18 · største fald -37.2 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=1.0, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✘ · walk-forward-permutation ✘ (p=0.6953)
- **Værste måned:** -16.9 % · **længste tabsrække:** 17 · **holder på tværs af indstillinger:** 0 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 19.
- **HVORFOR DET KAN FEJLE:** kun 73 handler uden for træningsdata – tilfældigheder fylder meget; et blandet marked klarede sig lige så godt i 100 % af forsøgene (p=1.000) – kan være held; på usete data klarede blandede markeder sig lige så godt i 70 % af forsøgene (p=0.695); kun 0 % af nabo-indstillingerne tjener penge – kan være én heldig værdi; lange tabsrækker (17) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Regime: NY IDÉ: trængsel (open interest og long/short)
*Ny idé under afprøvning. Legebotten handler den ikke endnu – består den alle 4 tests, skal den bygges ind i botten først.*
**Ingen variant bestod alle 4 tests.**

### VINDER: Trængsel (mod de gearede) – IKKE BESTÅET · karakter 3/5
- **Idé:** Når usædvanligt mange konti er long (long/short-forhold i top 5–10 % af de seneste 90 dage) og open interest stiger, shortes mønten – og omvendt, når usædvanligt mange er short.
- **Hvorfor edgen findes:** Når mange har bygget den samme gearede position op, er der få tilbage til at drive kursen videre, og et lille fald kan tvinge dem ud i kæde. **Hvem betaler:** Gearede tradere på den overfyldte side, der bliver likvideret eller må lukke med tab.
- **Indgang:** Long/short-forholdet er i top 10 % af de seneste 90 dage, og open interest er steget de seneste 7 dage: short. I bund 10 %: long. Markedsordre på næste dags åbning.
- **Stop:** 2.0 × ATR(20 dage) fra indgangen.
- **Exit:** Efter 7 dage på åbningen, eller når stoppet rammes.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. Data findes kun for de seneste 2 år og de 15 største mønter.
- **Resultat uden for træningsdata (walk-forward):** +14.3 % på 303 handler · 49 % vundne · profitfaktor 1.18 · største fald -13.8 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✔ · permutation ✘ (p=0.3184, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✔ · walk-forward-permutation ✘ (p=0.0539)
- **Værste måned:** -4.2 % · **længste tabsrække:** 10 · **holder på tværs af indstillinger:** 75 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 12.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 32 % af forsøgene (p=0.318) – kan være held; på usete data klarede blandede markeder sig lige så godt i 5 % af forsøgene (p=0.054); lange tabsrækker (10) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 1: Trængsel (mod de gearede) – IKKE BESTÅET · karakter 3/5
- **Idé:** Når usædvanligt mange konti er long (long/short-forhold i top 5–10 % af de seneste 90 dage) og open interest stiger, shortes mønten – og omvendt, når usædvanligt mange er short.
- **Hvorfor edgen findes:** Når mange har bygget den samme gearede position op, er der få tilbage til at drive kursen videre, og et lille fald kan tvinge dem ud i kæde. **Hvem betaler:** Gearede tradere på den overfyldte side, der bliver likvideret eller må lukke med tab.
- **Indgang:** Long/short-forholdet er i top 10 % af de seneste 90 dage, og open interest er steget de seneste 7 dage: short. I bund 10 %: long. Markedsordre på næste dags åbning.
- **Stop:** 3.0 × ATR(20 dage) fra indgangen.
- **Exit:** Efter 7 dage på åbningen, eller når stoppet rammes.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. Data findes kun for de seneste 2 år og de 15 største mønter.
- **Resultat uden for træningsdata (walk-forward):** +14.3 % på 303 handler · 49 % vundne · profitfaktor 1.18 · største fald -13.8 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✔ · permutation ✘ (p=0.403, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✔ · walk-forward-permutation ✘ (p=0.0539)
- **Værste måned:** -4.2 % · **længste tabsrække:** 10 · **holder på tværs af indstillinger:** 75 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 12.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 40 % af forsøgene (p=0.403) – kan være held; på usete data klarede blandede markeder sig lige så godt i 5 % af forsøgene (p=0.054); lange tabsrækker (10) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

### Udfordrer 2: Trængsel (mod de gearede) – IKKE BESTÅET · karakter 3/5
- **Idé:** Når usædvanligt mange konti er long (long/short-forhold i top 5–10 % af de seneste 90 dage) og open interest stiger, shortes mønten – og omvendt, når usædvanligt mange er short.
- **Hvorfor edgen findes:** Når mange har bygget den samme gearede position op, er der få tilbage til at drive kursen videre, og et lille fald kan tvinge dem ud i kæde. **Hvem betaler:** Gearede tradere på den overfyldte side, der bliver likvideret eller må lukke med tab.
- **Indgang:** Long/short-forholdet er i top 10 % af de seneste 90 dage, og open interest er steget de seneste 3 dage: short. I bund 10 %: long. Markedsordre på næste dags åbning.
- **Stop:** 2.0 × ATR(20 dage) fra indgangen.
- **Exit:** Efter 7 dage på åbningen, eller når stoppet rammes.
- **Størrelse:** Styres af brugerens profil i botten (risiko pr. handel, maks. pr. position, dagsmål og tabsgrænse). Testet med 1 % risiko og højst 20 % pr. position. Data findes kun for de seneste 2 år og de 15 største mønter.
- **Resultat uden for træningsdata (walk-forward):** +14.3 % på 303 handler · 49 % vundne · profitfaktor 1.18 · største fald -13.8 % · købt og holdt i regimet -71.3 % (fald -230.8 %)
- **De 4 tests:** in-sample ✘ · permutation ✘ (p=0.6269, 200 stk., optimeret forfra på hvert blandet forløb) · walk-forward ✔ · walk-forward-permutation ✘ (p=0.0539)
- **Værste måned:** -4.2 % · **længste tabsrække:** 10 · **holder på tværs af indstillinger:** 100 % af naboerne tjener penge
- **Første advarselstegn:** Papirhandlen ligger under nul 3 uger i træk, eller den længste tabsrække overstiger 12.
- **HVORFOR DET KAN FEJLE:** et blandet marked klarede sig lige så godt i 63 % af forsøgene (p=0.627) – kan være held; på usete data klarede blandede markeder sig lige så godt i 5 % af forsøgene (p=0.054); lange tabsrækker (10) – Sentinel kan stoppe botten; backtesten bruger Binance-kurser som stedfortræder for WEEX, og limit-ordrer antages fyldt, så snart kursen rører prisen; markedet kan skifte karakter, så fortidens edge forsvinder.

## Sidste tjek før en vinder kåres
- Vinder den på data, den aldrig har set? → walk-forward-testen.
- Slår den købt og holdt efter gebyrer? → målt i perioderne med regimet, pr. største fald.
- Holder den på tværs af indstillinger, eller er det én heldig værdi? → robusthed (naboer).
- Slog et blandet marked den? → permutationstestene.
- Lækker der tal fra fremtiden? → beslutning på afsluttede lys, udførelse på næste åbning, regime og 4H-sving kun fra afsluttede lys.

Vælg det kedelige og beviste frem for det spændende og heldige.