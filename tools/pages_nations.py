"""
Scotland and Wales: what's different for councils outside England. Duties,
targets, funding and delivery routes, each from published sources.

Devolved policy moves fast after the May 2026 elections: REVIEW EVERY SIX
MONTHS, and straight away when Scotland's heat in buildings bill is
introduced or Wales publishes its Climate and Nature Action Plan.
"""
from pages_council import INDEPENDENT, S, Refs
from pages_guides import HOME, guide_page
from pages_tracker import signup

S.update({
    # Scotland
    'lhees': ('legislation.gov.uk: The Local Heat and Energy Efficiency Strategies (Scotland) Order 2022, explanatory note',
              'https://legislation.gov.uk/ssi/2022/171/note/made/data.htm?view=plain'),
    'hndp26': ('Scottish Government: Heat Networks Delivery Plan review report 2026',
               'https://www.gov.scot/publications/heat-networks-delivery-plan-review-report-2026/'),
    'pbccd': ('Scottish Government: Leadership in the public sector (climate change duties)',
              'https://www.gov.scot/policies/climate-change/decarbonisation-in-the-public-sector/'),
    'hibplans': ('Scottish Government: Heat in buildings, future plans', 'https://www.gov.scot/publications/heat-in-buildings-plans/'),
    'hib2038': ('Scottish Government: Heat in Buildings Bill consultation, public sector buildings',
                'https://www.gov.scot/publications/delivering-net-zero-scotlands-buildings-consultation-proposals-heat-buildings-bill/pages/7/'),
    'hibanalysis': ('Scottish Government: Heat in Buildings Bill consultation analysis (January 2026)',
                    'https://www.gov.scot/publications/delivering-net-zero-scotlands-buildings-heat-buildings-bill-consultation-analysis/'),
    'pfg26': ('MCS Foundation: response to the Scottish Programme for Government (1 September 2026)', 'https://mcsfoundation.org.uk/?p=4126'),
    'salixscot': ('Salix Finance: Powering Scotland\'s public sector to net zero', 'https://www.salixfinance.co.uk/news/scotland-net-zero'),
    'scotrf': ('Salix Finance: Scotland Recycling Fund', 'https://www.salixfinance.co.uk/scotland-recycling-fund'),
    'scotcleanheat': ('Scottish Government: Public Sector Clean Heat Development Fund',
                      'https://www.gov.scot/publications/public-sector-clean-heat-development-fund/'),
    'shnf': ('Scottish Government: Scotland\'s Heat Network Fund, application guidance',
             'https://www.gov.scot/publications/heat-network-fund-application-guidance/'),
    'hnprog': ('Scottish Government: Heat Network Projects Progress Report (October 2026)',
               'https://www.gov.scot/publications/heat-network-projects-progress-report-october-2026/'),
    'ndee': ('Scottish Government: Green Heat Finance Taskforce reports, Scottish Government response',
             'https://www.gov.scot/publications/scottish-government-response-green-heat-finance-taskforce/pages/3/'),
    'sgpsed': ('Scottish Government: Green Public Sector Estate Decarbonisation Scheme progress report',
               'https://www.gov.scot/publications/scottish-green-public-sector-estate-decarbonisation-scheme-progress-report/pages/4/'),
    'sgpsed2': ('Scottish Government: Green Public Sector Estate Decarbonisation Scheme progress report (project summaries)',
                'https://www.gov.scot/publications/scottish-green-public-sector-estate-decarbonisation-scheme-progress-report-2/pages/10/'),
    'gbecares': ('Great British Energy: GBE Partnerships Grant (Scotland note)', 'https://www.gbe.gov.uk/funding/gbe-partnerships-grant'),
    # Wales
    'nzsp': ('Welsh Government: Net Zero Strategic Plan', 'https://www.gov.wales/sites/default/files/publications/2022-12/welsh-government-net-zero-strategic-plan.pdf'),
    'wgreport': ('Welsh Government Energy Service: Net zero reporting, 2025 Welsh public sector emissions (summary, March 2026)',
                 'https://www.gov.wales/sites/default/files/publications/2026-03/welsh-public-sector-2025-carbon-emissions-net-zero-reporting-summary.pdf'),
    'auditw': ('Audit Wales: follow-up on public sector readiness for net zero carbon by 2030', 'https://audit.wales/node/13990'),
    'bbcaudit': ('News report: Welsh public sector unlikely to meet net zero plans by 2030, say auditors (3 November 2026)',
                 'https://newscord.org/watchdog/article/682cbf8e-3b0d-4e45-a8e4-f5d4542b273e'),
    'cnap': ('Welsh Government: Work begins on Wales\'s first Climate and Nature Action Plan', 'https://www.gov.wales/work-begins-waless-first-climate-and-nature-action-plan'),
    'wfp': ('Salix Finance: Wales Funding Programme', 'https://www.salixfinance.co.uk/loans/welsh-loans'),
    'gbewales': ('Welsh Government: Schools and public buildings across Wales to cut bills with Great British Energy funding',
                 'https://www.gov.wales/schools-and-public-buildings-across-wales-cut-bills-great-british-energy-funding'),
    'newport': ('Government Business: Primary schools receive solar panels with GBE funding (March 2026)',
                'https://governmentbusiness.co.uk/news/12032026/primary-schools-receive-solar-panels-gbe-funding'),
    'ymestyn': ('Welsh Government: Ymestyn grant guidance', 'https://www.gov.wales/ymestyn-grant-guidance'),
    'ymestyn2': ('Welsh Government: Locally owned renewable energy projects grant (Ymestyn) guidance',
                 'https://www.gov.wales/locally-owned-renewable-energy-projects-grant-ymestyn-guidance'),
    'wges': ('Welsh Government: Energy Service', 'https://www.gov.wales/node/77363'),
    'refit5ft': ('Find a Tender: RE:FIT 5 National Carbon and Energy Performance Contracting Framework',
                 'https://www.find-tender.service.gov.uk/Procurement/ocds-h6vhtk-04e753'),
    'hnes': ('GOV.UK: Heat Network Efficiency Scheme overview (applies to England and Wales)',
             'https://www.gov.uk/government/publications/heat-network-efficiency-scheme-hnes/heat-network-efficiency-scheme-hnes-overview'),
})

TOPIC = ('Decarbonisation', 'council-estate-decarbonisation.html')
PAGES = []

# ── SCOTLAND ───────────────────────────────────────────────────────────
r = Refs('lhees', 'hndp26', 'pbccd', 'hibplans', 'pfg26', 'hib2038', 'hibanalysis', 'salixscot', 'scotrf', 'scotcleanheat',
         'shnf', 'hnprog', 'ndee', 'sgpsed', 'sgpsed2', 'gbecares', 'cov', 'bccleap')
PAGES.append(guide_page(
  'scotland-council-decarbonisation.html',
  'Council decarbonisation in Scotland: LHEES, duties and funding',
  'Decarbonising council buildings in Scotland',
  "Scottish councils work to different rules: a statutory heat strategy, annual climate reporting, a heat in buildings bill on the way and their own funding schemes. Here's what's different and how to use it.",
  'What Scottish councils need to know about decarbonising their estates: LHEES, climate change duties reporting, the heat in buildings bill, heat network zones and Scottish funding.',
  f'''
<p class="answer">Every Scottish council must have a Local Heat and Energy Efficiency Strategy (LHEES) and delivery plan, updated at least every five years, and must report on its climate duties every year. The Scottish Government has proposed that all public sector buildings use clean heating by the end of 2038, through a heat in buildings bill it has said it will introduce during 2026 to 2027. Funding is mainly Salix-run grants and zero-interest loans, plus Scotland's Heat Network Fund.</p>
{INDEPENDENT}

<h2 id="lhees">LHEES: the strategy you already have</h2>
<p>The LHEES Order 2022 made councils publish their first strategy and delivery plan by 31 December 2023, then update them at least every five years.{r('lhees')} All 32 councils have now done so, and between them they identified over 300 potential heat network zones.{r('hndp26')} That makes the LHEES the obvious starting point for an estate programme: it already says where heat networks are likely and which areas suit individual heat pumps. What it usually lacks is building-level evidence. Half-hourly data from your own meters fills that gap, showing which buildings have the headroom for a heat pump today and which need a supply upgrade first.</p>

<h2 id="duties">Climate change duties and reporting</h2>
<p>Scottish public bodies have had to report every year on their climate change duties since 2015, including the date they aim to reach zero direct emissions and their targets for indirect emissions.{r('pbccd')} For most councils, direct emissions are mostly gas and oil for heating buildings, so the estate is where the reported target is won or lost. Scotland's national target is net zero by 2045.{r('pbccd')}</p>

<h2 id="bill">The heat in buildings bill and the 2038 public sector date</h2>
<p>The Scottish Government published a draft Buildings (Heating and Energy Performance) and Heat Networks (Scotland) Bill in November 2025 and held it over until after the May 2026 election.{r('hibplans')} Its September 2026 Programme for Government was reported as committing to introduce the bill during 2026 to 2027.{r('pfg26')} The consultation proposed that all buildings owned by Scottish public authorities should use clean heating by the end of 2038,{r('hib2038')} and about three in four people who answered that question supported it.{r('hibanalysis')} The final bill may differ. Even so, a council that plans boiler replacements around 2038 now avoids buying gas plant it will have to rip out early.</p>

<h2 id="funding">Funding for Scottish council buildings</h2>
<ul>
<li><strong>Salix schemes.</strong> Salix runs Scotland's Public Sector Heat Decarbonisation Fund, the Scottish Public Sector Energy Efficiency Loan Scheme (zero interest) and the Scotland Recycling Fund for the Scottish Government.{r('salixscot')} The Recycling Fund was open for 2026/27 applications when we checked.{r('scotrf')}</li>
<li><strong>Development funding.</strong> The Public Sector Clean Heat Development Fund paid up to £30,000 for feasibility work on heat network connections and off-gas-grid buildings. The last round closed on 9 September 2026.{r('scotcleanheat')}</li>
<li><strong>Heat networks.</strong> Scotland's Heat Network Fund offers capital grants to public, private and third sector projects,{r('shnf')} and the Heat Network Support Unit funds pre-capital development.{r('hnprog')}</li>
<li><strong>Great British Energy.</strong> In Scotland, Great British Energy supports community energy through CARES programmes run by Local Energy Scotland, rather than its own community fund.{r('gbecares')}</li>
</ul>
<p>See the <a href="funding-tracker.html">funding tracker</a> for what's open this month.</p>

<h2 id="examples">What councils have done</h2>
<p>Grant-funded projects include City of Edinburgh Council's energy efficiency and renewables work at Longstone Primary School and a fabric-first clean heating project at the Glasgow Museums Resource Centre.{r('sgpsed')} Shetland Islands Council received £1.59 million for a retrofit of Lerwick Town Hall, a Grade A listed building, and Fife Council for upgrades at three primary schools.{r('sgpsed2')}</p>

<h2 id="procure">How to buy the work</h2>
<p>The Scottish Public Sector Non-Domestic Energy Efficiency (NDEE) Framework lets public bodies procure retrofit projects, with a Project Support Unit to help manage them.{r('ndee')} For a bigger, longer programme, some English councils have appointed a single long-term partner. Coventry City Council has a 15-year Strategic Energy Partnership,{r('cov')} and Bristol City Council set up Bristol City Leap, a 20-year partnership with Ameresco and Vattenfall Heat UK.{r('bccleap')} Nothing stops a Scottish council taking the same route. See <a href="energy-partnerships.html">long-term energy partnerships</a> and <a href="delivery-models.html">delivery models compared</a>.</p>

<h2 id="start">Where to start</h2>
<ol>
<li>Take the buildings your LHEES flags for heat networks or heat pumps.</li>
<li>Load their half-hourly data into the <a href="analyser/">analyser</a> to check base load, out-of-hours use and headroom.</li>
<li>Match boiler end-of-life dates to the 2038 proposal, and put the earliest ones forward when funding rounds open.</li>
</ol>
{signup('scotland')}
{r.block()}''',
  [('lhees', 'LHEES'), ('duties', 'Climate duties and reporting'), ('bill', 'The heat in buildings bill and 2038'),
   ('funding', 'Funding'), ('examples', 'What councils have done'), ('procure', 'How to buy the work'), ('start', 'Where to start'),
   ('signup-scotland', 'Monthly update'), ('sources', 'Sources')],
  [('What is an LHEES?',
    'A Local Heat and Energy Efficiency Strategy. Every Scottish council must publish one, with a delivery plan, and update them at least every five years. They set out how buildings across the council area will move to clean heat and better energy efficiency.'),
   ('Do Scottish public buildings have to stop using gas boilers by 2038?',
    'It has been proposed but is not yet law. The Scottish Government consulted on requiring all buildings owned by Scottish public authorities to use clean heating by the end of 2038, and plans to bring forward its heat in buildings bill during 2026 to 2027.'),
   ('Can Scottish councils use PSDS?',
    'No. The Public Sector Decarbonisation Scheme covered England. Scottish councils use Scottish Government schemes run by Salix, such as the Public Sector Heat Decarbonisation Fund and zero-interest loans.')],
  [('funding-tracker.html', 'Funding tracker', "What's open this month across England, Scotland and Wales."),
   ('heat-networks.html', 'Heat networks and zoning', 'How council buildings anchor a heat network.'),
   ('wales-council-decarbonisation.html', 'Wales', 'The 2030 public sector ambition and Welsh funding.')],
  'What Scottish councils need to know about decarbonising their estates: LHEES, climate duties, the 2038 clean heat proposal and Scottish funding.',
  crumbs=[HOME, TOPIC, ('Scotland', 'scotland-council-decarbonisation.html')], section='Guides'))

# ── WALES ──────────────────────────────────────────────────────────────
r = Refs('nzsp', 'auditw', 'bbcaudit', 'cnap', 'wgreport', 'wfp', 'gbewales', 'newport', 'ymestyn', 'ymestyn2', 'wges', 'hnes',
         'bccleap', 'refit5ft')
PAGES.append(guide_page(
  'wales-council-decarbonisation.html',
  'Council decarbonisation in Wales: 2030 ambition and funding',
  'Decarbonising council buildings in Wales',
  "Wales asked its public sector to reach net zero collectively by 2030. Auditors now say that's unlikely, but the funding and support are still there. Here's where Welsh councils stand and what to do next.",
  'What Welsh councils need to know about decarbonising their estates: the 2030 public sector ambition, Audit Wales findings, the Wales Funding Programme, Ymestyn and the Energy Service.',
  f'''
<p class="answer">The Welsh Government's collective ambition is for the public sector to reach net zero by 2030. In November 2026 Audit Wales said that's unlikely to be met, mainly because public bodies are short of money to invest. The routes to fund the work are still open: Wales Funding Programme loans, the Ymestyn grant for renewables with long paybacks, and technical help from the Welsh Government Energy Service.</p>
{INDEPENDENT}

<h2 id="ambition">The 2030 ambition</h2>
<p>Net Zero Wales set an ambition for the Welsh public sector to reach net zero collectively by 2030.{r('nzsp')} Audit Wales has been tracking progress since 2022.{r('auditw')} In November 2026 it reported that the ambition is unlikely to be met. It found public bodies struggling to invest because of wider financial pressure, some describing the long-term cost as unaffordable, and no penalties or incentives to drive progress. The Welsh Government responded that a net zero public sector remains a priority.{r('bbcaudit')} Separately, the new Welsh Government has started work on a Climate and Nature Action Plan with a target of net zero for Wales by 2040.{r('cnap')}</p>
<p>Public bodies report their emissions every year. In 2025, 82 organisations reported, up from 47 in 2020.{r('wgreport')}</p>

<h2 id="meaning">What it means for a council estate</h2>
<p>A missed collective date doesn't change the case for an individual building. Cutting waste, putting solar on buildings that use their own output and replacing failing boilers with cheaper-to-run heat still save money. What changes is the order: with tight capital, councils need the projects that pay back fastest first, backed by measured data rather than estimates.</p>

<h2 id="funding">Funding and support</h2>
<ul>
<li><strong>Wales Funding Programme.</strong> Loans for energy efficiency and decarbonisation projects, run by Salix for the Welsh Government and open to councils, schools, universities, colleges and emergency services. Bodies without borrowing powers can use the interest-free Invest to Save route.{r('wfp')}</li>
<li><strong>Great British Energy funding.</strong> Great British Energy gave the Welsh Government £9 million for public buildings: up to £4 million for solar through the Wales Funding Programme, and the rest for further renewables, including Ymestyn.{r('gbewales')} Glan Llyn and Jubilee Park primary schools in Newport were among the first to get panels.{r('newport')}</li>
<li><strong>Ymestyn.</strong> A grant for ready-to-build renewables with paybacks over 10 years, open to Welsh public bodies and community enterprises.{r('ymestyn')} Public bodies also applying to the Wales Funding Programme are expected to apply to both at once, for a split of loan and grant.{r('ymestyn2')} It can't fund projects developed by or with commercial companies, which matters if you're thinking of a partner-led model.{r('ymestyn')}</li>
<li><strong>Welsh Government Energy Service.</strong> Technical support for public bodies and community enterprises on energy efficiency, renewables and low carbon heat, and help bringing in Welsh Government grant funding.{r('wges')}</li>
<li><strong>Heat networks.</strong> The Heat Network Efficiency Scheme covers existing heat networks in Wales as well as England.{r('hnes')}</li>
</ul>
<p>See the <a href="funding-tracker.html">funding tracker</a> for what's open this month.</p>

<h2 id="procure">How to buy the work</h2>
<p>Long-term partnerships are one way to bring outside finance and capacity to a big programme. One example is Bristol City Leap, Bristol City Council's 20-year partnership with Ameresco and Vattenfall Heat UK.{r('bccleap')} RE:FIT 5, the national energy performance contracting framework for 2026 to 2030, is another route.{r('refit5ft')} Bear in mind the Ymestyn restriction on commercial developers when you choose a model. See <a href="delivery-models.html">delivery models compared</a>.</p>

<h2 id="start">Where to start</h2>
<ol>
<li>Load your larger buildings' half-hourly data into the <a href="analyser/">analyser</a> and rank them by base load, out-of-hours use and solar fit.</li>
<li>Talk to the Energy Service early about the buildings that come out on top.</li>
<li>Apply to the Wales Funding Programme, and to Ymestyn for any renewables with a long payback, at the same time.</li>
</ol>
{signup('wales')}
{r.block()}''',
  [('ambition', 'The 2030 ambition'), ('meaning', 'What it means for your estate'), ('funding', 'Funding and support'),
   ('procure', 'How to buy the work'), ('start', 'Where to start'), ('signup-wales', 'Monthly update'), ('sources', 'Sources')],
  [('Does the Welsh public sector have to be net zero by 2030?',
    'It is a collective ambition set by the Welsh Government, not a legal target for each body. In November 2026 Audit Wales reported that it is unlikely to be met.'),
   ('What is the Wales Funding Programme?',
    'Loan funding for energy efficiency and decarbonisation projects in Welsh public bodies, run by Salix for the Welsh Government. Bodies without borrowing powers can use its interest-free Invest to Save route.'),
   ('What is Ymestyn?',
    'A Welsh Government grant, supported by Great British Energy, for ready-to-build renewable energy projects whose payback is over 10 years. It is open to public bodies and community enterprises, but not to projects developed with commercial companies.')],
  [('funding-tracker.html', 'Funding tracker', "What's open this month across England, Scotland and Wales."),
   ('solar-on-council-buildings.html', 'Solar on council buildings', 'Often the first project to pay back.'),
   ('scotland-council-decarbonisation.html', 'Scotland', 'LHEES, climate duties and Scottish funding.')],
  'What Welsh councils need to know about decarbonising their estates: the 2030 public sector ambition, Audit Wales findings and Welsh funding.',
  crumbs=[HOME, TOPIC, ('Wales', 'wales-council-decarbonisation.html')], section='Guides'))
