from pathlib import Path

chapter = Path('latex/chapters/proposed-research.tex')
text = chapter.read_text()
heading = r'\section{Study design and scope}'
opening = text.split(heading, 1)[0]
# Preserve the author's opening sections. Add only the requested reconductoring source.
anchor = r'DC-based coordinated generation, storage, and transmission expansion includes treatments of losses and changing impedances \citep{neumann2022}.'
addition = r" Chojkiewicz and colleagues, including Duncan Callaway, study advanced conductors in a national planning model. They find that reconductoring can meet much of the added transmission need between zones when construction of new lines is limited \citep{chojkiewicz2024}."
assert anchor in opening
opening = opening.replace(anchor, anchor + addition, 1)
revised = r'''\section{Study design and scope}

\textbf{Geography.} The study will focus on the northern and northeastern Eastern Interconnection: PJM, the New York Independent System Operator (NYISO), and ISO New England (ISO-NE). PJM will be the starting region. The study will then include New York and New England to examine transmission within and between these regions. Connections to neighboring U.S. regions and Canada will remain represented so that imports, exports, and outside supply affect the results. The scenarios will identify which state policies and federal provisions apply to each project and utility.

The nodal model will use the Eastern synthetic network, with an initial focus on the PJM area \citep{activsg70k2026}. Bus locations will be mapped to planning regions and state boundaries. A smaller network may be needed for investment searches. Its results will be checked on a larger connected network, including flows across the study boundary. The synthetic grid supports comparisons of planning choices. Specific routes and upgrades will be treated as research candidates \citep{birchfield2017}. Texas and the Western Interconnection are outside the proposed study.

\textbf{Time.} Existing 2027, 2030, and 2035 model years provide a starting structure. New regional scenarios will extend from 2027 through 2047 to cover a 20-year horizon. Results through 2035 will show the near-term choices. Later years will test whether those investments remain useful. Investments will carry forward between periods. The model will track construction dates, retirements, costs over time, and the remaining value of assets at the end of the study. These choices support the coordinated planning questions raised by BAAJA \citep{baaja2026}.

\textbf{Hourly operation.} Initial Temoa runs will retain their existing representative hours. The DC investment model will use representative weeks and periods of high system stress. Storage charging and discharging will follow their time order. The selected plans will then be tested over full hourly profiles, initially for 2030 and 2035. Hours with unmet demand or other violations will be added to the investment model. Different weather years will test periods when renewable output and demand create difficult conditions.

The main comparison will combine reference and high large-load growth with economic, ecological, and public-health objectives. Each case will use the same alternative siting rules. State requirements will be applied within the relevant parts of PJM, NYISO, and ISO-NE. Additional cases will test a clearly labeled hypothetical annual wind-and-solar requirement. Its accounting will specify eligible generation, imports, exports, storage losses, and curtailed energy. Paired permitting cases will vary construction lead times for eligible projects while holding other assumptions fixed. Uncommitted large loads will also vary in size and service date.

\section{Geographic siting and candidate construction}

Generation sites will draw on existing and retired plants, renewable resources, land cover, protected areas, and access to substations. Committed projects will retain their documented locations and earliest service dates. Flexible loads will have candidate sites based on land, infrastructure, and needs such as cooling water. Each load will have an hourly profile. Storage will have candidate locations and limits on its size and duration.

OpenStreetMap can supply roads, rail corridors, mapped power lines, substations, and land-use features. Plant inventories, terrain, renewable resources, protected-area boundaries, and population data will supplement these records. Electrical ratings and legal rights-of-way will require separate sources. Each geographic dataset will retain its source, date, and mapping checks \citep{osm2026,zipf2019}.

The routing methods developed in \texttt{Electrical-grid-expansion-using-AI} will be adapted to the new study area. Existing cost layers will be rebuilt for PJM, New York, and New England. Protected-area boundaries and coordinate alignment will be checked before use. The workflow will join bus and substation identifiers, screen possible connections, and calculate routes. Route length and suitability scores will be recorded separately.

Each candidate line will have endpoints, route options, voltage, conductor choices, cost, construction time, and ecological measures. Initial screening will consider nearby substations at compatible voltages. Broader searches and transformer options will test whether that screening misses useful connections. Reconductoring will follow existing branches. Its achievable capacity will reflect conductor, tower, substation, and outage limits. The advanced-conductor study by Chojkiewicz and colleagues will inform cost and capacity assumptions \citep{chojkiewicz2024}.

Several routes will be considered for the same endpoints. This gives the ecological objective a choice of corridors. Binding exclusions will apply in every case. Additional habitat protection will be varied explicitly. All objectives will use the same set of candidate routes where possible. Suitability scores will be converted to dollars only where calibration supports that conversion. Tribal lands will receive separate treatment based on applicable rights and restrictions.

\section{Stage 1: Initial zonal Temoa runs}

Temoa will estimate additions and retirements of generation and storage. It will also provide generation, demand, and transfers between zones for each policy and load case. A least-cost run will establish the reference. State requirements will follow the relevant legal boundaries. If a Temoa zone crosses a state or planning-region boundary, the model will use separate policy accounting or divide the zone.

These regional investments will provide the starting plan for the nodal model. Three comparisons will test how much they constrain the results. The first will fix additions by zone. The second will allow limited changes and include their costs. The third will allow broader changes on a smaller test network. All three will begin with the same Temoa scenario. Annual policy requirements will be checked again after nodal dispatch. Generation by technology, imports, emissions, and curtailment will be compared with Temoa's results.

\section{Stage 2: Required DC validation and expansion}

The DC model will choose generation and storage locations, flexible load sites, and transmission upgrades. It will also choose when investments enter service. Hourly dispatch will test whether each plan can serve demand. Existing assets and committed projects will stay fixed except in cases that explicitly test retirement or cancellation. Regional additions will follow the selected treatment of the Temoa plan.

\begin{enumerate}[leftmargin=*,itemsep=4pt]
\item \textbf{Map and diagnose.} Place the Temoa investments under each siting rule and solve nodal dispatch. Record overloads, curtailment, unmet demand, policy compliance, and costs before upgrades.
\item \textbf{Choose sites and upgrades.} Select generation and load sites, new lines, reconductoring, and transformer upgrades. Apply budgets, construction dates, power balances, generator limits, storage schedules, and network limits.
\item \textbf{Check operation.} Test the plan on separate hours and weather cases. Screen selected single-line and equipment outages. Add difficult cases to the investment model. Unserved energy will have an explicit limit and penalty.
\item \textbf{Update and repeat.} Update electrical parameters when upgrades change the network. Repeat the investment and dispatch steps until the operational, policy, and numerical requirements pass, or a stated computing limit is reached. Report remaining violations and the solver's gap from its best bound.
\end{enumerate}

Reconductoring assumptions will specify both capacity ratings and changes in resistance and reactance. New circuits will change how power flows through the network. Small test cases will check these updates. Tower, transformer, and substation limits will also constrain the gains from a conductor upgrade \citep{neumann2022,chojkiewicz2024,wu2026}.

Benders decomposition may help split investment choices from dispatch calculations. It will be used where the mathematical structure supports valid information exchange between those problems. Smaller problems solved together, or by testing all available options, will provide checks. Simpler upgrade rules will provide comparisons, such as choosing the largest congestion reduction per dollar. The study will report their costs and remaining violations alongside those of the investment model.

\section{Stage 3: Optional AC OPF validation and repair}

\textbf{The AC stage is optional.} Selected DC plans will be checked for voltage, reactive power, losses, and equipment limits. MATPOWER or another available nonlinear solver will provide a baseline. Equivalent-circuit and homotopy methods will also be explored where available \citep{pandey2021}. Failed solves will be reported as unresolved cases. These steady-state checks will assess operation at the tested conditions.

Where a DC plan fails an AC check, the study will compare possible repairs. These may include moving flexible generation or load, choosing another route or conductor, upgrading another line, or adding transformer or reactive-power support. Each change will be tested under the same operating conditions. Costs, regional totals, resource limits, project commitments, and policy requirements will remain part of the comparison. Changes beyond the allowed regional additions will return to the Temoa and DC stages.

Initial checks will cover high demand, high transfers, low renewable output, and periods of high renewable exports. Storage and generator schedules will first come from the DC model. Those schedules will be reconsidered if they cause an AC failure. Each accepted repair will be checked again. Results will report the cases that pass, added costs, moved projects, and changes in the ranking of plans \citep{ghaddar2017,booth2026}.

\section{Objectives, health, and ecological outcomes}

Every objective will face the same binding laws and reliability requirements. The economic case will minimize investment and operating costs over time, including stated reliability penalties. Ecological cases will minimize disturbance within a cost budget, or minimize cost within a disturbance limit. Health cases will do the same for damages from PM$_{2.5}$. Combined cases will vary the health and ecological limits.

Let $C(x)$ be system cost over time, $E(x)$ an ecological measure, and $H(x)$ health damages for a set of investments and locations $x$. After finding the least-cost value $C^*$, one ecological comparison is
\begin{equation}
\min_{x\in\mathcal{F}} E(x)
\quad\text{subject to}\quad C(x)\leq(1+\epsilon)C^*,
\end{equation}
where $\mathcal{F}$ contains the network, policy, siting, and reliability requirements. The parameter $\epsilon$ sets the allowed cost increase. Health and combined cases will use corresponding limits. Cost and health values will be discounted consistently. Budgets, ecological measures, and monetary values will be stated before the main comparison.

Ecological results will include new corridor length, disturbed area, and overlap with sensitive or protected habitat. Habitat weights and fragmentation measures will be used where data support them. Reconductoring will include its construction and outage effects. These measures will support comparisons of plans and routes.

Plant dispatch will be used to estimate CO$_2$, SO$_2$, NO$_x$, and primary particulate emissions where data are available. Historical emissions monitoring will help check the modeled emissions. InMAP will estimate changes in annual PM$_{2.5}$ exposure and health damages. The existing AP4 method will provide a comparison \citep{tessum2017,goodkind2019}. Downwind populations outside PJM, New York, and New England will be included. Existing plants will retain their known coordinates. New thermal plants will use their candidate sites and stated stack assumptions.

The investment model may use precomputed estimates of damage per unit of emissions. Final plans will then receive the same detailed health evaluation. The study will vary emissions rates, weather, population, exposure response, and monetary values. It will check for overlap between policy-compliance savings and monetized health gains. County and demographic results will accompany regional totals.

\section{Validation and expected contribution}

Paired runs will use the same demand, weather, technology costs, and candidate projects. They will change the objective or siting rule. The comparison will track the regional plan, its initial nodal operation, DC upgrades, and optional AC repairs. Cases with fixed and flexible regional additions will show whether differences come from location or the amount built.

Results will include reconductored line length and branch capacity changes, new routes, moved generation and load, costs, curtailment, unserved energy, emissions, health damages, and ecological measures. Transfer capability will be evaluated through network operation. The study will also compare plans with similar costs to see whether they depend on the same investments.

Historical checks will compare generation, curtailment, monitored emissions, and congestion for PJM, NYISO, and ISO-NE where records permit. Separate years will be used to fit assumptions and test the model. Regional generation and energy balances will be checked before comparing policy cases. The study will also test how its results change with network size and assumptions about neighboring systems.

The study asks whether plans with similar costs differ in location and harm, whether health and ecological objectives change the choice between reconductoring and new lines, and how much siting assumptions affect those conclusions. The core study will include Temoa scenarios, checked geographic candidates, DC siting and expansion, separate hourly validation, and comparisons across the three objectives in PJM, New York, and New England. AC checks will remain optional. Inputs, siting rules, routes, investments, solver records, and unresolved cases will be saved with their sources.
'''
chapter.write_text(opening + revised)

bib = Path('latex/bibs/proposed-research.bib')
entries = r'''
@article{chojkiewicz2024,
  author = {Chojkiewicz, Emilia and Paliwal, Umed and Abhyankar, Nikit and Baker, Casey and O'Connell, Ric and Callaway, Duncan and Phadke, Amol},
  title = {Accelerating Transmission Capacity Expansion by Using Advanced Conductors in Existing Right-of-Way},
  journal = {Proceedings of the National Academy of Sciences},
  year = {2024}, volume = {121}, number = {40}, pages = {e2411207121},
  doi = {10.1073/pnas.2411207121},
  url = {https://doi.org/10.1073/pnas.2411207121}
}
@misc{activsg70k2026,
  author = {{Texas A\&M University Electric Grid Test Case Repository}},
  title = {{ACTIVSg70k}: 70,000 Bus Synthetic Grid on Footprint of Eastern United States},
  howpublished = {Synthetic test network},
  url = {https://electricgrids.engr.tamu.edu/electric-grid-test-cases/activsg70k/},
  note = {Accessed December 6, 2026. Synthetic network; does not represent the actual regional grid}
}
'''
assert 'chojkiewicz2024,' not in bib.read_text()
bib.write_text(bib.read_text() + entries)

intro = Path('latex/chapters/introduction.tex')
s = intro.read_text()
old = r'Existing Texas DC-OPF work in Chapter \ref{ch:threepillars} provides a methods benchmark; a Western interconnection application will evaluate the policy mechanisms within their actual jurisdiction.'
new = r'The proposed study will focus on PJM, New York, and New England in the Eastern Interconnection. PJM will be the starting region. Connections to neighboring systems will be retained to represent imports and exports.'
assert old in s
intro.write_text(s.replace(old, new))

timeline = Path('latex/chapters/timeline.tex')
s = timeline.read_text().replace('2027--2045', '2027--2047')
s = s.replace('1 & Audit the Texas pipeline; resolve or disclose curtailment/target issues; use a separate historical validation year. & Baseline discrepancies quantified and acceptable.', '1 & Build the PJM baseline. Map buses, state policies, demand, and generation. Check results against a separate historical year. & Regional boundaries, energy balances, and baseline errors checked.')
s = s.replace('add linked periods toward 2045', 'link investment periods through 2047')
s = s.replace('3 & Rebuild the environmental raster; validate bus/substation joins; construct generation/load sites, routed lines, and conductor options. & Geographic checks and source provenance pass; legacy costs excluded.', '3 & Build geographic layers for PJM, New York, and New England. Check bus and substation links. Define sites, routes, and conductor options. & Coordinates, protected areas, and data sources checked.')
s = s.replace('4 & Implement DC siting and expansion on Texas, then the jurisdictionally appropriate Western case. & Investment and operational checks pass; remaining gaps documented.', '4 & Implement DC siting and expansion for PJM, then NYISO and ISO-NE. Retain connections to neighboring systems. & Investment and operating checks pass; remaining gaps recorded.')
timeline.write_text(s)
print('Revised the study from scope onward; added reconductoring and Eastern network sources; aligned introduction and timeline.')
