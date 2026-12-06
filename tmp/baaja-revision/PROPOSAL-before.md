# From zones to nodes: which modeling choices change grid decisions?

Thesis proposal, draft of 5 December 2026. Preliminary numbers come from existing
runs and have not been peer reviewed.

## 1. Summary

Regional capacity expansion models such as Temoa decide what each region builds,
but not where inside the region, or what the local grid needs. We place Temoa
plans for 2025–2035 on synthetic nodal grids, solve them with DC and then AC
power flow, and ask which differences are large and reliable enough to change a
decision by a grid operator, regulator, cooperative or large load.

## 2. Central question

**When a regional plan is taken to the nodal level, which conclusions about cost,
equipment, emissions and health change enough to alter a decision?**

A difference counts as decision-relevant only if both hold:

1. It is larger than the spread from things the model cannot know (where plants
   are sited, ties between near-identical plants).
2. It changes at least one of: the ranking or sign of a scenario comparison; who
   bears a cost or damage; or the quantity of long-lead equipment to order.

Numerical thresholds will be fixed before the production runs. A "no" answer is a
result: it tells planners where a simpler model is enough.

## 3. Who decides what

| Decision maker | Decision | Model output that bears on it | Why it may, or may not, matter |
|---|---|---|---|
| FERC | Planning and cost-allocation rules | Which benefits and burdens simpler models miss | Order 1920 requires at least three scenarios over at least 20 years, revisited every five. Our 2035 horizon informs near-term inputs, not that 20-year test. |
| RTOs and ISOs | Transmission portfolios, large-load studies, voltage support | Added line and transformer capacity, congestion, reactive needs | They already plan nodally, so "zonal models omit local wires" is not news to them. Which needs persist across siting futures could be. |
| State commissions, utility planners | Resource plans, rates | Cost and emissions of a zonal plan once local grid needs are included | Most exposed if their studies are zonal. |
| Cooperatives | Power supply, large-load tariffs, protecting members | How prices and upgrade needs differ between places | Matters if costs concentrate where members are. A synthetic grid supports patterns, not claims about a named co-op. |
| Large loads | Where to connect, flexibility, clean procurement | Price and upgrade need by location; effect of "three pillars" (3P) | Matters if location changes cost by more than siting uncertainty does. |
| Air and health agencies, communities | Where pollution falls | County damages from NOx, SO2, PM2.5 | Totals may barely move while their location does. |

## 4. Research questions

**RQ1. Local transmission.** How much line and transformer capacity does a zonal
plan need inside zones, and which part of that is robust to siting?

**RQ2. Concentration of cost.** Are nodal prices and upgrade costs spread evenly
or concentrated? Which kinds of place (rural, urban, near large loads) bear them?

**RQ3. Siting.** Do plausible siting rules change total cost, emissions and
damages, or mainly the amount of transmission?

**RQ4. Emissions and health.** How do zonal dispatch (Z), plant dispatch without
an internal network (Z+), DC and AC differ, and which best reproduces measured
plant emissions for 2025?

**RQ5. Voltage support.** How much reactive equipment does AC require as the
renewable share rises? It matters to planners if the amount, cost or lead time is
large; ordinary capacitor banks may not meet that bar, while STATCOMs or
synchronous condensers might. Steady-state AC cannot settle dynamic needs.

**RQ6. Dependence on scarce equipment.** Which plans lean most on items that are
hard to buy? Today that is large and high-voltage transformers, with reported
lead times of roughly two to four years. We report transformer additions by
voltage, line GW-miles and reactive devices per scenario, so another scarce item
can be substituted later.

## 5. Preliminary evidence: siting (RQ3)

Texas, 2030, ACTIVSg2000, DC, after solving for minimum line and transformer
additions. Ten siting cases per scenario for new wind and solar (four rules, three
random draws for three of them). Ranges cover nine; one outlier is shown apart.

| Quantity | Baseline | New-Build 3P |
|---|---|---|
| Added transmission, GW | 14–44 | 27–82 |
| of which transformers, GW | 4–9 | 6–15 |
| Operating cost, $B/yr | 7.91–8.04 | 6.96–7.20 |
| CO2, Mt/yr (approximate) | 146–150 | 125–130 |
| Outlier: added GW / CO2 | 78 / 158 | 126 / 143 |

3P minus baseline, comparing the same rule and draw (outlier excluded): CO2 −18 to
−22 Mt/yr, operating cost −$0.84 to −0.95B/yr, extra transmission +13 to +38 GW.

Reading: in most cases siting changes wire needs severalfold but operating cost
and CO2 by only a few percent, and the 3P CO2 effect keeps its sign and rough size.
The outlier shows one draw can still raise coal use and emissions noticeably.

Within the TRE zone, the 5th to 95th percentile of annual nodal prices spans about
$28–46/MWh in four cases examined. The share of TRE load paying more than 1.2
times the zone average was 1.5% under one siting rule and 21.5% under another
(baseline). Who pays more may therefore depend strongly on siting.

Limits: one state and year; grid additions hold curtailment near 6%; the
alternative-rule solves did not meet the convergence test; CO2 uses assumed flat
factors (coal 1.00, gas 0.40 t/MWh); operating cost excludes all capital,
including transmission and 3P generation; no NOx, SO2 or health results yet.
Scripts: `analysis/siting_spread_2030.py`, `analysis/nodal_price_spread_2030.py`.

Other work in hand: CONUS Temoa runs (baseline, data centers, 3P); Texas
calibration to ERCOT 2025 and cumulative additions to 2040; West 2030 DC run;
a back-test of siting rules on 2019–25 builds.

## 6. Method

1. **Zonal plan.** Temoa, 26 zones, periods 2027, 2030 and 2035. Runs use a
   one-period myopic view, so existing results for these years do not depend on
   2040.
2. **Siting.** Pipeline-based, statistical and current supply-curve rules, with
   several draws. Spread is reported with every result.
3. **Nodal grid.** ACTIVSg synthetic grids calibrated to a real year by minimum
   additions, tested on a year not used for fitting.
4. **Dispatch ladder.** Z, Z+, DC, AC with the same fleet. Storage schedules and
   unit commitment are fixed from the DC step before AC.
5. **AC.** SUGAR if code access is agreed; MATPOWER or Ipopt as the baseline.
   A case that fails to converge is "unresolved", not "infeasible".
6. **Validation.** Unit, county and hour comparison with CEMS for ERCOT 2025.
7. **Damages.** AP4 at plant counties, compared with ISRM.
8. **Optional: acceleration.** On Texas, compare nodal DC expansion guided by
   Temoa with unguided expansion on run time and solution quality. No speed-up is
   claimed unless this shows one.

## 7. Sensitivities

One change at a time against the baseline, run in Temoa and then on the Texas
grid. Carry a case to AC only if DC shows a decision-relevant change.

| Case | What it probes | Work needed |
|---|---|---|
| Long-duration batteries | Less wire and curtailment? | New technology; current batteries stop at 10 h. Check that representative weeks can value it. |
| Small modular reactors | Firm supply near load | Add or adapt a nuclear technology; deployment before 2035 is likely limited, so state the assumption. |
| High carbon tax | Redispatch and new congestion | Add CO2 prices; the cost table checked is empty. |
| Concentrated industrial load | Regional stress and cost shifting | Adapt the data-center load method; choose locations. |

## 8. Scope

Core: Texas, 2025–2035. Next: the West. Stretch: the East.
Out of scope: gas pipelines, dynamic stability, full N-k security, full AC
capacity expansion, siting advice for real projects, results beyond 2035.
Existing 2040 runs remain background.

## 9. Work plan

| Stage | Work | Gate to continue |
|---|---|---|
| 0 | Agree this proposal; set thresholds; obtain data | Advisor sign-off |
| 1 | Explain the 2027 curtailment gap; fix convergence overshoot; out-of-sample 2024 test | Calibrated grid holds on 2024 |
| 2 | Real thermal fleet with CEMS rates; Z+ and DC for 2025 | DC minus Z+ exceeds siting and plant-tie spread; if not, report that |
| 3 | AC on all Texas representative hours; voltage support | Share of hours converged is acceptable |
| 4 | 2030 and 2035 scenarios, damages, equipment dependence | |
| 5 | Sensitivities; West | |

Planned papers: (1) validation and siting on Texas; (2) AC and voltage support,
possibly with the Pileggi group; (3) costs, health and equipment dependence under
3P and the sensitivities.

## 10. Main risks

- AC may change little beyond losses. Reported as "DC is enough here".
- Synthetic grids date from about 2016–2018. Claim patterns, not projects.
- Transformers in these cases may be oversized, and rating additions are not
  purchasable units. RQ6 is an indicator, not a procurement forecast.
- SUGAR access or robustness may not materialize. The baseline solvers remain.
- The 2027 curtailment (11.7%) is about twice the calibrated 2025 level (5.5%)
  and unexplained.

## 11. Data terms

**CEMS (Continuous Emission Monitoring Systems).** Monitoring that large fossil
power units must run under 40 CFR Part 75, reporting hourly SO2, NOx, CO2, heat
input and load. EPA publishes it through its Clean Air Markets Program Data
(CAMPD). It generally covers fossil units over 25 MW. Some units may report SO2
or NOx by approved estimation methods rather than direct measurement. It does not
give PM2.5.

**ISRM (InMAP Source–Receptor Matrix).** A precomputed table from InMAP, a
reduced-complexity air quality model. For emissions of primary PM2.5, NOx, SO2,
NH3 or VOC in one grid cell, it gives the change in annual average PM2.5 in every
other cell. Combined with population and death rates, it yields health damages
without rerunning an air quality model. It does not cover ozone or hour-by-hour
episodes.

## 12. Key references

Status: **P** at least partly read; **S** search or tool summary; **M** from
memory. Check every S and M item before citing.

- DOE National Transmission Planning Study, ch. 3–4 (2024). P
- Breakthrough Energy, A 2030 United States Macro Grid (2021). P
- Wu, Haider, Van Hentenryck, arXiv 2610.32862. P
- Booth, Madadkhani, Macdonald, Donti, "Time to AC-t", arXiv 2611.04088. P
- Pandey, Agarwal, Pileggi, arXiv 2011.00587. P
- Zhou et al., arXiv 2611.16095. P
- Martin, Joskow, Ellerman, MIT CEEPR WP 2007-004 (zonal vs OPF, NOx). S
- Gilmore et al., Environ. Res. Lett. (2019), air quality model comparison. S
- FERC Order 1920, 89 FR 49280 (2024). S
- Ricks, Xu, Jenkins (2023), hourly matching for hydrogen. M
- Tessum et al. (2017), InMAP; Goodkind et al. (2019), ISRM application. M
- Hunter et al. (2013), Temoa; Birchfield et al. (2017), synthetic grids. M

Fuller list: `literature_review.txt`.

## 13. Open questions for the advisor

- Which decision maker is the primary audience? Suggested: RTO and state planners.
- Is 2035 enough, given the 20-year horizon in FERC planning?
- Does policy and health lead, or the SUGAR AC method?
- Is N-1 analysis expected?
