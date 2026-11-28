"""
Council decarbonisation guides: the estate challenge (the hub page), net zero
targets, funding routes, long-term energy partnerships, delivery models, heat
networks and zoning, solar on council buildings, and the building type pages
(schools, leisure centres, civic offices, libraries and community buildings,
depots and fleet, street lighting, council housing).

Written for council energy, property, estates and climate teams: plain words,
terms explained on first use, every figure sourced and dated. Policy and
funding change quickly, so REVIEW EVERY SIX MONTHS, and straight away when a
funding round opens or closes. CHECKED is when the sources were last read.

Nothing here is government guidance. Pages link to the published sources.
Public partnership examples (Bristol City Leap, Coventry, Brighton & Hove,
Oldham, Hull) use published sources only. Vary the order they appear in.
"""
from kit import long_date, photo
from pages_guides import GUIDES, HOME, TYPES, guide_page

CHECKED = '2026-11-28'


def srcs(items):
    return ('<div class="sources"><h2 id="sources">Sources</h2>'
            f'<p class="help">Checked {long_date(CHECKED)}.</p><ol>'
            + ''.join(f'<li><a href="{u}" rel="noopener">{t}</a></li>' for t, u in items) + '</ol></div>')


INDEPENDENT = ('<div class="note"><strong>Independent guidance.</strong> City Energy Partnerships is not part of, or endorsed by, '
               'any government department, Great British Energy, Salix or Local Partnerships. We summarise published policy and link to it. '
               "Check the source and your own council's policies before relying on it.</div>")

# ── Sources ────────────────────────────────────────────────────────────
S = {
    'psds': ('Salix Finance: Public Sector Decarbonisation Scheme update', 'https://www.salixfinance.co.uk/news/public-sector-decarbonisation-scheme'),
    'psds4': ('Salix Finance: Phase 4 Public Sector Decarbonisation Scheme, project criteria',
              'https://salixfinance.co.uk/phase-4-public-sector-decarbonisation-scheme-project-criteria'),
    'lpp': ('GOV.UK: Local Power Plan (February 2026)', 'https://www.gov.uk/government/publications/local-power-plan/local-power-plan-accessible-webpage'),
    'lpplaunch': ('GOV.UK: Community energy investment to build community wealth and power (February 2026)',
                  'https://www.gov.uk/government/news/community-energy-investment-to-build-community-wealth-and-power'),
    'gbefund': ('GOV.UK: People\'s power projects to give more control over local energy (September 2026)',
                'https://www.gov.uk/government/news/peoples-power-projects-to-give-more-control-over-local-energy'),
    'gbemayor': ('GOV.UK: Great British Energy to cut energy bills for community facilities',
                 'https://www.gov.uk/government/news/great-british-energy-to-cut-energy-bills-for-community-facilities'),
    'gbe1': ('Great British Energy: first anniversary announcement (15 May 2026)', 'https://www.gbe.gov.uk/node/131'),
    'lnz': ('GOV.UK: Local net zero, central support for local authorities and communities (updated February 2026)', 'https://www.gov.uk/community-energy'),
    'nwf': ('National Wealth Fund: Regional Project Accelerator for local government',
            'https://www.nationalwealthfund.org.uk/news/national-wealth-fund-launches-new-regional-project-accelerator-local-government'),
    'nwfoffer': ('National Wealth Fund: Regional Project Accelerator offer (PDF)',
                 'https://www.nationalwealthfund.org.uk/media/f4ejsd5y/nwf-regional-project-accelerator-2283217992694332a6e0556257563263.pdf'),
    'nwfhull': ('National Wealth Fund: backs Hull city centre heat network',
                'https://www.nationalwealthfund.org.uk/news-and-publications/news/national-wealth-fund-backs-hull-city-centre-heat-network/'),
    'refit': ('Mayor of London: RE:FIT, the national carbon and energy performance contracting framework',
              'https://www.london.gov.uk/programmes-strategies/environment-and-climate-change/net-zero-energy/zero-carbon-accelerator/refit'),
    'lp': ('Local Partnerships: Energy Performance Contracting and RE:FIT 5', 'https://localpartnerships.gov.uk/2018/03/05/refit/'),
    'refiteir': ('Mayor of London: EIR response on the RE:FIT decarbonisation framework (July 2026)',
                 'https://www.london.gov.uk/who-we-are/governance-and-spending/sharing-our-information/foi-disclosure-log/eir-refit-decarbonisation-framework-jul-2026'),
    'hnz': ('GOV.UK: Heat network zoning (collection)', 'https://www.gov.uk/government/collections/heat-network-zoning'),
    'hnzresp': ('GOV.UK: Heat network zoning consultation 2023, summary of government response (January 2026)',
                'https://www.gov.uk/government/consultations/proposals-for-heat-network-zoning-2023/outcome/heat-network-zoning-consultation-2023-summary-of-government-response'),
    'hnzdeck': ('Department for Energy Security and Net Zero: Heat network zoning, overview of proposals (January 2026)',
                'https://assets.publishing.service.gov.uk/media/697876793fd50ac304b7979b/heat-network-zoning-proposals-overview-slidedeck.pdf'),
    'hnzflyer': ('GOV.UK: Heat networks and zoning flyer (January 2026)',
                 'https://www.gov.uk/government/publications/heat-network-zoning-promotional-resources/heat-networks-and-zoning-flyer-accessible-webpage'),
    'cov': ('Coventry City Council: Strategic Energy Partnership business plan summary',
            'https://www.coventry.gov.uk/strategic-energy-partnership-1/strategic-energy-partnership-business-plan-summary-2024/print'),
    'bh': ('Brighton & Hove City Council: Strategic Energy Partnership for Net Zero',
           'https://www.brighton-hove.gov.uk/net-zero/strategic-energy-partnership-net-zero'),
    'bcl': ('Bristol City Leap', 'https://www.bristolcityleap.co.uk/'),
    'bccleap': ('Bristol City Council: The energy service and Bristol City Leap',
                'https://www.bristol.gov.uk/council/policies-plans-and-strategies/energy-and-environment/the-energy-service'),
    'bclaward': ('Business Wire: Bristol City Leap award announcement (October 2024)', 'https://www.businesswire.com/news/home/20241023949039/en'),
    'bclvatt': ('Vattenfall: Vattenfall and Ameresco to develop low and zero-carbon heat networks in Bristol (2022)',
                'https://group.vattenfall.com/press-and-media/pressreleases/2022/vattenfall-and-ameresco-to-develop-extensive-low-and-zero-carbon-heat-network-in-the-city-of-bristol/'),
    'bclamrc': ('Ameresco: Bristol City Leap, UK', 'https://www.ameresco.com/portfolio-item/bristol-city-leap-uk/'),
    'refit5amrc': ('Ameresco: secures position on RE:FIT 5 framework', 'https://www.ameresco.com/ameresco-secures-position-on-refit-5-framework-uk/'),
    'refit5sse': ('SSE Energy Solutions: RE:FIT 5, turning public sector decarbonisation into action',
                  'https://www.sseenergysolutions.co.uk/re-fit-5-turning-public-sector-decarbonisation-into-action'),
    'oldham': ('Oldham Council: search for a partner to deliver its Green New Deal programme (30 March 2026)',
               'https://www.oldham.gov.uk/news/article/2915/oldham_council_launches_search_for_partner_to_deliver_56bn_green_new_deal_programme'),
    'spsf': ('Sport England: Swimming Pool Support Fund', 'https://sportengland.org/guidance-and-support/facilities-and-planning/swimming-pool-support-fund'),
    'spsf2': ('Sport England: Swimming Pool Support Fund helps facilities prepare for future (March 2024)',
              'https://www.sportengland.org/news-and-inspiration/swimming-pool-support-fund-helps-facilities-prepare-future'),
    'lgaleis': ('Local Government Association and ukactive: briefing for councils on rising energy costs in the leisure sector',
                'https://www.local.gov.uk/parliament/briefings-and-responses/briefing-note-councils-impact-rising-energy-costs-leisure-sector'),
    'ct': ('Carbon Trust: Local authority climate emergency, what\'s next?', 'https://www.carbontrust.com/news-and-events/news/local-authority-climate-emergency-whats-next'),
    'uk100': ('UK100: What makes a strong climate action plan (Climate Emergency UK)', 'https://uk100.org/blog/2023/01/what-makes-strong-climate-action-plan'),
    'lse': ('Grantham Research Institute, LSE: The Reform UK party\'s approach to climate change and net zero in local councils (March 2026)',
            'https://www.lse.ac.uk/granthaminstitute/wp-content/uploads/2026/03/Reform-UK-approach-to-climate-change-in-local-councils.pdf'),
    'ghg26': ('Department for Energy Security and Net Zero: Greenhouse gas reporting, conversion factors 2026',
              'https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026'),
    'scotdev': ('Salix Finance: Scottish Government opens clean heat fund for public sector', 'https://www.salixfinance.co.uk/news/scotland-clean-heat-fund'),
    'walesloan': ('Salix Finance: Wales Funding Programme', 'https://www.salixfinance.co.uk/loans/welsh-loans'),
}


class Refs:
    """Numbered references for one page, in the order first used."""
    def __init__(self, *keys):
        self.keys = list(keys)

    def __call__(self, *keys):
        return f'<sup><a href="#sources">{",".join(str(self.keys.index(k) + 1) for k in keys)}</a></sup>'

    def block(self):
        return srcs([S[k] for k in self.keys])


TOPIC = ('Decarbonisation', 'council-estate-decarbonisation.html')
PAGES = []

# ── THE HUB ────────────────────────────────────────────────────────────
r = Refs('psds', 'lpp', 'gbe1', 'nwf', 'refit', 'hnzresp', 'ghg26', 'lse', 'lgaleis', 'cov', 'bccleap')
PAGES.append(guide_page(
  'council-estate-decarbonisation.html',
  'Decarbonising a council estate: the challenge and where to start',
  'Decarbonising a council estate',
  "Hundreds of buildings, tight budgets, a funding landscape that's changed shape and a small team. Here's the challenge in one place, and a practical order to tackle it in.",
  'The decarbonisation challenge for UK council estates: buildings, heat, grid capacity, funding after PSDS, delivery capacity, and why it works best as one programme.',
  f'''
<p class="answer">A council estate is usually hundreds of buildings on dozens of contracts: schools, leisure centres, offices, libraries, depots, community halls and street lighting. Treated one building at a time, decarbonisation stalls on capacity and funding. Treated as one programme, the estate can be ranked from measured data, bundled into packages big enough to attract finance, and delivered at pace. The order that works: measure, cut waste, check electrical headroom, add generation where it pays, then replace fossil heat as plant reaches the end of its life.</p>
{INDEPENDENT}
{photo('board-review', 'A council property team reviewing an estate energy dashboard around a meeting table')}

<h2 id="why">Why it matters even if net zero isn't the headline</h2>
<p>Energy is one of the biggest controllable costs a council has. In leisure, energy is typically an operator's second biggest cost after staff, and leisure centres can make up as much as 40% of some councils' direct emissions.{r('lgaleis')} Some councils have withdrawn their climate targets since May 2025.{r('lse')} The case on this site doesn't depend on a target. Cutting waste, generating power on your own roofs and replacing failing boilers with cheaper-to-run heat saves money whatever the council's position on net zero.</p>

<h2 id="pressures">Five pressures at once</h2>
<h3>1. Too many buildings, too few people</h3>
<p>Most council energy teams are small. A programme of hundreds of feasibility studies, procurements and contracts is beyond them if every building is its own project. That's the single biggest reason estates stall.</p>
<h3>2. Funding has changed shape</h3>
<p>The Public Sector Decarbonisation Scheme (PSDS) funded a large share of council heat projects in England from 2020, but no further money is being committed beyond projects already awarded. Phase 4 projects run to March 2028.{r('psds')} Newer money is more targeted, such as Great British Energy's Local Power Plan, backed by up to £1 billion for local and community energy.{r('lpp')} Projects increasingly need to pay for themselves, using borrowing, energy performance contracts, power purchase agreements or long-term partnerships. See <a href="decarbonisation-funding.html">funding routes</a>.</p>
<h3>3. The grid connection</h3>
<p>Heat pumps replace gas with electricity, so a building's peak demand rises, usually in the coldest weeks. Leisure centres and civic offices often run closer to their agreed supply capacity than anyone realises, and upgrades can take years. See <a href="supply-capacity.html">supply capacity and headroom</a>.</p>
<h3>4. Heat networks are coming</h3>
<p>Heat network zoning will identify areas of England where heat networks are the lowest-cost low carbon heat, and certain buildings in a zone may have to connect. Government says it will support at least 10 of the biggest English towns and cities to set up zones soon after the regulations go live.{r('hnzresp')} Council buildings are often the anchor loads. See <a href="heat-networks.html">heat networks and zoning</a>.</p>
<h3>5. Falling grid carbon changes old answers</h3>
<p>The UK government's electricity carbon factor for 2026 reporting is about 0.13 kg CO₂e per kWh, down from 0.177 for 2025.{r('ghg26')} Every year electric heat looks better and gas looks worse, which changes the case for older gas CHP in leisure centres and offices.</p>

<h2 id="order">A practical order to work in</h2>
<ol>
<li><strong>Get the data.</strong> Most councils already have half-hourly readings for their larger buildings, through their supplier or energy bureau. See <a href="get-your-data.html">getting your data</a>.</li>
<li><strong>Rank the estate.</strong> Load every meter into the <a href="analyser/">analyser</a> and compare buildings of the same type side by side: base load, out-of-hours use, peaks against capacity and solar fit. See a <a href="example-council-estate-analysis.html">whole estate worked through</a>.</li>
<li><strong>Cut the waste first.</strong> Controls, timeclocks and setback fixes cost little and shrink everything you'll buy later, including heat pumps.</li>
<li><strong>Check headroom.</strong> Know which buildings can take a heat pump or EV chargers on their current connection, and which need an upgrade.</li>
<li><strong>Add generation where it pays.</strong> Solar on buildings that use their own output, such as leisure centres and depots, often pays back first.</li>
<li><strong>Replace fossil heat at end of life.</strong> Plan heat pumps or a heat network connection before boilers fail, so you aren't forced into a like-for-like gas replacement.</li>
<li><strong>Package it.</strong> Bundle buildings into programmes big enough to finance and procure once. See <a href="delivery-models.html">delivery models compared</a> and <a href="energy-partnerships.html">long-term energy partnerships</a>.</li>
</ol>
{photo('diagram-decarbonisation-route', 'Six steps to lower-carbon buildings: measure energy, optimise controls, improve fabric, electrify heat, add renewables where suitable, and monitor performance')}

<h2 id="programme">Why one programme beats 200 projects</h2>
{photo('diagram-estate-programme', 'Libraries, community halls and leisure centres grouped into a single delivery programme, giving greater value, consistent standards, simpler delivery, lower running cost and reduced emissions')}
<p>A single building rarely justifies the cost of a feasibility study, a procurement and a contract. A programme does. Bundling lets strong paybacks (lighting, controls, solar) carry harder measures (heat pumps, fabric). It gives a lender or partner a pipeline worth pricing. And it means your team procures once and manages one relationship, not dozens. Frameworks like RE:FIT, energy performance contracts and long-term partnerships all exist to make that possible.{r('refit')} Some councils have gone furthest with a single long-term partner: Coventry City Council with its 15-year Strategic Energy Partnership,{r('cov')} and Bristol City Council with Bristol City Leap, its 20-year partnership with Ameresco and Vattenfall Heat UK.{r('bccleap')} The National Wealth Fund also lends to local authorities for strategically important projects.{r('nwf')}</p>
{r.block()}''',
  [('why', "Why it matters even if net zero isn't the headline"), ('pressures', 'Five pressures at once'), ('order', 'A practical order to work in'),
   ('programme', 'Why one programme beats 200 projects'), ('sources', 'Sources')],
  [('Where should a council start with decarbonising its estate?',
    'With the half-hourly data it already has. Ranking every metered building by base load, out-of-hours use, peak against capacity and solar fit shows where the quick savings are and which buildings are ready for heat pumps, before any money is spent on surveys.'),
   ('Is PSDS still open to councils?',
    'In England, no new funding is being committed beyond projects already awarded. Phase 4 projects remain funded until 31 March 2028. Other routes now matter more: borrowing, the National Wealth Fund, Great British Energy, energy performance contracts and partnerships.'),
   ('Does this only matter for councils with a net zero target?',
    'No. Cutting waste, generating your own electricity and replacing failing boilers with cheaper-to-run heat saves money whatever a council\'s climate policy.')],
  [('energy-partnerships.html', 'Long-term energy partnerships', 'Treating the estate as one programme, with one partner.'),
   ('decarbonisation-funding.html', 'Funding routes', 'After PSDS: Great British Energy, borrowing and the National Wealth Fund.'),
   ('building-types.html', 'Building types', 'What to look for in schools, leisure centres, offices and depots.')],
  'The council estate decarbonisation challenge: buildings, heat, grid capacity, funding after PSDS and delivery capacity, and a practical order to tackle it.',
  crumbs=[HOME, TOPIC], section='Guides'))

# ── LONG-TERM ENERGY PARTNERSHIPS ──────────────────────────────────────
r = Refs('bccleap', 'bclaward', 'bclvatt', 'bcl', 'cov', 'bh', 'oldham', 'refit', 'lp', 'refit5amrc', 'refit5sse', 'nwf')
PAGES.append(guide_page(
  'energy-partnerships.html',
  'Long-term energy partnerships for councils: how they work',
  'Long-term energy partnerships',
  "Some councils now procure one long-term partner to develop, finance and deliver decarbonisation across the whole estate and the wider city. Here's how the model works, what it's good at and where it goes wrong.",
  'How long-term strategic energy partnerships between councils and private partners work: scope, governance, finance, social value, benefits and the risks to manage.',
  f'''
<p class="answer">A long-term energy partnership is a contract, often 10 to 20 years, in which a council appoints one private partner to originate, develop, finance and deliver energy and decarbonisation projects across its estate and often the wider area. It suits councils with a big pipeline and a small team: one procurement replaces dozens. It works when the council keeps control of priorities, pipeline and reporting, and goes wrong when the pipeline is assumed rather than real.</p>
{INDEPENDENT}

<h2 id="what">What it is</h2>
<p>Instead of procuring each project, the council procures a partner once, with a shared business plan and a pipeline of opportunities. Projects are then developed and contracted under that umbrella as they become viable. Scope typically covers some or all of: council building retrofit, solar and storage, heat networks, EV charging, street lighting, domestic retrofit and community energy.</p>
<p>The model is spreading. In January 2023 Bristol City Council entered Bristol City Leap, a 20-year strategic partnership with Ameresco and Vattenfall Heat UK.{r('bccleap')} It aims to attract £1 billion of investment over the partnership's life, with at least £424 million committed by 2027.{r('bclaward')} Vattenfall Heat UK took on the council's existing heat networks and plans new ones serving the equivalent of around 90,000 homes,{r('bclvatt')} and the partnership also covers renewables, domestic retrofit, business decarbonisation and EV charging.{r('bcl')} Coventry City Council runs a 15-year Strategic Energy Partnership with a private energy company.{r('cov')} Brighton & Hove City Council has been exploring a Strategic Energy Partnership through market engagement,{r('bh')} and Oldham Council launched a search for a long-term Strategic Energy Partner for its Green New Deal in March 2026.{r('oldham')}</p>

<h2 id="good">What it's good at</h2>
<ul>
<li><strong>Capacity.</strong> The partner brings engineers, project managers, commercial and funding expertise a council couldn't hire for itself.</li>
<li><strong>Finance.</strong> A partner with a balance sheet, or access to investors, can fund projects that pay back from savings or sales of power, so the council isn't the only source of capital.</li>
<li><strong>Pace.</strong> Projects go from idea to contract without a fresh procurement each time.</li>
<li><strong>Bundling.</strong> Strong-payback projects can carry harder ones, and small buildings can ride along with big ones.</li>
<li><strong>Social value.</strong> Long contracts can carry real commitments on local jobs, apprenticeships, supply chain and community benefit.</li>
</ul>

<h2 id="risks">Where it goes wrong</h2>
<ul>
<li><strong>A pipeline on paper.</strong> If the business case rests on projects that turn out to be unviable, everyone's expectations, and any reported figures, are wrong from day one. Test the pipeline with measured data before you sign.</li>
<li><strong>Price targets that don't match reality.</strong> A council target price for power or heat that the market can't meet will stall projects. Agree how prices are tested and benchmarked.</li>
<li><strong>Losing the best projects.</strong> Be clear what happens when the partner declines a project: can the council or a community group take it on, and on what terms?</li>
<li><strong>Slow governance.</strong> Too many boards and too little delegated authority makes the partnership reactive. Keep decisions simple and close to the work.</li>
<li><strong>Under-resourcing the client side.</strong> The council still needs people who can set priorities, check proposals and hold the partner to account.</li>
<li><strong>Social value imbalance.</strong> Make obligations two-way. If the partner over-delivers on commitments while the council's side of the pipeline doesn't materialise, the relationship sours.</li>
</ul>

<h2 id="compare">Partnership or framework?</h2>
<p>A framework such as RE:FIT gives you a pre-procured route to an energy services company for a defined package of buildings, with guaranteed savings.{r('refit')} Providers on RE:FIT 5 include SSE Energy Solutions and Ameresco.{r('refit5sse', 'refit5amrc')} Outside London, Local Partnerships looks after RE:FIT 5 and helps councils use it.{r('lp')} A partnership goes further: a wider scope, a longer horizon and a shared plan to originate new projects. Many councils start with a framework call-off for their buildings and move to a partnership when the pipeline is big enough. See <a href="delivery-models.html">delivery models compared</a>.</p>

<h2 id="ready">Signs you're ready</h2>
<ul>
<li>You know your estate: every metered building ranked from measured data, not floor area estimates.</li>
<li>You have a pipeline worth tens of millions, not a handful of projects.</li>
<li>Members back a long-term approach and understand the trade-off between control and pace.</li>
<li>You can resource a small, senior client team to run it.</li>
<li>You've talked to potential lenders, such as the National Wealth Fund, about the finance mix.{r('nwf')}</li>
</ul>
{r.block()}''',
  [('what', 'What it is'), ('good', "What it's good at"), ('risks', 'Where it goes wrong'), ('compare', 'Partnership or framework?'),
   ('ready', "Signs you're ready"), ('sources', 'Sources')],
  [('What is a strategic energy partnership?',
    'A long-term contract, often 10 to 20 years, in which a council appoints one private partner to develop, finance and deliver energy and decarbonisation projects across its estate and area, under a shared business plan.'),
   ('How long do council energy partnerships last?',
    'Typically 10 to 20 years. Coventry\'s Strategic Energy Partnership runs for 15 years; Bristol City Leap, between Bristol City Council, Ameresco and Vattenfall Heat UK, runs for 20.'),
   ('What is Bristol City Leap?',
    'A 20-year strategic partnership that Bristol City Council entered in January 2023 with Ameresco and Vattenfall Heat UK. It aims to attract £1 billion of investment over its life, with at least £424 million committed by 2027, across heat networks, renewables, energy efficiency and EV charging.'),
   ('What is the biggest risk in an energy partnership?',
    'A pipeline that exists on paper but not in practice. Test the opportunities with measured data and realistic prices before signing, and agree what happens to projects the partner declines.')],
  [('delivery-models.html', 'Delivery models compared', 'Projects, frameworks, EPCs, PPAs and partnerships side by side.'),
   ('council-estate-decarbonisation.html', 'The council estate challenge', 'Why one programme beats 200 projects.'),
   ('decarbonisation-funding.html', 'Funding routes', 'Where the money comes from now.')],
  'How long-term strategic energy partnerships between councils and private partners work, what they are good at and the risks to manage.',
  crumbs=[HOME, ('Partnerships', 'energy-partnerships.html')], section='Guides'))

# ── DELIVERY MODELS ────────────────────────────────────────────────────
r = Refs('refit', 'lp', 'refiteir', 'refit5amrc', 'refit5sse', 'psds4', 'nwfoffer', 'oldham', 'cov', 'bccleap')
PAGES.append(guide_page(
  'delivery-models.html',
  'Council decarbonisation delivery models compared',
  'Delivery models compared',
  "Single projects, frameworks, energy performance contracts, power purchase agreements and long-term partnerships each suit a different estate. Here's how they compare.",
  'Ways for councils to deliver building decarbonisation: single projects, frameworks, energy performance contracts (RE:FIT), PPAs and long-term partnerships compared.',
  f'''
<p class="answer">The right model depends on how many buildings you're tackling, who carries the risk and where the money comes from. Single projects suit a one-off. Frameworks save procurement time. Energy performance contracts guarantee the savings. Power purchase agreements fund solar without capital. Long-term partnerships cover the most ground but need the most governance.</p>
{INDEPENDENT}

<div class="table-wrap"><table><thead><tr><th>Model</th><th>Best for</th><th>Who funds it</th><th>Who carries performance risk</th><th>Watch out for</th></tr></thead><tbody>
<tr><td>Single project, open procurement</td><td>One building or one measure</td><td>Council capital or grant</td><td>Council</td><td>Procurement effort per project; no bundling</td></tr>
<tr><td>Framework call-off</td><td>A defined package, procured quickly</td><td>Council, grant or borrowing</td><td>Depends on the contract</td><td>Check the framework's scope and fees fit your package</td></tr>
<tr><td>Energy performance contract (for example RE:FIT)</td><td>Multi-building retrofit with guaranteed savings</td><td>Council or borrowing, repaid from savings</td><td>Contractor, for the guaranteed savings</td><td>Measurement and verification has to be robust</td></tr>
<tr><td>Power purchase agreement (PPA)</td><td>Solar on buildings that use their output</td><td>Third-party funder</td><td>Funder, for generation</td><td>Long terms; price, end-of-term and roof access clauses</td></tr>
<tr><td>Long-term strategic partnership (for example Oldham's planned partner, Coventry, Bristol City Leap)</td><td>A big pipeline across estate and area</td><td>Mix: partner, council, lenders, grants</td><td>Shared, project by project</td><td>Governance, a real pipeline and client-side capacity</td></tr>
</tbody></table></div>

<h2 id="refit">Energy performance contracts and RE:FIT</h2>
<p>In an energy performance contract, an energy services company designs and installs a package of measures and guarantees the savings. If the savings fall short, the contractor makes up the difference. RE:FIT is the national framework for this in the UK public sector. RE:FIT 5 runs from 2026 to 2030.{r('refit')} Outside Greater London, Local Partnerships is the custodian and helps councils procure a partner through it.{r('lp')} RE:FIT is a procurement route, not a fund: it doesn't allocate money to projects.{r('refiteir')} Appointed providers include Ameresco and SSE Energy Solutions, among others.{r('refit5amrc', 'refit5sse')}</p>

<h2 id="ppa">Power purchase agreements</h2>
<p>A funder owns and maintains a solar system on your roof or land, and you buy the electricity it generates at an agreed price for a long term. It needs no capital, but it only works when the building uses most of what the system generates. That's why measuring the share you'd use from half-hourly data matters. See <a href="solar.html">sizing solar from half-hourly data</a> and <a href="paying-for-solar.html">paying for solar</a>.</p>

<p>Examples of the partnership model include Oldham Council's search for a Strategic Energy Partner,{r('oldham')} Coventry's 15-year partnership{r('cov')} and Bristol City Leap, Bristol City Council's 20-year partnership with Ameresco and Vattenfall Heat UK.{r('bccleap')} See <a href="energy-partnerships.html">long-term energy partnerships</a>.</p>

<h2 id="value">Judging value</h2>
<p>Whichever route you use, compare options on cost per tonne of carbon saved over a project's life, alongside payback. For reference, PSDS Phase 4 capped grant at £510 per tonne of CO₂e saved over a project's life.{r('psds4')} For borrowing, the National Wealth Fund offers local authorities lending at gilts plus 40 basis points for strategically important projects.{r('nwfoffer')}</p>
{r.block()}''',
  [('refit', 'Energy performance contracts and RE:FIT'), ('ppa', 'Power purchase agreements'), ('value', 'Judging value'), ('sources', 'Sources')],
  [('What is RE:FIT?',
    'The national public sector framework for energy performance contracting. RE:FIT 5 runs from 2026 to 2030. It is a procurement route to energy services companies that guarantee savings, not a source of funding.'),
   ('What is an energy performance contract?',
    'A contract in which a provider designs and installs energy saving measures and guarantees the savings they will deliver. If the savings fall short, the provider pays the difference.'),
   ('Can councils get solar without capital?',
    'Yes, through a power purchase agreement, where a funder owns the system and the council buys its electricity. It works best on buildings that use most of the output, such as leisure centres.')],
  [('energy-partnerships.html', 'Long-term energy partnerships', 'The widest model, and how to make it work.'),
   ('decarbonisation-funding.html', 'Funding routes', 'Grants, borrowing and the National Wealth Fund.'),
   ('proving-savings.html', 'Proving a saving worked', 'Measurement and verification in plain words.')],
  'Council decarbonisation delivery models compared: single projects, frameworks, energy performance contracts and RE:FIT, PPAs and long-term partnerships.',
  crumbs=[HOME, ('Partnerships', 'energy-partnerships.html'), ('Delivery models compared', 'delivery-models.html')], section='Guides'))

# ── FUNDING ────────────────────────────────────────────────────────────
r = Refs('psds', 'psds4', 'lpp', 'lpplaunch', 'gbefund', 'gbemayor', 'gbe1', 'nwf', 'nwfoffer', 'nwfhull', 'bclaward', 'cov', 'lnz', 'spsf', 'scotdev', 'walesloan')
PAGES.append(guide_page(
  'decarbonisation-funding.html',
  'Decarbonisation funding for councils after PSDS',
  'Funding routes for councils',
  "PSDS isn't taking new projects, so councils are piecing together grants, borrowing and private finance. Here's what's available and how it fits together.",
  'Funding for council building decarbonisation: PSDS status, Great British Energy and the Local Power Plan, National Wealth Fund lending, PWLB, PPAs and devolved schemes.',
  f'''
<p class="answer">In England, the Public Sector Decarbonisation Scheme isn't funding new projects beyond those already awarded, and Phase 4 runs to March 2028.{r('psds')} The main new public money is Great British Energy's Local Power Plan, backed by up to £1 billion for local and community energy through grants and loans.{r('lpp')} Most council programmes now combine a little grant with borrowing, energy performance contracts, power purchase agreements or a long-term partner's finance.</p>
{INDEPENDENT}

<h2 id="psds">PSDS: delivering what's already awarded</h2>
<p>PSDS has paid for heat pumps, insulation, LED lighting, solar and controls across the public sector since 2020. Government has confirmed no further funding beyond projects already awarded. Those projects remain funded, with Phase 4 running until 31 March 2028.{r('psds')} Phase 4 also set a maximum grant of £510 per tonne of CO₂e saved over a project's life, a useful yardstick for any future project.{r('psds4')}</p>

<h2 id="gbe">Great British Energy and the Local Power Plan</h2>
<p>Published in February 2026, the Local Power Plan commits up to £1 billion from Great British Energy over the Spending Review period, through grants and loans, to local authorities and community energy groups.{r('lpplaunch')} In September 2026 Great British Energy launched £30 million as a first instalment, including a Community Fund and a Partnerships Grant for joint projects between councils and community groups.{r('gbefund')} Mayoral authorities have shared £10 million for solar, batteries and EV chargers on public buildings such as libraries, fire stations, care homes and community centres.{r('gbemayor')} Great British Energy has also funded solar on schools and NHS sites.{r('gbe1')} Rounds have had short windows, so councils with surveyed, ready-to-go buildings are best placed.</p>

<h2 id="borrow">Borrowing</h2>
<p>Many council schemes that save energy can repay borrowing from the savings. As well as the Public Works Loan Board, the National Wealth Fund has £4 billion of lending capacity for local authorities across the UK, aimed at complex, strategically important projects.{r('nwf')} It offers lending at gilts plus 40 basis points, alongside advisory support.{r('nwfoffer')} It has backed council heat networks, such as Hull's city centre scheme.{r('nwfhull')}</p>

<h2 id="private">Private finance</h2>
<p>Power purchase agreements fund solar without capital. Energy performance contracts guarantee savings that can service borrowing. Long-term partners can bring their own finance and investors: Bristol City Leap, Bristol City Council's partnership with Ameresco and Vattenfall Heat UK, aims to attract £1 billion of investment over 20 years,{r('bclaward')} and Coventry's 15-year Strategic Energy Partnership works on a similar principle.{r('cov')} See <a href="delivery-models.html">delivery models compared</a>.</p>

<h2 id="support">Free support</h2>
<p>In England, the Local Net Zero Hubs help councils develop projects and attract investment, and the Local Net Zero Accelerator Programme supports councils to bring in private finance.{r('lnz')}</p>

<h2 id="leisure">Leisure and pools</h2>
<p>The Swimming Pool Support Fund put £80 million into council pools in England in two phases. Phase II paid for capital measures that cut energy use, such as pool covers, solar and new heating.{r('spsf')} Watch for any successor scheme.</p>

<h2 id="devolved">Scotland and Wales</h2>
<p>In Scotland, Salix runs public sector clean heat funding for the Scottish Government.{r('scotdev')} In Wales, the Wales Funding Programme, run by Salix for the Welsh Government, offers finance to public bodies.{r('walesloan')} See the full guides for <a href="scotland-council-decarbonisation.html">Scotland</a> and <a href="wales-council-decarbonisation.html">Wales</a>.</p>

<h2 id="ready">Be ready before the round opens</h2>
<p>The <a href="funding-tracker.html">funding tracker</a> lists what's open, closed and expected, checked every month. Funding rounds reward councils that already know which buildings they'd put forward, with data to back the case. Rank your estate now so you can move when a window opens. The <a href="analyser/">analyser</a> gives you the evidence: base load, out-of-hours use, headroom and solar fit for every metered building.</p>
{r.block()}''',
  [('psds', "PSDS: delivering what's already awarded"), ('gbe', 'Great British Energy and the Local Power Plan'), ('borrow', 'Borrowing'),
   ('private', 'Private finance'), ('support', 'Free support'), ('leisure', 'Leisure and pools'), ('devolved', 'Scotland and Wales'),
   ('ready', 'Be ready before the round opens'), ('sources', 'Sources')],
  [('Is PSDS funding still available for councils?',
    'No new projects are being funded in England. Projects already awarded remain funded, with Phase 4 running until 31 March 2028.'),
   ('What is the Local Power Plan?',
    'A Great British Energy and government plan, published in February 2026 and backed by up to £1 billion over the Spending Review period, to fund local and community clean energy through grants and loans, with local authorities as key partners.'),
   ('Does the National Wealth Fund lend to councils?',
    'Yes. It has £4 billion of lending capacity for local authorities across the UK, for strategically important projects, at gilts plus 40 basis points, alongside advisory support.')],
  [('delivery-models.html', 'Delivery models compared', 'How funding and delivery fit together.'),
   ('energy-partnerships.html', 'Long-term energy partnerships', 'Bringing a partner\'s finance to the estate.'),
   ('solar-on-council-buildings.html', 'Solar on council buildings', 'Often the first project to pay back.')],
  'Funding routes for council building decarbonisation after PSDS: Great British Energy and the Local Power Plan, National Wealth Fund, borrowing, PPAs and devolved schemes.',
  crumbs=[HOME, TOPIC, ('Funding routes', 'decarbonisation-funding.html')], section='Guides'))

# ── NET ZERO TARGETS ───────────────────────────────────────────────────
r = Refs('ct', 'uk100', 'lse', 'ghg26')
PAGES.append(guide_page(
  'council-net-zero-targets.html',
  'Council net zero targets and climate action plans',
  'Council net zero targets',
  'Most councils set targets for their own operations after declaring a climate emergency. Here is what those targets usually cover, and how estate data turns a target into a plan.',
  'Council net zero targets: climate emergency declarations, own-estate and area-wide targets, what they cover, and how estate energy data turns a target into a plan.',
  f'''
<p class="answer">Most UK councils declared a climate emergency from 2019, and many set a net zero target for their own operations, often 2030, with a later target for the wider area. Buildings, street lighting and fleet usually make up most of a council's own emissions, so a credible plan starts with knowing what each building uses and when.</p>
{INDEPENDENT}

<h2 id="declarations">Declarations and targets</h2>
<p>By late 2019, 261 of the UK's 408 principal local authorities had declared a climate emergency, many with net zero targets for their own operations as early as 2030.{r('ct')} Climate Emergency UK reported that 327 councils had published a climate action plan.{r('uk100')} The UK Climate Change Committee has said up to a third of local emissions are within the scope and influence of local authorities.{r('uk100')}</p>
<p>Targets aren't universal or fixed. Some councils have withdrawn their climate targets since May 2025.{r('lse')} Whatever your council's position, the energy bill is real, and most of what cuts carbon on an estate also cuts cost.</p>

<h2 id="scope">What an own-estate target usually covers</h2>
<ul>
<li><strong>Buildings:</strong> gas and oil for heating, and electricity, across offices, schools, leisure, libraries and depots.</li>
<li><strong>Street lighting:</strong> often one of the biggest single electricity loads a council has.</li>
<li><strong>Fleet:</strong> refuse vehicles, vans and pool cars.</li>
<li><strong>Sometimes:</strong> outsourced services such as leisure operators, and maintained schools.</li>
</ul>

<h2 id="carbon">Electricity carbon is falling fast</h2>
<p>The UK government's electricity conversion factor for 2026 reporting is about 0.13 kg CO₂e per kWh, down from 0.177 for 2025.{r('ghg26')} So switching heat from gas to electricity cuts more carbon each year, and estates that cut gas will see their reported emissions fall faster than those that only cut electricity.</p>

<h2 id="plan">From target to plan</h2>
{photo('diagram-clear-path', 'A phased path to lower-carbon buildings: measure, optimise controls, improve fabric, electrify heat, add renewables and monitor')}
<p>A target becomes a plan when every building has a measured baseline, a list of measures, a cost and a date. Half-hourly data gives the baseline, shows the waste and tells you which buildings can take heat pumps on their current connection. Load the estate into the <a href="analyser/">analyser</a> to start.</p>
{r.block()}''',
  [('declarations', 'Declarations and targets'), ('scope', 'What an own-estate target usually covers'), ('carbon', 'Electricity carbon is falling fast'),
   ('plan', 'From target to plan'), ('sources', 'Sources')],
  [('How many councils have declared a climate emergency?',
    'Most. By late 2019, 261 of the UK\'s 408 principal local authorities had declared one, and Climate Emergency UK has since reported 327 councils with a published climate action plan. Some councils have since withdrawn targets.'),
   ('What does a council own-estate net zero target cover?',
    'Usually buildings, street lighting and fleet, and sometimes outsourced services such as leisure operators and maintained schools.')],
  [('council-estate-decarbonisation.html', 'The council estate challenge', 'Where to start, in order.'),
   ('building-types.html', 'Building types', 'What to look for in each kind of building.'),
   ('decarbonisation-funding.html', 'Funding routes', 'Paying for the plan.')],
  'Council net zero targets: climate emergency declarations, what own-estate targets cover, and how half-hourly data turns a target into a plan.',
  crumbs=[HOME, TOPIC, ('Net zero targets', 'council-net-zero-targets.html')], section='Guides'))

# ── HEAT NETWORKS ──────────────────────────────────────────────────────
r = Refs('hnz', 'hnzresp', 'hnzdeck', 'hnzflyer', 'nwfhull', 'bclvatt')
PAGES.append(guide_page(
  'heat-networks.html',
  'Heat networks and heat network zoning: what it means for councils',
  'Heat networks and zoning',
  'Zoning will change how heat networks are built in England, and councils have a bigger role than most realise: as anchor loads, coordinators and sometimes developers.',
  'Heat network zoning in England explained for councils: what zones are, which buildings may have to connect, the council coordination role and how to prepare.',
  f'''
<p class="answer">Heat network zoning will designate areas of England where heat networks are expected to be the lowest-cost low carbon heat. Certain buildings in a zone may be required to connect within set timescales, and council buildings are often the anchor loads that make a network viable. Councils also take on a structured role in coordinating zones.</p>
{INDEPENDENT}
{photo('diagram-heat-network', 'Illustration of a heat network: a low carbon energy centre supplying council offices, a library, a leisure centre and housing through insulated flow and return pipes')}

<h2 id="what">What zoning is</h2>
<p>The Energy Act 2023 gives government the powers to bring in heat network zoning in England through regulations. The approach was tested with pilot projects in 28 English towns and cities, some of which are now being progressed as the first zones.{r('hnz')} Government published its response to the zoning consultation in January 2026, and says it will support at least 10 of the biggest English towns and cities to establish zones soon after the regulations go live. A heat network zoning authority will sit in the Department for Energy Security and Net Zero at first, then move to the Warm Homes Agency.{r('hnzresp')}</p>
<p>Heat networks currently supply around 3% of heat in the UK.{r('hnzdeck')}</p>

<h2 id="connect">Will your buildings have to connect?</h2>
<p>Certain types of buildings in zones may be required to connect within defined timescales.{r('hnzflyer')} Large public buildings with steady heat demand, such as civic offices, leisure centres and schools, are typical anchor loads. If your buildings are in a likely zone, plan boiler replacements with a connection in mind, rather than putting in new gas plant that will be stranded.</p>

<h2 id="role">The council role</h2>
<p>Under zoning, local authorities take on structured delivery and oversight of zones, supported by national funding and standards. Councils that both coordinate a zone and want to bid to develop it need to separate those roles in their governance. Finance and partners are available. The National Wealth Fund has lent to council heat networks such as Hull's city centre scheme.{r('nwfhull')} In Bristol, Vattenfall Heat UK took on the council's existing heat networks through Bristol City Leap, the council's partnership with Ameresco, and plans new networks serving the equivalent of around 90,000 homes.{r('bclvatt')}</p>

<h2 id="prepare">How to prepare</h2>
<ul>
<li>Map your buildings against the zoning pilot outputs and any emerging zones.{r('hnz')}</li>
<li>Know each building's heat demand profile and plant age, so you can say which are ready to connect and when.</li>
<li>Check electrical headroom too: some buildings will be better on their own heat pumps than on a network.</li>
<li>Talk early with anyone developing networks near your estate.</li>
</ul>
{r.block()}''',
  [('what', 'What zoning is'), ('connect', 'Will your buildings have to connect?'), ('role', 'The council role'), ('prepare', 'How to prepare'), ('sources', 'Sources')],
  [('What is heat network zoning?',
    'A new approach in England, using powers in the Energy Act 2023, to designate areas where heat networks are expected to be the lowest-cost low carbon heat. Certain buildings in a zone may be required to connect within set timescales.'),
   ('When does heat network zoning start?',
    'Government\'s January 2026 response said implementation regulations would come in 2026, with at least 10 of the biggest English towns and cities supported to establish zones soon after.'),
   ('Will council buildings have to connect to a heat network?',
    'Some may. Certain building types in a zone may be required to connect within defined timescales. Large public buildings with steady heat demand are typical anchor loads.')],
  [('council-estate-decarbonisation.html', 'The council estate challenge', 'Heat in the context of the whole programme.'),
   ('supply-capacity.html', 'Supply capacity and headroom', 'When a building heat pump is the better answer.'),
   ('energy-partnerships.html', 'Long-term energy partnerships', 'Partners often develop heat networks.')],
  'Heat network zoning in England for councils: what zones are, which buildings may have to connect, the council coordination role and how to prepare.',
  crumbs=[HOME, TOPIC, ('Heat networks and zoning', 'heat-networks.html')], section='Guides'))

# ── SOLAR ON COUNCIL BUILDINGS ─────────────────────────────────────────
r = Refs('gbe1', 'gbemayor', 'spsf2')
PAGES.append(guide_page(
  'solar-on-council-buildings.html',
  'Solar on council buildings: which suit it and how to size it',
  'Solar on council buildings',
  "Solar pays back fastest on buildings that use most of what it generates. Here's how council building types compare, and how to size systems from your own data.",
  'Solar PV on council buildings: which types use their output best, how to size it from half-hourly data, funding and PPAs, and common pitfalls.',
  f'''
<p class="answer">Solar pays back fastest where the building uses most of its own output during the day. Leisure centres, depots and civic offices usually use far more of it than schools, which are empty for much of the summer. Size each system from the building's measured half-hourly demand, not from roof area alone.</p>
{INDEPENDENT}
{photo('solar-carport-depot', 'Solar canopies over parked vehicles at a depot, with a low industrial building behind')}

<h2 id="types">How building types compare</h2>
<div class="table-wrap"><table><thead><tr><th>Building</th><th>Daytime demand</th><th>Typical fit</th></tr></thead><tbody>
<tr><td>Leisure centre with pool</td><td>High all year, day and night</td><td>Very good: little output exported</td></tr>
<tr><td>Depot</td><td>High on weekdays; EV charging adds more</td><td>Good, better with batteries or vehicle charging</td></tr>
<tr><td>Civic offices</td><td>Weekday daytime</td><td>Good on weekdays; weekend output exported</td></tr>
<tr><td>Library or community centre</td><td>Moderate, opening hours only</td><td>Size modestly</td></tr>
<tr><td>School</td><td>Term-time daytime; low in summer holidays</td><td>Size carefully: the sunniest weeks are the emptiest</td></tr>
</tbody></table></div>
<p>The <a href="analyser/">analyser</a> measures, building by building, how much of a solar system's output each site would use, and passes the figure to the <a href="solar-calculator.html">solar calculator</a>.</p>
{photo('diagram-solar-demand', 'Illustrative daily profile: solar generation peaks around midday against daytime building demand', 'Illustrative profile, not measured data. Your own half-hourly data shows the real overlap.')}

<h2 id="funding">Paying for it</h2>
<p>Great British Energy has funded solar on schools and NHS sites,{r('gbe1')} and mayoral authorities have shared £10 million for solar, batteries and EV chargers on community buildings.{r('gbemayor')} Phase II of the Swimming Pool Support Fund paid for solar on many council pools.{r('spsf2')} Without grant, solar on high-use buildings often pays back from savings, or can be funded through a power purchase agreement. See <a href="paying-for-solar.html">paying for solar</a>.</p>

<h2 id="pitfalls">Common pitfalls</h2>
<ul>
<li><strong>Roof condition.</strong> Don't put a 25-year system on a roof with ten years left. Survey first.</li>
<li><strong>Grid connection.</strong> Larger systems need network operator approval. See <a href="solar-planning-and-grid.html">planning and grid connection</a>.</li>
<li><strong>Leased buildings.</strong> Leisure centres run by an operator and academies may not be the council's to decide on. Agree who benefits from the savings.</li>
<li><strong>Oversizing schools.</strong> A system sized to the roof can export most of its summer output.</li>
</ul>
{r.block()}''',
  [('types', 'How building types compare'), ('funding', 'Paying for it'), ('pitfalls', 'Common pitfalls'), ('sources', 'Sources')],
  [('Which council buildings are best for solar?',
    'Buildings that use most of the output during the day: leisure centres with pools, depots and civic offices. Schools need careful sizing because they are empty during the sunniest weeks.'),
   ('How should councils size solar?',
    'From each building\'s measured half-hourly demand, so the system is sized to what the building will use rather than to the roof area.')],
  [('solar.html', 'Sizing solar from half-hourly data', 'How the measured share is worked out.'),
   ('leisure-centres.html', 'Leisure centres', 'Usually the best solar fit on the estate.'),
   ('paying-for-solar.html', 'Paying for solar', 'Buying, borrowing, leasing and PPAs.')],
  'Solar PV on council buildings: which building types use their output best, sizing from half-hourly data, funding and pitfalls.',
  crumbs=[HOME, TOPIC, ('Solar on council buildings', 'solar-on-council-buildings.html')], section='Guides'))

# ── WORKED EXAMPLE: A COUNCIL ESTATE ───────────────────────────────────
# Figures come from the made-up Northbridge estate (site/samples/estate/,
# made by tools/make_samples.py) as the analyser reports it at 25p/kWh.
# Rebuild the samples or change the outline rules, and these must be re-read.
PAGES.append(guide_page(
  'example-council-estate-analysis.html',
  'Worked example: analysing a whole council estate from half-hourly data',
  'Worked example: a council estate',
  'Twelve made-up council buildings, one year of half-hourly data, and what the analyser does with them: a ranking, a programme outline and a clear first year of work.',
  'A worked example of half-hourly analysis for a whole council estate: twelve buildings ranked, quick wins, solar candidates and heat pump headroom.',
  f"""
<p class="answer">Northbridge Council is made up, but its twelve buildings behave like real ones. Loaded together, the analyser ranks them, then sorts them into a programme outline: six buildings with controls and scheduling quick wins worth about £54,000 a year in energy used while shut, seven that would use almost all of a modest solar system, eight with room on their electricity supply for heat pumps, and four that need a capacity check first. That is the first draft of a programme, in minutes, before a single survey.</p>
<p><a class="btn btn-gold btn-lg" href="analyser/#sample-estate">Open this estate in the analyser</a></p>
<p class="help">Made-up data for illustration. Figures are estimated energy costs at 25p/kWh, associated with patterns of use, not guaranteed savings.</p>

<h2 id="estate">The estate</h2>
<p>Twelve buildings, each with a year of half-hourly readings from April 2024 to March 2025: a civic centre and town hall, a customer service centre, a leisure centre and a smaller pool, two libraries, two primary schools, a depot, a community centre and a care home. Building types and agreed supply capacities are set, so headroom can be checked. Together they use about 4.3 million kWh a year, roughly £1.09 million of electricity at the rate used.</p>

<h2 id="rank">Step 1: the ranking</h2>
<p>The analyser ranks every building by the cost of electricity used when it should be shut, above what never switches off. That's usually the cheapest energy to save, through controls and timetables. In Northbridge the civic centre tops the list, at about £21,000 a year: its plant runs on Saturdays when nobody is in. The leisure centre comes second, but for a different reason: its biggest issue is a base load of about 80 kW that never stops, so its fix is plant and pool covers, not timetables.</p>

<h2 id="outline">Step 2: the programme outline</h2>
{photo('estate-programme-outline', 'The analyser programme outline for the made-up Northbridge estate, grouping buildings into quick wins, solar first, heat pump candidates and capacity checks')}
<ul>
<li><strong>Quick wins (6 buildings, about £54,000 a year while shut).</strong> The civic centre, Westgate Community Centre, the town hall, Brookside Primary, Hillside Library and Market Street Library. The community centre is the most striking: almost two thirds of its electricity is used while it's closed, from electric heating and equipment left on at weekends.</li>
<li><strong>Solar first (7 buildings).</strong> The leisure centre, civic centre, Riverside Pool, depot, care home, town hall and Brookside Primary would each use at least 90% of a system generating 15% of their annual use. The two pools stand out because pool plant runs around the clock.</li>
<li><strong>Heat pump candidates (8 buildings).</strong> Enough firm headroom on today's supply for a meaningful electrical load. This is an electrical check only; heat demand comes from gas data.</li>
<li><strong>Check capacity first (4 buildings).</strong> Both libraries, the community centre and the care home have little headroom. Start network operator conversations early, or plan these as a later phase.</li>
</ul>

<h2 id="programme">Step 3: what a first-year programme might look like</h2>
<ol>
<li><strong>Months 1 to 3:</strong> controls and timetable fixes in the six quick-win buildings, funded from revenue or invest-to-save.</li>
<li><strong>Months 3 to 9:</strong> one solar procurement for the seven solar-first roofs, after roof surveys, funded by borrowing or a power purchase agreement.</li>
<li><strong>Months 6 to 12:</strong> heat pump feasibility on the buildings with headroom, alongside gas data and plant ages, and capacity applications for the four that need them.</li>
</ol>
<p>Bundled like this, the work suits a framework call-off, an energy performance contract or, for a larger estate, a long-term partnership. See <a href="delivery-models.html">delivery models compared</a>.</p>

<h2 id="yours">Try it on your own estate</h2>
<p>Load your own half-hourly files and you get the same ranking and outline for your buildings, plus a portfolio PDF with a page per building. Your files stay on your computer. Not sure where to find the data? See <a href="get-your-data.html">getting your data</a>.</p>
""",
  [('estate', 'The estate'), ('rank', 'Step 1: the ranking'), ('outline', 'Step 2: the programme outline'), ('programme', 'Step 3: a first-year programme'), ('yours', 'Try it on your own estate')],
  [('Can the analyser handle a whole council estate?',
    'Yes. Load one half-hourly file per meter, as many as you like. The analyser ranks the buildings side by side and produces a programme outline and a portfolio PDF.'),
   ('Is Northbridge Council real?',
    'No. It is a made-up estate built to show how the analyser works. The buildings and readings are invented, though they behave like real council buildings.')],
  [('council-estate-decarbonisation.html', 'The council estate challenge', 'Why one programme beats 200 projects.'),
   ('example-leisure-centre-analysis.html', 'Worked example: a leisure centre', 'One building in depth.'),
   ('delivery-models.html', 'Delivery models compared', 'How to procure the programme.')],
  'A worked example of half-hourly analysis for a made-up twelve-building council estate: ranking, programme outline, quick wins, solar candidates and heat pump headroom.',
  crumbs=[HOME, TOPIC, ('Worked example: a council estate', 'example-council-estate-analysis.html')], section='Guides'))

# ── BUILDING TYPES ─────────────────────────────────────────────────────
def type_page(file, h1, title, lead, desc, main, toc_items, faqs, nxt, summary, refs=None):
    body = main + (refs.block() if refs else '')
    toc_items = toc_items + ([('sources', 'Sources')] if refs else [])
    return guide_page(file, title, h1, lead, desc, body, toc_items, faqs, nxt, summary,
                      crumbs=[HOME, TYPES, (h1, file)], section='Building types')


PAGES.append(type_page(
  'schools.html', 'Schools',
  'School energy use: what half-hourly data shows and what to fix',
  'Schools are open for under half the hours in a year, so what they use while empty is often the biggest saving. Term dates and summer holidays change everything, including solar.',
  'Energy in council-maintained schools: out-of-hours use, holiday base load, heating controls, solar sizing for term time, and who decides in academies.',
  '''
<p class="answer">In most schools, the quickest saving is electricity and heat used while the building is empty: evenings, weekends and holidays. Half-hourly data shows it clearly, especially in the summer holiday, when anything still running is base load. Size solar for term-time demand, because the sunniest weeks are the emptiest.</p>

<h2 id="look">What to look for in the data</h2>
<ul>
<li><strong>Holiday base load.</strong> Compare a normal term-time night with the August holiday. Servers, fridges, kitchen extract and lighting left on show up as a flat line.</li>
<li><strong>Evening lets.</strong> Halls and sports facilities used in the evening extend opening hours. Set them as open hours in the analyser so they aren't counted as waste.</li>
<li><strong>Early start-up.</strong> Heating and ventilation often start hours before staff arrive.</li>
</ul>
<p>Add term dates as dated closures in the analyser, because school holidays differ by council and aren't assumed.</p>

<h2 id="decide">Who decides</h2>
<p>A council can act directly in schools it maintains. Academies and free schools are run by their trusts, so works need their agreement, and savings land in their budgets. Programmes that include schools work best with a clear offer to trusts.</p>

<h2 id="heat">Heat</h2>
<p>Many schools have older gas boilers and poor fabric. Heat pumps work in schools, but usually need insulation and controls first, and a check that the electricity supply has room.</p>''',
  [('look', 'What to look for in the data'), ('decide', 'Who decides'), ('heat', 'Heat')],
  [('Why do schools use so much energy when they are closed?',
    'Equipment and plant left running: servers, kitchen fridges and extract, lighting, and heating and ventilation timeclocks set too wide. The summer holiday shows it clearly in half-hourly data.'),
   ('Is solar worth it on schools?',
    'Often, but it needs careful sizing. Schools are empty for much of the summer, when solar generates most, so a system sized to the roof can export much of its output.')],
  [('out-of-hours-electricity.html', 'Out-of-hours electricity', 'How the analyser measures use while closed.'),
   ('solar-on-council-buildings.html', 'Solar on council buildings', 'Why schools need careful sizing.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Energy in council-maintained schools: out-of-hours and holiday use, heating controls, solar sizing and who decides in academies.'))

r = Refs('lgaleis', 'spsf', 'spsf2')
PAGES.append(type_page(
  'leisure-centres.html', 'Leisure centres',
  'Leisure centre and swimming pool energy: where the money goes',
  'Pools never really switch off, so leisure centres carry the biggest base loads on most council estates. They are also usually the best place on the estate for solar and heat recovery.',
  'Energy in council leisure centres and swimming pools: base load from pool plant, pool covers, heat recovery, solar fit, operator contracts and funding.',
  f'''
<p class="answer">Leisure centres with pools are usually a council's most energy-intensive buildings, because water treatment and pool hall air handling run around the clock. Energy is typically an operator's second biggest cost after staff, and leisure can make up as much as 40% of some councils' direct emissions.{r('lgaleis')} The biggest wins are pool covers, plant setback at night, heat recovery and solar.</p>
<p class="help">See it in practice: <a href="example-leisure-centre-analysis.html">worked example of a council leisure centre</a>.</p>

<h2 id="look">What to look for in the data</h2>
<ul>
<li><strong>Base load creep.</strong> If the overnight level steps up and stays up, pool hall plant may have stopped setting back. The analyser flags lasting changes like this.</li>
<li><strong>Summer peaks.</strong> Gym cooling on hot afternoons can set the year's highest demand.</li>
<li><strong>Headroom.</strong> Before specifying a pool heat pump, check the supply can take it in winter.</li>
</ul>

<h2 id="funding">Funding</h2>
<p>The Swimming Pool Support Fund put £80 million into council pools in England in two phases.{r('spsf')} Phase II shared £60 million between 325 pools in more than 260 local authorities, for measures such as pool covers, solar and variable speed pumps.{r('spsf2')}</p>

<h2 id="operator">Operator contracts</h2>
<p>Many council leisure centres are run by a trust or contractor. Check who pays the energy bill, who owns the plant and who benefits from savings before planning works.</p>''',
  [('look', 'What to look for in the data'), ('funding', 'Funding'), ('operator', 'Operator contracts')],
  [('Why do leisure centres use so much electricity?',
    'Pool filtration, circulation and pool hall air handling run around the clock, so base load is high. Gym cooling and lighting add to it during opening hours.'),
   ('What saves the most energy in a swimming pool?',
    'Usually pool covers, setting pool hall plant back at night, heat recovery from ventilation, and solar, which a pool can use almost entirely.')],
  [('example-leisure-centre-analysis.html', 'Worked example: a leisure centre', 'A year of data, analysed.'),
   ('base-load.html', 'Base load', 'What always runs and how to cut it.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Energy in council leisure centres and pools: base load from pool plant, covers, heat recovery, solar, operator contracts and the Swimming Pool Support Fund.',
  refs=r))

PAGES.append(type_page(
  'civic-offices.html', 'Civic offices',
  'Civic office and town hall energy: cutting waste after hybrid working',
  'Many civic offices are now busy two or three days a week but heated, lit and cooled for five. Half-hourly data shows the gap between how a building is used and how it is run.',
  'Energy in council civic offices and town halls: hybrid working, out-of-hours use, server rooms, heating controls, heat pump headroom and solar fit.',
  '''
<p class="answer">Civic offices typically waste most while empty: evenings, weekends and quiet hybrid working days. Plant still runs to a five-day timetable, and server rooms and chillers run around the clock. Fix controls and timetables first, then size heat pumps and solar to the smaller load that's left.</p>

<h2 id="look">What to look for in the data</h2>
<ul>
<li><strong>Weekday pattern.</strong> If Monday and Friday look like Wednesday, plant isn't following occupancy.</li>
<li><strong>Weekend load.</strong> Anything above base load at weekends is worth a walk round.</li>
<li><strong>Base load.</strong> Server rooms, comms cupboards and always-on cooling are often the biggest part. Moving servers to the cloud or a data centre can cut it sharply.</li>
</ul>

<h2 id="rationalise">Rationalising the estate</h2>
<p>Many councils are consolidating offices. Data helps decide which building to keep: the one with lower base load, more headroom and better roof for solar is cheaper to decarbonise.</p>

<h2 id="heat">Heat</h2>
<p>Civic offices are often anchor loads for heat networks. Check whether yours is in a likely zone before replacing boilers. See <a href="heat-networks.html">heat networks and zoning</a>.</p>''',
  [('look', 'What to look for in the data'), ('rationalise', 'Rationalising the estate'), ('heat', 'Heat')],
  [('How can councils cut office energy use with hybrid working?',
    'Match heating, ventilation and lighting timetables to the days and floors actually used, close floors on quiet days, and tackle always-on loads such as server rooms.')],
  [('out-of-hours-electricity.html', 'Out-of-hours electricity', 'Measuring use while closed.'),
   ('heat-networks.html', 'Heat networks and zoning', 'Offices as anchor loads.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Energy in council civic offices and town halls: hybrid working, out-of-hours use, server rooms, controls, heat and solar.'))

PAGES.append(type_page(
  'libraries-and-community-buildings.html', 'Libraries and community buildings',
  'Libraries and community buildings: energy in small sites',
  "Libraries, community centres and halls are small one by one but numerous, and they're often the oldest buildings on the estate. They're best tackled as a package.",
  'Energy in council libraries, community centres and halls: opening hours, heating controls, old fabric, bundling small sites and funding.',
  f'''
<p class="answer">Small community buildings rarely justify a project on their own, but together they can be a big share of an estate's buildings and heating. Most savings come from heating controls matched to opening hours. Bundle them into a programme alongside larger buildings so they get done.</p>

<h2 id="look">What to look for</h2>
<ul>
<li><strong>Heating outside opening hours.</strong> Many small sites have basic timeclocks set once and forgotten.</li>
<li><strong>Bookings.</strong> Community halls let in the evening need heating then, and not otherwise. Smart controls linked to bookings can help.</li>
<li><strong>Data.</strong> Smaller sites may not have half-hourly meters. Smart meter data or supplier exports can fill the gap.</li>
</ul>
{photo('diagram-smart-heating', 'Chart comparing a fixed heating schedule running all day with heating matched to two community hall bookings', 'Illustrative profiles, not measured data.')}

<h2 id="package">Package them</h2>
<p>Group small buildings by type and plant, and procure the work once, through a framework, an energy performance contract or a partnership. See <a href="delivery-models.html">delivery models compared</a>. Great British Energy funding for mayoral authorities has included solar on libraries and community centres. See <a href="decarbonisation-funding.html">funding routes</a>.</p>''',
  [('look', 'What to look for'), ('package', 'Package them')],
  [('How do councils decarbonise small community buildings?',
    'By bundling them into a programme with larger buildings, starting with heating controls matched to opening hours and bookings, then fabric and heat pumps where buildings will stay in use.')],
  [('delivery-models.html', 'Delivery models compared', 'Ways to procure small sites together.'),
   ('get-your-data.html', 'Getting your data', 'Including smart meter data for smaller sites.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Energy in council libraries, community centres and halls: opening hours, heating controls, bundling small sites and funding.'))

PAGES.append(type_page(
  'depots-and-fleet.html', 'Depots and fleet',
  'Depot energy and fleet electrification: planning for EV charging',
  'Depots are where fleet electrification lands, and charging refuse vehicles and vans overnight can need more power than the site has. Plan the connection before buying the vehicles.',
  'Energy in council depots: fleet electrification, overnight EV charging and supply capacity, solar and batteries, and planning ahead for connection upgrades.',
  '''
<p class="answer">The biggest energy question at a depot is whether the electricity supply can charge an electric fleet overnight. Check headroom against the agreed supply capacity before committing to vehicles, because a connection upgrade can take longer than a vehicle order. Solar and batteries can help, and depots use most of their solar output on weekdays.</p>

<h2 id="look">What to look for in the data</h2>
<ul>
<li><strong>Night-time headroom.</strong> Charging usually happens overnight, when depot demand is lowest. The analyser's headroom check tests a new load against your agreed capacity.</li>
<li><strong>Peaks.</strong> Workshops, compressors and wash bays set daytime peaks.</li>
<li><strong>Weekend use.</strong> Lighting and heating in empty workshops.</li>
</ul>

<h2 id="charging">Charging the fleet</h2>
<p>Managed (smart) charging spreads vehicle charging through the night to stay under the supply limit. Batteries can store cheap or solar power for daytime top-ups. Where neither is enough, start the connection upgrade early. See <a href="supply-capacity.html">supply capacity and headroom</a>.</p>''',
  [('look', 'What to look for in the data'), ('charging', 'Charging the fleet')],
  [('Can a council depot charge an electric fleet on its existing supply?',
    'Sometimes. It depends on the headroom between the depot\'s peak demand and its agreed supply capacity at night, when charging happens. Managed charging and batteries can stretch it, but large fleets often need an upgrade.')],
  [('supply-capacity.html', 'Supply capacity and headroom', 'Testing new loads against capacity.'),
   ('solar-on-council-buildings.html', 'Solar on council buildings', 'Depots usually use their output well.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Energy in council depots: fleet electrification, overnight charging against supply capacity, solar and batteries.'))

PAGES.append(type_page(
  'street-lighting.html', 'Street lighting',
  'Street lighting energy: LED conversion and what comes next',
  "Street lighting is often one of a council's biggest single electricity loads. Many councils have converted to LED; the next savings come from dimming, part-night lighting and central management.",
  'Council street lighting energy: LED conversion, dimming and part-night lighting, central management systems, unmetered supplies and funding.',
  '''
<p class="answer">For many councils, street lighting is one of the biggest electricity loads they pay for. Converting to LED cuts it sharply, and most councils have converted some or all of their lights. The next savings come from dimming, part-night lighting and central management systems that control each light remotely.</p>

<h2 id="meter">How it's billed</h2>
<p>Street lights are usually unmetered supplies, billed on an agreed inventory of lights and their switching regime rather than a meter. Keeping the inventory accurate after LED conversion and dimming matters: if the inventory isn't updated, the council can keep paying for energy it no longer uses.</p>

<h2 id="next">After LED</h2>
<ul>
<li><strong>Dimming</strong> at quiet times, set by road type and safety assessment.</li>
<li><strong>Central management systems</strong> to control and monitor each light, report faults and prove the energy actually used.</li>
<li><strong>Columns as infrastructure</strong> for EV charging, sensors or small cells, which changes the business case.</li>
</ul>
<p>Street lighting often sits outside the property team, so bring it into the same programme to make sure it's counted.</p>''',
  [('meter', "How it's billed"), ('next', 'After LED')],
  [('Is street lighting metered?',
    'Usually not. Most street lights are unmetered supplies, billed from an agreed inventory and switching regime, so the inventory must be updated after LED conversion and dimming.')],
  [('council-net-zero-targets.html', 'Council net zero targets', 'Street lighting in own-estate targets.'),
   ('council-estate-decarbonisation.html', 'The council estate challenge', 'Bringing everything into one programme.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Council street lighting energy: LED conversion, dimming, central management systems and unmetered supply inventories.'))

r = Refs('hnzdeck', 'bcl')
PAGES.append(type_page(
  'council-housing.html', 'Council housing',
  'Council housing retrofit: how it fits an estate programme',
  "Councils with housing stock face the biggest retrofit job of all. It's funded and regulated differently from the corporate estate, but heat networks, solar and procurement can link the two.",
  'Council housing retrofit and the corporate estate: how social housing decarbonisation differs, where it links with heat networks, solar and procurement, and what data helps.',
  f'''
<p class="answer">For councils that own homes, housing is usually far bigger than the corporate estate in carbon and cost. It's funded through the Housing Revenue Account and national housing schemes rather than corporate budgets, so it's often planned separately. Linking the two pays off: heat networks can serve both, solar and procurement can be shared, and one partner can deliver across both.</p>

<h2 id="differs">How it differs</h2>
{photo('social-housing-rooftop-solar', 'Blocks of council flats with solar panels on their roofs, set among green space in a city')}
<ul>
<li><strong>Funding:</strong> through the Housing Revenue Account and national schemes. Government published its Warm Homes Plan in January 2026, alongside heat network zoning.{r('hnzdeck')} Check current schemes before planning.</li>
<li><strong>Residents:</strong> works happen in people's homes, so engagement, access and disruption shape the programme.</li>
<li><strong>Data:</strong> homes are on domestic meters, not half-hourly business meters, so this site's analyser covers the corporate estate, communal areas and housing offices rather than individual homes.</li>
</ul>

<h2 id="links">Where it links with the corporate estate</h2>
<ul>
<li><strong>Heat networks:</strong> estates of flats can share a network with civic buildings and schools.</li>
<li><strong>Communal supplies:</strong> blocks' landlord supplies, lifts and lighting are often on business meters, which the analyser can read.</li>
<li><strong>Procurement:</strong> one partner or framework can cover housing and corporate buildings, with joint social value. Bristol City Leap, for example, includes social housing and domestic energy support alongside heat networks and business decarbonisation.{r('bcl')}</li>
</ul>''',
  [('differs', 'How it differs'), ('links', 'Where it links with the corporate estate')],
  [('Can the analyser be used for council homes?',
    'Not for individual homes, which are on domestic meters. It can read communal and landlord supplies, housing offices and other business-metered sites.')],
  [('heat-networks.html', 'Heat networks and zoning', 'Shared networks for homes and civic buildings.'),
   ('energy-partnerships.html', 'Long-term energy partnerships', 'One partner across housing and estate.'),
   ('building-types.html', 'All building types', 'Back to the list.')],
  'Council housing retrofit and how it links with corporate estate decarbonisation through heat networks, solar, communal supplies and procurement.',
  refs=r))

# ── BUILDING TYPES INDEX ───────────────────────────────────────────────
from kit import Page, page_hero, link_card, cta  # noqa: E402

_TYPES = [
    ('schools.html', 'Schools', 'Out-of-hours and holiday use, term-time solar, academies.'),
    ('leisure-centres.html', 'Leisure centres', 'Pool plant base load, covers, heat recovery and solar.'),
    ('civic-offices.html', 'Civic offices', 'Hybrid working, server rooms and controls.'),
    ('libraries-and-community-buildings.html', 'Libraries and community buildings', 'Small sites, bundled into a programme.'),
    ('depots-and-fleet.html', 'Depots and fleet', 'EV charging against supply capacity.'),
    ('street-lighting.html', 'Street lighting', 'LED, dimming and unmetered supplies.'),
    ('council-housing.html', 'Council housing', 'How housing retrofit links with the estate.'),
]
PAGES.append(Page(
  'building-types.html', 'Council building types: energy guides for each part of the estate',
  'Energy guides for each type of council building: schools, leisure centres, civic offices, libraries, depots, street lighting and council housing.',
  page_hero('Building types', 'Every part of the estate', 'Each type of council building uses energy differently, and each has its own quick wins. Pick a building type to see what to look for in the data.',
            crumbs=[HOME, TYPES], image='building-types')
  + '<section class="section"><div class="section-inner"><div class="link-grid">'
  + ''.join(link_card(f, t, d, 'Read more') for f, t, d in _TYPES)
  + '</div></div></section>'
  + cta('Check your whole estate', 'Load every meter at once and the analyser ranks the buildings, so you know which to look at first.'),
  crumbs=[HOME, TYPES], summary='Energy guides for each type of council building.', section='Building types'))
