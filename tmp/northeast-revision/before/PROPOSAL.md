# Research question and contribution

> **Under projected large-load growth and expanded
> transmission-permitting authority with BAAJA, how do economic,
> ecological, and public-health objectives change the location and
> buildout of reconductoring and new transmission? How do zonal-to-nodal
> siting choices affect these policy-scenario outcomes?**

This research will begin with regional capacity-expansion plans from
Temoa and translate them into alternative geographically explicit nodal
plans. A required direct-current optimal-power-flow (DC OPF) validation
and expansion algorithm will choose locations for uncommitted generation
and load, select reconductoring and new transmission, and test the
resulting operations. An **optional alternating-current
optimal-power-flow (AC OPF) validation and repair algorithm** will
examine whether voltage, reactive-power, losses, and apparent-power
limits change those choices. Both algorithms will retain committed
projects at their documented locations and earliest service dates.
Relocation will be available only for projects explicitly classified as
flexible.

The contribution is a controlled comparison of economic cost, ecological
disturbance, and public-health damages within common load futures,
candidate sites, corridor alternatives, and jurisdictional assumptions.
Regional planners already use nodal models. The study will instead ask
which investments recur across objectives, what it costs to reduce
particular harms, and when a policy comparison changes after nodal
siting and network repair.

# Policy setting and previous research

## Jurisdiction and benefits

The Bipartisan American Affordability and Jobs Act of 2026 (BAAJA),
signed December 3, changes several distinct decisions (The White House
2026). Section 2101 expands the federal transmission-permitting backstop
for qualifying facilities; Section 2102 provides review exemptions for
qualifying existing-right-of-way upgrades; Section 2103 addresses
regional and interregional planning; and Section 2109 requires
qualifying public utilities to evaluate and deploy specified advanced
transmission technologies when benefits exceed costs (United States
Congress 2026; United States Senate 2026). The backstop depends on
project eligibility and a statutory state-action trigger. It does not
guarantee financing or construction. ERCOT is excluded from the new
backstop and regional-planning provisions. Entity exemptions and opt-ins
will be recorded separately for each provision (United States Congress,
n.d.).

The conditional advanced-technology requirement is not a universal
reconductoring mandate. Eligibility for the existing-right-of-way
exemption, including its limited adjacent-area provision, is a separate
question. Faster permitting will be represented through alternative
lead-time assumptions, not zero construction time or zero environmental
impact. The official November substitute was checked against an
enrolled-text reproduction; the interpretation will be reconciled with
the official enrolled law, subsequent amendments, and applicable
implementation before production policy runs. The working legal audit is
maintained in `jurisdiction.txt`.

BAAJA Section 2103, new Federal Power Act Section 225(h), recognizes
existing regional planning orders, including Orders 1920, 1920-A, and
1920-B. Under Order 1920-A, paragraph 362, required scenarios assume
compliance with binding state laws. Paragraphs 414–416 and 780 permit
additional benefit metrics subject to transparency and applicable
cost-allocation requirements. Paragraph 767 describes allocating
reliability and economic benefits regionally while allocating additional
benefits to agreeing states (Federal Energy Regulatory Commission 2024a,
2024b, 2025). These provisions support examining state-policy
objectives, but do not automatically make every avoided health or
habitat damage a recoverable transmission benefit.

Three quantities will therefore remain separate: the social objective
used to rank plans, binding policy constraints, and the approved basis
for charging customers. Section 2109’s phrase “highest net benefit at
least cost” will not be interpreted as an unlimited mandate to monetize
externalities. A policy-driven project may provide shared economic
benefits, so all its costs need not be assigned to the policy-adopting
state. Illustrative beneficiary allocations will be identified as
research calculations rather than proposed tariffs.

## Related methods and the research gap

Temoa provides an established framework for energy-system investment and
operation (Hunter, Sreepathi, and DeCarolis 2013). Zonal-to-nodal
translation has substantial precedent: the National Transmission
Planning Study translated regional scenarios into nodal portfolios and
examined selected AC conditions, while the Macro Grid study evaluated
large-scale U.S. transmission expansion (U.S. Department of Energy
2024a, 2024b; Xu et al. 2022). Disaggregation is not unique and can
affect operational feasibility (Frysztacki, Hagenmeyer, and Brown 2023).
Glista and colleagues examine aggregation-induced investment distortions
on a California-based network with more than 8,000 buses (Glista,
Knueven, and Watson 2026).

DC-based coordinated generation, storage, and transmission expansion
includes treatments of losses and changing impedances (Neumann,
Hagenmeyer, and Brown 2022). Wu and colleagues specifically co-optimize
reconductoring and storage across planning periods on a 2,000-bus Texas
network (Wu, Haider, and Van Hentenryck 2026). AC transmission expansion
has benchmark optimization formulations (Ghaddar and Jabr 2017); recent
GenX work compares investment decisions under transport, DC, and AC
formulations on aggregated German and Texas systems (Booth et al. 2026).
Multi-objective expansion with local air-pollution externalities also
exists (Khanal et al. 2024), as do geographic routing methods
representing competing criteria (Zipf et al. 2019). The proposal
connects these strands to large-load siting and BAAJA applicability,
rather than claiming that nodal expansion or health-aware planning is
new. The recent arXiv studies are cited as preprints.

# Study design and scope

**Geography.** Texas ACTIVSg2000 will be the initial computational and
historical-validation benchmark because an existing Temoa-to-DC pipeline
is available. The primary policy application will use the Western
synthetic network, with a documented focus on a FERC-jurisdictional
planning footprint and its external connections. Modeling the Western
network does not make every Western utility subject to the same rule.
Internal Texas backstop experiments will be labeled counterfactual. An
Eastern application is an extension contingent on data and solve times.
Synthetic grids support comparative mechanisms, not route
recommendations for named real projects (Birchfield et al. 2017).

**Time.** Existing 2027, 2030, and 2035 runs provide a starting point.
New runs will add an approximately 20-year horizon, targeting 2045, to
examine whether near-term investments remain useful. Results through
2035 remain the main decade-scale comparison. Existing one-period myopic
runs will be distinguished from proposed linked-period runs. Sunk
investments, service dates, retirements, discounting, and terminal
values will be recorded. The extension is proposed work, not an existing
result or a claim of regulatory compliance (Federal Energy Regulatory
Commission 2024a).

**Operational resolution.** Initial Temoa runs will retain their
existing representative-hour structure. DC investment search will use
weighted representative weeks plus stress periods, with chronological
storage accounting. Portfolios will then be tested on all available
hourly profiles for selected milestone years, initially 2030 and 2035;
violating hours will be added to the investment problem. Multiple
weather years will test correlated renewable output and demand.
Full-year validation will not be described as full-year investment
optimization when representative periods selected the investments.

The minimum comparison crosses reference and high large-load growth,
economic/ecological/health objectives, and paired siting realizations.
Additional policy cases will compare existing mandates with an
explicitly hypothetical annual wind-and-solar requirement. Its
accounting will define eligible generation, imports, exports, storage
losses, and curtailment; annual matching will not be described as hourly
fossil-free supply. BAAJA-informed and longer-delay counterfactuals will
hold other assumptions fixed and vary eligible-project lead times and
technologies. This tests mechanisms, not the law’s realized causal
effect. Uncommitted large loads will have realization and service-date
sensitivities.

# Geographic siting and candidate construction

Generation sites will combine existing and retired plants, renewable
resources, land cover, protected areas, and substation access. Committed
loads will retain documented sites; flexible loads will be assigned
plausible development areas based on land, infrastructure, and
technology-specific needs such as cooling water. Loads will have hourly
profiles, not only annual totals. Storage will have candidate sites and
duration limits.

OpenStreetMap (OSM) can supply roads, rail corridors, mapped power
lines, substations, and land-use features. Authoritative plant
inventories, resource data, terrain, protected-area boundaries, and
demographic layers will supplement it. OSM is not a complete electrical
inventory, a conductor-rating dataset, or proof of a legal right-of-way.
Extract dates, feature filters, completeness checks, and attribution
will accompany derived datasets (OpenStreetMap contributors 2026; Zipf
et al. 2019).

The routing workflow builds on `Electrical-grid-expansion-using-AI`. Its
rebuilt implementation joins bus identifiers to substation identifiers,
screens electrically compatible endpoint pairs, and computes nonnegative
least-cost paths with consistent raster indexing. It uses approximately
100-m layers and records route length and suitability cost separately.
Its saved environmental layer still has a documented protected-area
georeferencing defect. That layer must be rebuilt from source geometries
before ecological evaluation; correcting endpoints alone is
insufficient.

Each new-line candidate will have electrical endpoints, routed
alternatives, length, voltage, conductor options, cost, service time,
and ecological attributes. Equal-voltage nearest-neighbor screening will
be a starting heuristic, with broader candidate-set sensitivities and
explicit transformer/substation options. Reconductoring will follow
existing branches and respect conductor, tower, substation, and outage
limits. Suitability scores will not be called dollars without
calibration. Population density will not be treated as measured
opposition, and Tribal lands will not be ordinary low-cost routing
cells.

Alternative routes for the same endpoint pair will be generated before
portfolio selection. Otherwise, fixing every route to an economic
least-cost path would prevent the ecological objective from choosing
another corridor. Binding exclusions apply to every objective;
additional ecological protection is varied explicitly. The union of
candidate alternatives will be shared across objectives wherever
possible.

# Stage 1: Initial zonal Temoa runs

Temoa will produce generation/storage additions, retirements, activity,
demand, and indicative interzonal transmission for each policy/load
future. A least-cost run establishes the reference. State requirements
will be mapped to the relevant obligation; where a zone crosses a policy
boundary, separate policy accounting or a zone subdivision will avoid
applying a state’s mandate to an entire multi-state zone.

The initial output is an investment envelope and starting point. Three
treatments will reveal the consequences of retaining it: fixed zonal
additions; bounded adjustments with all additional costs included; and
freer nodal re-optimization on a tractable benchmark. All treatments
begin with the same Temoa scenario. Annual policy compliance will be
checked again after nodal redispatch: transferring capacity totals does
not ensure that the resulting generation meets an annual target.

# Stage 2: Required DC validation and expansion

An outer siting/investment problem will coordinate hourly DC dispatch
subproblems. Decisions include generation/storage capacities at buses,
assignment of flexible load, new-line and reconductoring options, and
service periods. Existing assets and committed growth remain fixed
except in explicit retirement/cancellation sensitivities. Aggregate
additions respect the selected Temoa-envelope treatment.

1.  **Initialize and diagnose.** Map the Temoa plan under each siting
    rule and solve nodal dispatch. Record overloads, curtailment, unmet
    load, policy compliance, and locational costs before upgrades.

2.  **Select sites and investments.** Choose admissible generation/load
    locations, routed new lines, reconductoring, and transformer
    upgrades under the scenario objective. Enforce budgets, service
    dates, nodal balances, generator limits, storage chronology, and DC
    network constraints.

3.  **Validate operations and security.** Dispatch portfolios over
    independent validation hours and weather cases, and screen
    single-element contingencies. Add problematic hours/contingencies to
    the investment problem. Unserved-energy slack has an explicit bound
    and penalty; it cannot silently replace construction.

4.  **Update and repeat.** Update parameters where reinforcement changes
    impedance/topology, repeat siting and portfolio selection, and stop
    when operational, policy, and numerical tests pass or a documented
    resource limit is reached. Report remaining violations, candidate
    restrictions, and optimality gaps.

Reconductoring options will specify ratings and resistance/reactance
assumptions. New circuits and routes change network physics; rating-only
expansion at fixed reactance is a screening approximation. Tower,
transformer, and substation limits can prevent a conductor upgrade from
delivering its nominal gain. Small discrete benchmarks will check the
iterative treatment (Neumann, Hagenmeyer, and Brown 2022; Wu, Haider,
and Van Hentenryck 2026).

Benders decomposition will be considered where the investment
formulation and continuous dispatch subproblems permit valid cuts.
Topology changes, discrete commitment, and chronological storage will
not be assumed to preserve a simple linear decomposition. Restricted
enumeration or monolithic benchmarks will check smaller cases.
Congestion-relief-per-dollar and sequential-upgrade heuristics provide
transparent comparators. OPF-guided heuristics will not be labeled
globally optimal expansion methods.

# Stage 3: Optional AC OPF validation and repair

**The AC stage is optional; the core study does not depend on completing
it.** Selected DC portfolios will be checked for real/reactive balances,
voltages, apparent-power limits, losses, generator reactive capability,
and selected contingencies. MATPOWER or another available nonlinear
solver provides a baseline; equivalent-circuit/homotopy methods will be
explored where available (Pandey, Agarwal, and Pileggi 2021).
Nonconvergence is unresolved, not proof of infeasibility. Steady-state
AC does not establish dynamic stability.

The AC algorithm will also make siting and expansion choices. An outer
candidate-search loop will compare retaining the DC placement with
moving flexible generation/load among admissible buses, selecting an
alternative route/conductor, reconductoring another branch, or adding
transformer/reactive support. Each action will be evaluated through AC
subproblems on common conditions, including investment and operating
costs. Moves must preserve regional totals, resource availability,
commitment restrictions, and policy compliance. Necessary changes beyond
the envelope return to Temoa/DC.

Initial checks cover high load/transfers, low renewable supply, high
renewable exports, and DC-identified stress hours. Storage schedules and
commitment initially come from DC; failures associated with those
schedules trigger re-scheduling before attributing the problem to
missing wires. Critical operating points will be added, and every
accepted repair rechecked. Outputs include feasibility coverage,
local-solver status, repair cost, relocated projects, and objective-rank
changes. This is AC-validated portfolio search, not globally optimal
full-network AC expansion (Ghaddar and Jabr 2017; Booth et al. 2026).

# Objectives, health, and ecological outcomes

Every objective faces the same binding laws and reliability
requirements. The economic reference minimizes discounted capital,
fixed/variable operating costs, and modeled reliability penalties.
Ecological cases minimize disturbance under a cost budget, or minimize
cost under a disturbance bound. Health cases similarly bound or minimize
PM<sub>2.5</sub>-related damages. Combined cases will vary those bounds
rather than impose one arbitrary set of social weights.

Let *C*(*x*) denote discounted system cost, *E*(*x*) a defined
ecological metric, and *H*(*x*) discounted health damages for
investment/siting decision *x*. After obtaining reference cost
*C*<sup>\*</sup>, an illustrative ecological problem is
min<sub>*x* ∈ ℱ</sub>*E*(*x*)  subject to  *C*(*x*) ≤ (1 + *ϵ*)*C*<sup>\*</sup>,
where ℱ contains network, policy, siting, and reliability constraints.
Corresponding health/combined problems vary *H*(*x*) or its bound.
Budgets, thresholds, monetary valuations, and physical metrics will be
declared before the main comparison. Comparable reliability is required
before interpreting trade-offs.

Ecological outputs include new corridor length, disturbed area,
sensitive/protected-habitat overlap, and documented habitat-weighted or
fragmentation indicators where data support them. Reconductoring has a
construction/outage footprint rather than zero impact. These are
screening metrics, not complete biodiversity valuations or permits.

Unit-level dispatch and emissions information will estimate
CO<sub>2</sub>, SO<sub>2</sub>, NO<sub>*x*</sub>, and primary
particulate emissions where available. CEMS supports historical
validation of monitored pollutants, not direct measurement of
PM<sub>2.5</sub>. InMAP source–receptor calculations will estimate
changes in annual-average PM<sub>2.5</sub> exposure and health damages;
the existing AP4 workflow provides a sensitivity comparison (Tessum,
Hill, and Marshall 2017; Goodkind et al. 2019). Downwind populations
outside the planning region will be included. Known plant coordinates
will be retained; emissions from new thermal candidates follow physical
sites and stack assumptions, not a synthetic bus centroid by default.

Investment search can use precomputed marginal damage factors, followed
by consistent final-portfolio evaluation. Emissions rates, weather,
exposure response, population, and valuation will be varied.
Compliance-cost savings and monetized health gains will be checked for
double counting. County and demographic results will accompany totals.

# Validation and expected contribution

Paired runs hold load realization, weather, technology costs, and
candidates fixed while changing objectives or siting rules. The
comparison separates plant disaggregation without an internal network;
DC operation before repair; DC siting/expansion; and optional AC repair.
Fixed and relaxed zonal envelopes identify changes caused by location
versus changing regional totals.

Primary outcomes include reconductored circuit-kilometers and capacity
increments, new circuit-kilometers/routes, relocated generation/load,
discounted cost, curtailment, unserved energy, emissions, health
damages, ecological metrics, and investment overlap. Capacity increments
on different branches will not be summed and described as equivalent
deliverable power. Cross-scenario regret and near-optimal portfolios
will reveal whether apparently different line selections are almost
equivalent choices.

Historical checks will compare dispatch, curtailment, monitored
emissions, and congestion where data permit, using distinct calibration
and validation years. Existing Texas experiments suggest siting can
change rating-addition requirements substantially while operating-cost
differences remain smaller. They are screening evidence: synthetic
topology, approximate emissions, rating expansion, and incomplete
convergence limit interpretation. They do not establish ecological or
health effects. The unexplained 2027 curtailment increase and target
overshoot must be resolved or disclosed before policy comparison.

The hypotheses are that similar-cost portfolios can differ
geographically; health/ecological objectives alter dispatch and
corridors beyond what reconductoring alone provides; and siting
uncertainty can rival objective choice. Null results are informative.
The minimum completed study comprises Temoa scenarios, audited
geographic candidates, required DC siting/expansion, independent hourly
checks, and economic/ecological/health comparisons in an appropriate
jurisdiction. AC remains optional. Releases will preserve inputs,
provenance, siting rules, paths, investments, solver logs/gaps, failed
cases, and OSM attribution. The completion timeline distinguishes study
years from dissertation deadlines.

<div id="refs" class="references csl-bib-body hanging-indent">

<div id="ref-birchfield2017" class="csl-entry">

Birchfield, Adam B., Ti Xu, Kathleen M. Gegner, Komal S. Shetye, and
Thomas J. Overbye. 2017. “Grid Structural Characteristics as Validation
Criteria for Synthetic Networks.” *IEEE Transactions on Power Systems*
32 (4): 3258–65. <https://doi.org/10.1109/TPWRS.2016.2616385>.

</div>

<div id="ref-booth2026" class="csl-entry">

Booth, Lara, Shiva Madadkhani, Ruaridh Macdonald, and Priya L. Donti.
2026. “Time to <span class="nocase">AC-t</span>: When AC-Transmission
Changes Capacity Expansion Planning.” arXiv preprint 2611.04088.
<https://arxiv.org/abs/2611.04088>.

</div>

<div id="ref-ferc1920" class="csl-entry">

Federal Energy Regulatory Commission. 2024a. “Building for the Future
Through Electric Regional Transmission Planning and Cost Allocation.”
Order No. 1920, 187 FERC paragraph 61,068; 89 Federal Register 49280.
<https://www.federalregister.gov/documents/2024/06/11/2024-10872/building-for-the-future-through-electric-regional-transmission-planning-and-cost-allocation>.

</div>

<div id="ref-ferc1920a" class="csl-entry">

———. 2024b. “Building for the Future Through Electric Regional
Transmission Planning and Cost Allocation: Order on Rehearing and
Clarification.” Order No. 1920-A, 189 FERC paragraph 61,126; Docket
RM21-17-001.
<https://public-inspection.federalregister.gov/2024-27982.pdf>.

</div>

<div id="ref-ferc1920b" class="csl-entry">

———. 2025. “Building for the Future Through Electric Regional
Transmission Planning and Cost Allocation: Order on Rehearing and
Clarification.” Order No. 1920-B, 191 FERC paragraph 61,026; Docket
RM21-17-003; 90 Federal Register 17692.
<https://www.ferc.gov/sites/default/files/2025-04/20250411-3071.PDF>.

</div>

<div id="ref-frysztacki2023" class="csl-entry">

Frysztacki, Martha Maria, Veit Hagenmeyer, and Tom Brown. 2023. “Inverse
Methods: How Feasible Are Spatially Low-Resolved Capacity Expansion
Modelling Results When Disaggregated at High Spatial Resolution?”
*Energy* 281: 128133. <https://doi.org/10.1016/j.energy.2023.128133>.

</div>

<div id="ref-ghaddar2017" class="csl-entry">

Ghaddar, Bissan, and Rabih Jabr. 2017. “AC Transmission Network
Expansion Planning: A Semidefinite Programming Branch-and-Cut Approach.”
arXiv preprint 1711.03471. <https://doi.org/10.48550/arXiv.1711.03471>.

</div>

<div id="ref-glista2026" class="csl-entry">

Glista, Elizabeth, Bernard Knueven, and Jean-Paul Watson. 2026. “From
Zonal to Nodal Capacity Expansion Planning: Spatial Aggregation Impacts
on a Realistic Test-Case.” arXiv preprint 2510.23586, version 2.
<https://arxiv.org/abs/2510.23586>.

</div>

<div id="ref-goodkind2019" class="csl-entry">

Goodkind, Andrew L., Christopher W. Tessum, Jay S. Coggins, Jason D.
Hill, and Julian D. Marshall. 2019. “Fine-Scale Damage Estimates of
Particulate Matter Air Pollution Reveal Opportunities for
Location-Specific Mitigation of Emissions.” *Proceedings of the National
Academy of Sciences* 116 (18): 8775–80.
<https://doi.org/10.1073/pnas.1816102116>.

</div>

<div id="ref-hunter2013" class="csl-entry">

Hunter, Kevin, Sarat Sreepathi, and Joseph F. DeCarolis. 2013. “Modeling
for Insight Using Tools for Energy Model Optimization and Analysis
(Temoa).” *Energy Economics* 40: 339–49.
<https://doi.org/10.1016/j.eneco.2013.07.014>.

</div>

<div id="ref-khanal2024" class="csl-entry">

Khanal, Saroj, Christoph Graf, Zhirui Liang, Yury Dvorkin, and Burçin
Ünel. 2024. “Multi-Objective Transmission Expansion: An Offshore Wind
Power Integration Case Study.” *IEEE Transactions on Energy Markets,
Policy and Regulation*. <https://doi.org/10.1109/TEMPR.2024.3390760>.

</div>

<div id="ref-neumann2022" class="csl-entry">

Neumann, Fabian, Veit Hagenmeyer, and Tom Brown. 2022. “Approximating
Power Flow and Transmission Losses in Coordinated Capacity Expansion
Problems.” *Applied Energy*.
<https://doi.org/10.1016/j.apenergy.2022.118859>.

</div>

<div id="ref-osm2026" class="csl-entry">

OpenStreetMap contributors. 2026. “OpenStreetMap: Copyright and
License.” <https://www.openstreetmap.org/copyright>.

</div>

<div id="ref-pandey2021" class="csl-entry">

Pandey, Amritanshu, Aayushya Agarwal, and Larry Pileggi. 2021.
“Incremental Model Building Homotopy Approach for Solving Exact
AC-Constrained Optimal Power Flow.” In *Proceedings of the 54th Hawaii
International Conference on System Sciences*.
<https://doi.org/10.24251/HICSS.2021.398>.

</div>

<div id="ref-tessum2017" class="csl-entry">

Tessum, Christopher W., Jason D. Hill, and Julian D. Marshall. 2017.
“InMAP: A Model for Air Pollution Interventions.” *PLOS ONE* 12 (4):
e0176131. <https://doi.org/10.1371/journal.pone.0176131>.

</div>

<div id="ref-baajaSigning2026" class="csl-entry">

The White House. 2026. “Congressional Bill H.R. 2347 Signed into Law.”
<https://www.whitehouse.gov/briefings-statements/2026/12/congressional-bill-h-r-2347-signed-into-law/>.

</div>

<div id="ref-doe2024ch3" class="csl-entry">

U.S. Department of Energy. 2024a. “National Transmission Planning Study,
Chapter 3: Transmission Portfolios and Operations for 2035 Scenarios.”
Grid Deployment Office.
<https://www.energy.gov/sites/default/files/2024-10/NationalTransmissionPlanningStudy-Chapter3.pdf>.

</div>

<div id="ref-doe2024ch4" class="csl-entry">

———. 2024b. “National Transmission Planning Study, Chapter 4: AC Power
Flow Analysis for 2035 Scenarios.” Grid Deployment Office.
<https://www.energy.gov/sites/default/files/2024-10/NationalTransmissionPlanningStudy-Chapter4.pdf>.

</div>

<div id="ref-baaja2026" class="csl-entry">

United States Congress. 2026. “<span class="nocase">Bipartisan American
Affordability and Jobs Act of 2026</span>.” H.R. 2347, 119th Congress;
enrolled-text reproduction. <https://legislate.dev/bills/119/hr-2347>.

</div>

<div id="ref-fpa201" class="csl-entry">

———. n.d. “Federal Power Act, Section 201: Declaration of Policy;
Application of Subchapter.” 16 U.S.C. section 824.
<https://www.law.cornell.edu/uscode/text/16/824>.

</div>

<div id="ref-baajaSubstitute2026" class="csl-entry">

United States Senate. 2026. “Substitute Amendment to the <span
class="nocase">Bipartisan American Affordability and Jobs Act of
2026</span>.” Official Senate-hosted legislative text released November
7; 494 pages.
<https://www.heinrich.senate.gov/imo/media/doc/substitute_amendment_to_bipartisan_american_affordability_and_jobs_act.pdf>.

</div>

<div id="ref-wu2026" class="csl-entry">

Wu, Kevin, Rabab Haider, and Pascal Van Hentenryck. 2026. “Trust-Region
Benders for Scalable Multiperiod Expansion Planning for Transmission and
Storage.” arXiv preprint 2610.32862.
<https://doi.org/10.48550/arXiv.2610.32862>.

</div>

<div id="ref-xu2022macro" class="csl-entry">

Xu, Yixing, Daniel Olsen, Bainan Xia, Dan Livengood, Victoria Hunt,
Yifan Li, and Lane Smith. 2022. “A 2030 United States Macro Grid
Unlocking Geographical Diversity to Accomplish Clean Energy Goals.”
arXiv preprint 2211.10574. <https://doi.org/10.48550/arXiv.2211.10574>.

</div>

<div id="ref-zipf2019" class="csl-entry">

Zipf, Michael, Samarth Kumar, Hendrik Scharf, Christoph Zöphel,
Constantin Dierstein, and Dominik Möst. 2019. “Multi-Criteria High
Voltage Power Line Routing—an Open Source GIS-Based Approach.” *ISPRS
International Journal of Geo-Information* 8 (8): 316.
<https://doi.org/10.3390/ijgi8080316>.

</div>

</div>
