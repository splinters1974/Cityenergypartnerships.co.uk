"""
Solar guides written for council buildings: payback, planning and grid
connection, and paying for solar. They replace the general versions copied
from the UK Solar Calculator; its general guides to cost, generation and the
calculator's method stay on this site with a canonical link to the original.

(The file name is kept from the sister site so the build stays the same.)

Figures from the solar calculator's method (running costs, degradation, export
rate) match tools/content/solar/solar-calculator-method.html. The leisure
centre figure comes from the worked example
(site/samples/example-leisure-centre.csv).

REVIEW EVERY SIX MONTHS: G99 thresholds, permitted development rules, the
business rates exemption, and Great British Energy funding.
"""
from kit import sources
from pages_guides import GUIDES, HOME, guide_page


def ref(*n):
    return f'<sup><a href="#sources">{",".join(str(x) for x in n)}</a></sup>'


def crumbs(short, file):
    return [HOME, GUIDES, (short, file)]


PAGES = []

# ── PAYBACK ─────────────────────────────────────────────────────────────
SRC = [
    ('How the solar calculator works (method and assumptions)', 'solar-calculator-method.html'),
    ('Explanatory Memorandum to SI 2022/405, business rates exemption for renewable plant',
     'https://www.legislation.gov.uk/uksi/2022/405/pdfs/uksiem_20220405_en.pdf'),
]
PAGES.append(guide_page(
  'solar-payback.html',
  'Solar payback on council buildings: what decides it',
  'Solar payback on council buildings',
  "Payback is the first question a finance team asks. On council buildings the answer depends less on panel prices than on how much of the output each building uses, what you pay per unit and the state of the roof.",
  'What sets solar payback on council buildings: share used on site, unit price, mounting, roof condition, building type and funding route, and how to shorten it.',
  f'''
<p class="answer">Solar payback is the number of years until the savings equal the installed cost. On council buildings it's driven mainly by how much of the output the building uses itself. Leisure centres and depots usually pay back fastest; schools and libraries that close at weekends and in holidays take longer unless the system is sized carefully. Run each building through the <a href="solar-calculator.html">solar calculator</a> with the share used on site measured from its half-hourly data.</p>

<h2 id="meaning">What payback does and doesn't tell you</h2>
<p>The calculator reports simple payback: the year when cumulative savings pass the installed cost, without discounting.{ref(1)} It's a fair first filter for a capital bid, but it ignores the years of savings after break-even, which is where most of a solar system's value sits. Look at the 25-year net benefit the calculator also shows.{ref(1)}</p>
<p>Under a power purchase agreement (PPA) there's no payback, because you spend no capital. You compare the PPA rate with what you'd otherwise pay. See <a href="paying-for-solar.html">paying for solar</a>.</p>

<h2 id="drivers">What decides payback on council buildings</h2>
<div class="table-wrap"><table><thead><tr><th>Factor</th><th>What to know</th></tr></thead><tbody>
<tr><td><strong>Share used on site</strong></td><td>The biggest factor. Our made-up <a href="example-leisure-centre-analysis.html">leisure centre</a> would use every unit from a system of up to about 180 kWp. Schools export much more in summer.</td></tr>
<tr><td><strong>Unit price</strong></td><td>Councils buying through public sector energy frameworks may pay different rates from small businesses. Use your real all-in unit rate.</td></tr>
<tr><td><strong>Mounting</strong></td><td>Flat roofs with plant fit fewer panels. Car park canopies at depots and leisure centres add space but cost more per kWp.</td></tr>
<tr><td><strong>Roof condition</strong></td><td>If a roof needs replacing within ten years, do it first. Lifting and refitting panels later costs money and time.</td></tr>
<tr><td><strong>Location</strong></td><td>Southern England generates more per kWp than Scotland, so the same system pays back sooner in the south.{ref(1)}</td></tr>
</tbody></table></div>

<h2 id="included">What the calculator's payback includes</h2>
<p>The figure covers the installed cost, savings on electricity used on site, export income at 5p/kWh, electricity prices rising 3% a year, panel output falling 1% in year one and 0.4% a year after, one inverter replacement in year 13, and running costs for maintenance, monitoring and insurance rising with inflation.{ref(1)} It doesn't include roof repairs, structural work, network reinforcement charges, finance costs or staff time.</p>

<h2 id="rates">Business rates</h2>
<p>Councils pay business rates on many of their own buildings. In England, plant used for on-site renewable generation, and batteries used with it, has been exempt from April 2022, so solar shouldn't add to the rates bill.{ref(2)}</p>

<h2 id="shorten">How to shorten payback</h2>
<ol>
<li><strong>Measure the share used on site</strong> from half-hourly data instead of assuming it.</li>
<li><strong>Size to what each building uses.</strong> A system the building uses entirely usually pays back faster than a bigger one that exports at weekends.</li>
<li><strong>Start with the best buildings.</strong> Rank the estate and do leisure centres and depots first.</li>
<li><strong>Bundle.</strong> A programme across many roofs shares design, procurement and access costs.</li>
<li><strong>Check funding first.</strong> A grant or a PPA changes the capital cost. See <a href="decarbonisation-funding.html">funding routes</a>.</li>
</ol>
''' + sources(SRC),
  [('meaning', 'What payback tells you'), ('drivers', 'What decides payback'), ('included', "What's included"), ('rates', 'Business rates'), ('shorten', 'How to shorten it'), ('sources', 'Sources')],
  [('Which council buildings have the fastest solar payback?', 'Usually leisure centres with pools and depots, because they use most of the output during the day. Schools and libraries take longer unless systems are sized to their term-time and opening-hours demand.'),
   ('Will solar increase our business rates?', 'Not in England. On-site renewable generation, and batteries used with it, are exempt from business rates from April 2022 under SI 2022/405.')],
  [('solar.html', 'Sizing from HH data', 'Measure the share each building would use.'),
   ('paying-for-solar.html', 'Paying for solar', 'Capital, borrowing, grants and PPAs for councils.'),
   ('solar-on-council-buildings.html', 'Solar on council buildings', 'Which buildings suit it.')],
  'Solar payback on council buildings: share used on site, unit price, mounting, roof condition, business rates exemption and how to shorten payback.',
  crumbs=crumbs('Solar payback', 'solar-payback.html')))

# ── PLANNING AND GRID ───────────────────────────────────────────────────
SRC = [
    ('National Grid Electricity Distribution: G99 connection procedures', 'https://connections.nationalgrid.co.uk/g99-connection-procedures/'),
    ('CLA: Amendments to permitted development rights for solar (December 2023)', 'https://www.cla.org.uk/news/amendments-to-permitted-development-rights-for-solar/'),
    ('Herbert Smith Freehills Kramer: Connections reform, first ready and needed, first connected (2025)',
     'https://www.hsfkramer.com/notes/energy/2025-posts/Clean-Power-2030--Connections-reform----first-ready-and-needed,-first-connected-'),
]
PAGES.append(guide_page(
  'solar-planning-and-grid.html',
  'Solar on council buildings: planning permission and grid connection',
  'Solar planning and grid connection',
  "The panels are the easy part. The network operator's approval, listed buildings, schools in term time and roof condition are what decide the programme.",
  'Planning and grid connection for solar on council buildings: G99, export limits, permitted development, listed buildings, works in schools and timelines.',
  f'''
<p class="answer">Almost every solar system on a council building needs approval from the local distribution network operator (DNO) under G99, and that's usually the longest step. Rooftop solar on non-domestic buildings in England is generally permitted development, but listed buildings, conservation areas and car park canopies need more care.</p>

<h2 id="g99">The grid connection: G99</h2>
<p>Systems above 50 kW three-phase need a full G99 application, a network study and a formal connection offer before they're installed. Smaller commercial systems use a shorter G99 form.{ref(1)} Larger systems are grouped by size, with Type A covering over 50 kW up to 1 MW and Type B from 1 MW to under 10 MW.{ref(1)}</p>
<p>Allow around 12 weeks for a typical rooftop application to reach an offer, longer where the local network is constrained. Since 2025 the queue for larger connections has been reordered on a "first ready and needed, first connected" basis.{ref(3)}</p>
<p><strong>Export limits.</strong> If the network can't take full export, the DNO may offer a connection with an export limit. A building that uses most of its output, such as a leisure centre, loses very little to a limit. Your half-hourly data shows how much you'd export at each size.</p>

<h2 id="planning">Planning permission</h2>
<p>In England, since December 2023, rooftop solar on non-domestic buildings has been permitted development with no capacity limit. Solar canopies over non-domestic car parks have their own permitted development right, within limits on height and distance from homes, but need prior approval before work starts.{ref(2)}</p>
<ul>
<li><strong>Listed buildings</strong> still need listed building consent. Many town halls, libraries and older schools are listed.</li>
<li><strong>Conservation areas and Article 4 directions</strong> can remove or limit permitted development.</li>
<li><strong>Ground-mounted arrays</strong> on council land usually need full planning permission.</li>
<li><strong>Scotland and Wales</strong> have their own rules.</li>
<li><strong>The council is also the planning authority</strong>, so keep the applicant and decision-maker roles properly separated.</li>
</ul>

<h2 id="council">Checks specific to council buildings</h2>
<div class="table-wrap"><table><thead><tr><th>Issue</th><th>What to do</th></tr></thead><tbody>
<tr><td>Schools</td><td>Plan roof works for the holidays, with safeguarding and site access agreed with the school.</td></tr>
<tr><td>Leased and operated buildings</td><td>Leisure operators, academies and tenants may need to consent, and agree who gets the savings.</td></tr>
<tr><td>Roof condition</td><td>Get a structural survey, check remaining roof life, and look for asbestos and fragile rooflights.</td></tr>
<tr><td>Fire safety</td><td>Involve your fire safety adviser and insurer early, with isolation and cable routing designed in.</td></tr>
</tbody></table></div>

<h2 id="timeline">A realistic timeline</h2>
<p>A straightforward rooftop project typically takes five to seven months from first estimate to switch-on: feasibility, survey and design, the DNO application running alongside, then contract, installation and commissioning. A programme across many buildings can run DNO applications in parallel.</p>
''' + sources(SRC),
  [('g99', 'The grid connection: G99'), ('planning', 'Planning permission'), ('council', 'Checks for council buildings'), ('timeline', 'A realistic timeline'), ('sources', 'Sources')],
  [('Do councils need planning permission for solar on their buildings?', 'In England, usually not for rooftops, because rooftop solar on non-domestic buildings is permitted development. Listed buildings, sites with an Article 4 direction and some protected areas are exceptions.'),
   ('How long does a DNO connection take?', 'Allow around 12 weeks for a typical rooftop application to reach an offer, longer where the network is constrained.')],
  [('solar-on-council-buildings.html', 'Solar on council buildings', 'Which buildings suit it.'),
   ('supply-capacity.html', 'Supply capacity', 'Headroom on your connection.'),
   ('solar-payback.html', 'Solar payback', 'What decides it.')],
  'Planning and grid connection for solar on council buildings: G99, export limits, permitted development in England since December 2023, listed buildings, schools and timelines.',
  crumbs=crumbs('Planning and grid connection', 'solar-planning-and-grid.html')))

# ── PAYING FOR SOLAR ────────────────────────────────────────────────────
SRC = [
    ('Salix Finance: Public Sector Decarbonisation Scheme update', 'https://www.salixfinance.co.uk/news/public-sector-decarbonisation-scheme'),
    ('GOV.UK: Local Power Plan (February 2026)', 'https://www.gov.uk/government/publications/local-power-plan/local-power-plan-accessible-webpage'),
    ('GOV.UK: Great British Energy to cut energy bills for community facilities',
     'https://www.gov.uk/government/news/great-british-energy-to-cut-energy-bills-for-community-facilities'),
    ('National Wealth Fund: Regional Project Accelerator offer (PDF)',
     'https://www.nationalwealthfund.org.uk/media/f4ejsd5y/nwf-regional-project-accelerator-2283217992694332a6e0556257563263.pdf'),
    ('Explanatory Memorandum to SI 2022/405, business rates exemption for renewable plant',
     'https://www.legislation.gov.uk/uksi/2022/405/pdfs/uksiem_20220405_en.pdf'),
]
PAGES.append(guide_page(
  'paying-for-solar.html',
  'Paying for solar on council buildings',
  'Paying for solar on council buildings',
  'Capital, borrowing, grants and power purchase agreements each suit different councils and buildings. Here is how they compare.',
  'How councils pay for solar: capital, prudential borrowing, the National Wealth Fund, Great British Energy grants, PPAs, accounting and business rates.',
  f'''
<p class="answer">Councils usually pay for solar from capital, often funded by borrowing repaid from the savings, with grant where it's available, or through a power purchase agreement (PPA) where a funder owns the system and the council buys its electricity. Buying gives the most value over the system's life; a PPA needs no capital.</p>

<h2 id="routes">The main routes</h2>
<div class="table-wrap"><table><thead><tr><th>Route</th><th>Capital needed</th><th>Who owns it</th><th>Best for</th></tr></thead><tbody>
<tr><td>Capital, funded by borrowing</td><td>All of it, repaid from savings</td><td>The council</td><td>High-use buildings with a long future</td></tr>
<tr><td>Grant plus capital</td><td>Part</td><td>The council</td><td>Projects that fit an open funding round</td></tr>
<tr><td>Power purchase agreement</td><td>None</td><td>The funder, often transferring at the end</td><td>Councils short of capital, or bundles of buildings</td></tr>
<tr><td>Partnership finance</td><td>Shared</td><td>Depends on the deal</td><td>Large programmes with a long-term partner</td></tr>
</tbody></table></div>

<h2 id="funding">Grants and lending</h2>
<p>PSDS isn't funding new projects beyond those already awarded.{ref(1)} Great British Energy's Local Power Plan, published in February 2026, backs local and community energy, including solar on public buildings.{ref(2)} Mayoral authorities have shared £10 million for solar, batteries and EV chargers on community buildings.{ref(3)} For borrowing, the National Wealth Fund offers local authorities lending at gilts plus 40 basis points for strategically important projects.{ref(4)} See <a href="decarbonisation-funding.html">funding routes</a>.</p>

<h2 id="ppa">Power purchase agreements</h2>
<p>A funder designs, installs, owns, insures and maintains the system, and you pay for the electricity you use at an agreed rate per kWh. Terms typically run 10 to 25 years. Before signing, check:</p>
<ul>
<li><strong>The rate and the escalator.</strong> A low starting rate rising steeply can end up dearer than the grid.</li>
<li><strong>The accounting.</strong> Ask your finance team early whether it would be treated as a lease.</li>
<li><strong>Disposals.</strong> What happens if a building is sold, closed or rebuilt during the term. Match terms to your asset strategy.</li>
<li><strong>The end of the term.</strong> Transfer, extension or removal.</li>
<li><strong>Operated buildings.</strong> Leisure operators and academies must agree, and the term should fit their contracts.</li>
</ul>
<p>Bundling buildings into one PPA can get better terms than single sites. You only pay for what you use, so measuring the share used on site from half-hourly data shapes the offer.</p>

<h2 id="rates">Business rates</h2>
<p>In England, on-site renewable generation, and batteries used with it, is exempt from business rates from April 2022.{ref(5)}</p>
<p class="note">General information only, not financial or accounting advice. Check with your finance team.</p>

<h2 id="choose">Which route suits you?</h2>
<ul>
<li><strong>Council with borrowing headroom and high-use buildings:</strong> buy, funded by borrowing repaid from savings.</li>
<li><strong>Council short of capital:</strong> compare a bundled PPA.</li>
<li><strong>Large programme:</strong> consider a partner. See <a href="energy-partnerships.html">long-term energy partnerships</a>.</li>
</ul>
<p>The <a href="solar-calculator.html">solar calculator</a> shows buying and a PPA side by side for each building.</p>
''' + sources(SRC),
  [('routes', 'The main routes'), ('funding', 'Grants and lending'), ('ppa', 'Power purchase agreements'), ('rates', 'Business rates'), ('choose', 'Which route suits you'), ('sources', 'Sources')],
  [('Can councils get solar without capital?', 'Yes, through a power purchase agreement, where a funder owns the system and the council buys its electricity. Bundling several buildings can improve the terms.'),
   ('Does the National Wealth Fund lend to councils for solar?', 'It lends to local authorities for strategically important projects, at gilts plus 40 basis points. Smaller solar schemes are more often funded through ordinary prudential borrowing.')],
  [('decarbonisation-funding.html', 'Funding routes', 'Current routes for councils.'),
   ('solar-payback.html', 'Solar payback', 'What decides it.'),
   ('delivery-models.html', 'Delivery models compared', 'PPAs alongside other routes.')],
  'Paying for solar on council buildings: capital and borrowing, Great British Energy grants, National Wealth Fund lending, PPAs, accounting and the business rates exemption.',
  crumbs=crumbs('Paying for solar', 'paying-for-solar.html')))
