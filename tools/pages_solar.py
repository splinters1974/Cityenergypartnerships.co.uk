"""
Solar sizing from half-hourly data, for council buildings: why the share of
output used on site decides the value, what HH data shows before sizing, how
building types differ, and how the analyser hands over to the calculator.

The leisure centre figure (every unit used up to about 180 kWp) comes from the
worked example (site/samples/example-leisure-centre.csv), locked in
analyser/tests/website-claims.test.ts.

REVIEW EACH APRIL: the Ofgem SEG scope, the business rates reference, and the
calculator's assumptions.
"""
from kit import (NAV_PARENT, Page, photo, SOLAR_URL, guide, page_hero, faq_section, sources,
                 toc, updated_line)
from pages_guides import HOME

FILE = 'solar.html'
CALC = SOLAR_URL
SOLAR_CONTACT = 'contact.html?src=solar'
CRUMBS = [HOME, ('Solar calculator', SOLAR_URL), ('Sizing from half-hourly data', FILE)]
NAV_PARENT[FILE] = SOLAR_URL


def ref(*n):
    return f'<sup><a href="#sources">{",".join(str(x) for x in n)}</a></sup>'


SRC = [
    ('How the solar calculator works (method and assumptions)', 'solar-calculator-method.html'),
    ('Ofgem: Smart Export Guarantee (SEG)', 'https://www.ofgem.gov.uk/environmental-and-social-schemes/smart-export-guarantee-seg'),
    ('Solar planning permission and grid connection', 'solar-planning-and-grid.html'),
    ('Explanatory Memorandum to SI 2022/405, business rates exemption for renewable plant',
     'https://www.legislation.gov.uk/uksi/2022/405/pdfs/uksiem_20220405_en.pdf'),
    ('Paying for solar on council buildings', 'paying-for-solar.html'),
    ('Department for Energy Security and Net Zero: Energy Trends section 6, renewables (table ET 6.1, solar generation by quarter)',
     'https://www.gov.uk/government/statistics/energy-trends-section-6-renewables'),
    ('GOV.UK: Standard Assessment Procedure (SAP 10.3)', 'https://www.gov.uk/guidance/standard-assessment-procedure'),
]

FAQS = [
    ('Will a council building use all the solar it generates?',
     "It depends on the building. A leisure centre with a pool often uses almost all of a well-sized system's output, because pool plant runs "
     "around the clock. Schools, libraries and offices that close at weekends or in holidays export more. Measure it from the building's own half-hourly data."),
    ('Is the 80% default in the solar calculator right?',
     "It's a starting guess. For leisure centres it's usually too cautious; for schools it can be too generous. The analyser replaces it with "
     "the share measured from your data at each system size."),
    ('Should schools have smaller solar systems?',
     "Often, yes, unless there's a battery, holiday use of the building or a good export arrangement. The summer holiday is the sunniest and emptiest stretch of a school's year."),
    ('Do I need a battery?',
     "Not usually on a building that uses most of its output, such as a leisure centre. A battery can help where a lot is exported, for example "
     "a school in summer or a depot charging vehicles overnight. Check how much the building exports at your chosen size first."),
]
TOC = [('why', 'Why measure before you size'), ('share', 'The figure that matters most'), ('data', 'What your data shows'),
       ('types', 'How council buildings differ'), ('how', 'From data to estimate'), ('calculator', 'What the calculator does'),
       ('limits', 'What this can and cannot tell you'), ('questions', 'Questions people ask'), ('sources', 'Sources')]

MAIN = f'''{updated_line()}
<p class="answer">Solar on a council building is worth most when it's sized to what that building uses during the day. A leisure centre with a pool uses almost all of a well-sized system's output; a school, empty through the sunniest weeks, can export much of it. Your half-hourly data measures the share at each system size, replacing the guess most estimates start from. The analyser passes the measured figure to the <a href="{SOLAR_URL}"><strong>solar calculator</strong></a>, which works out what fits, what it costs and how soon it pays back.</p>

<h2 id="why">Why measure before you size</h2>
<ul>
<li><strong>Every unit used on site replaces a unit bought</strong> at the full import price.{ref(1)} Export earns far less: under the Smart Export Guarantee, a supplier pays for exported power from systems up to 5 MW, at a rate the supplier sets.{ref(2)}</li>
<li><strong>Rooftops rarely need planning permission in England</strong>, though listed buildings, conservation areas and car park canopies need more care, and almost every system needs network operator approval under G99.{ref(3)}</li>
<li><strong>On-site renewable plant is exempt from business rates in England</strong> from April 2022, which matters because councils pay rates on many of their buildings.{ref(4)}</li>
<li><strong>There are ways to pay without capital.</strong> Power purchase agreements need none, and grant rounds have funded solar on schools and community buildings.{ref(5)}</li>
</ul>
{photo('solar-carport-depot', 'Solar canopies over parked vehicles at a depot', 'Depots and leisure centres usually use most of their solar output. Schools need more careful sizing.')}

<h2 id="share">The figure that matters most: the share you use yourself</h2>
<p>At a 25p unit price, each kWh of solar used on site saves 25p, while each kWh exported earns about 5p, the rate the calculator assumes.{ref(1)} That five-to-one gap means the share used on site moves the result more than almost any other input.</p>
<p>The calculator starts at 80% if you don't measure it.{ref(1)} For a leisure centre that's usually too cautious. For a school or a library that closes at weekends, it can be too generous at almost any size. Half-hourly data settles it.</p>

<h2 id="data">What your half-hourly data shows before you size anything</h2>
<div class="table-wrap"><table><thead><tr><th>What the data shows</th><th>Why it matters for solar</th></tr></thead><tbody>
<tr><td>Summer daytime demand, weekdays and weekends</td><td>Sets how much output you can use. About three quarters of a year's solar output comes from April to September.{ref(6)}</td></tr>
<tr><td>Base load</td><td>What's running on a sunny Sunday afternoon. In a leisure centre it's high, which is why so little is exported.</td></tr>
<tr><td>School holidays</td><td>The summer holiday is the sunniest stretch of the year, and the emptiest for a school.</td></tr>
<tr><td>Cooling on hot afternoons</td><td>Gym and office cooling line up with peak solar, so solar trims the year's highest import.</td></tr>
<tr><td>Peaks against agreed capacity</td><td>Background for the network operator's G99 assessment, and headroom for heat pumps later.</td></tr>
</tbody></table></div>

<h2 id="types">How council buildings differ</h2>
<p>In our <a href="example-leisure-centre-analysis.html">worked leisure centre example</a>, the centre would use every unit from a solar system of up to about 180 kWp, because pool plant runs around the clock. Depots and civic offices use most of their output on weekdays. Schools and libraries need smaller systems for the same roof, or a battery or export arrangement to make a bigger one pay. See <a href="solar-on-council-buildings.html">solar on council buildings</a>.</p>

<h2 id="how">From your data to a solar estimate</h2>
<ol>
<li><strong>Load a year of half-hourly data</strong> for each main meter into the <a href="analyser/">analyser</a>. It runs in your browser. Need the files? See <a href="get-your-data.html">getting half-hourly data</a>.</li>
<li><strong>Open the building's Solar tab.</strong> Add the postcode to set the sunshine for your area. The tab shows output, share used on site and share of the building's electricity at each size.</li>
<li><strong>Choose "Size solar for this site".</strong> The calculator opens with your figures. Draw the roofs and car parks on the map, and it sets the share used on site for the system that fits, then works out cost, savings and payback.</li>
</ol>
<p>Only the annual use, the share used on site at a dozen sizes and the postcode, if entered, are passed, after the # in the web address. See the <a href="privacy.html">privacy notice</a>.</p>

<h2 id="calculator">What the solar calculator does</h2>
<p>The <a href="{SOLAR_URL}">solar calculator</a> on this site uses the same method as the UK Solar Calculator, built by the same team.</p>
<ul>
<li><strong>Measures roofs and car parks</strong> from satellite imagery or dimensions you enter, for pitched and flat roofs, ground mounts and carports.{ref(1)}</li>
<li><strong>Estimates generation at your postcode</strong> from the SAP 10.3 regional sunshine data.{ref(1, 7)}</li>
<li><strong>Prices the system</strong> from UK benchmarks per kWp, including an inverter replacement in year 13.{ref(1)}</li>
<li><strong>Compares buying with a PPA</strong> over 25 years, and models a battery if you want one.{ref(1)}</li>
</ul>
{photo('solar-site-team', 'An installation team checking solar panels on a flat roof', 'An estimate tells you whether to take the next step. A survey, a structural check and a network operator offer give you the real cost.')}

<h2 id="limits">What this can and cannot tell you</h2>
<p>The analyser's estimate uses a typical UK solar day scaled to your region and the UK's seasonal pattern. It doesn't know about cloudy weeks, shading from plant or neighbouring buildings, roof orientation, or changes you'll make, such as adding heat pumps or EV charging. Treat it as a planning figure. The calculator's results are estimates, not a quotation.{ref(1, 3)}</p>
{faq_section(FAQS)}
{sources(SRC)}'''

SIDE = f'''{toc(TOC)}
    <div class="side-cta"><strong>Size solar for your site</strong><p>Postcode, roof and energy price. Results in seconds, with a 25-year report.</p><a href="{CALC}" class="btn">Open the solar calculator</a></div>'''

END = f'''<section class="cta-strip">
  <div class="cta-strip-inner">
    <h2 class="cta-strip-title">Measure it, then size it</h2>
    <div class="cta-strip-btns">
      <a href="analyser/" class="btn btn-gold btn-lg">Upload HH data</a>
      <a href="{CALC}" class="btn btn-outline-white btn-lg">Open the solar calculator</a>
    </div>
    <p class="cta-strip-lead">Both are free, with no sign-up. Want to talk it through? <a href="{SOLAR_CONTACT}" style="color:inherit;text-decoration:underline">Get in touch</a>.</p>
  </div>
</section>'''


PAGES = [Page(
    FILE, 'Council solar sizing from half-hourly data | City Energy Partnerships',
    'How much solar would a council building use? Measure it from half-hourly data, building by building, then size and cost it in the solar calculator.',
    page_hero('Solar', 'Size solar from how each building really runs',
              "A leisure centre uses almost everything solar generates; a school doesn't. Your half-hourly data shows exactly how much, at every system size.",
              crumbs=CRUMBS, image='solar')
    + guide(MAIN, SIDE).replace('<div class="side-cta"><strong>Try it on your own data</strong>', '<div class="side-cta"><strong>Measure it from your data</strong>', 1)
    + END,
    crumbs=CRUMBS, faqs=FAQS, article=True, section='Core pages',
    summary='Sizing solar for council buildings from half-hourly data: why the share used on site decides value, how leisure centres, depots, offices and schools differ, and how the analyser passes the figure to the solar calculator.')]
