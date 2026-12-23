"""
The core pages: home, how it works, getting your data, FAQ, contact, thanks,
privacy and 404. Bodies are HTML; metadata for search and AI tools is added
in core_pages() at the bottom.

Written for a general business reader, in the voice of the team that runs the
site ("we"). Explain terms on first use; write as much as the reader needs.
"""
import kit
from kit import (UPDATED_MARK, CONTACT_EMAIL, CONTACT_NAME, OPERATOR, OPERATOR_URL, SOLAR_URL, APP, Page,
                 cta, photo, faq_section, guide, page_hero, related, updated_line, GUIDE_PDF, guide_download, sources)
from pages_data import GOV_OFFER

# Forms are handled by Netlify Forms: Netlify finds forms marked data-netlify in the published HTML,
# stores each submission in the project's Forms tab and emails it to whoever is set under
# Forms > Form notifications. No address is in the page code.
FORM_ENDPOINT = 'thanks.html'

HOME = ('Home', 'index.html')
GUIDES = ('Guides', 'guides.html')

PAGES = {}

# ── HOME ────────────────────────────────────────────────────────────────
def _card(f, title, text, more='Read the guide'):
    from kit import link_card
    return link_card(f, title, text, more)


HOME_FAQ = [
  ('What is City Energy Partnerships?',
   'A free half-hourly energy analyser and a set of sourced guides for UK councils decarbonising their own buildings. Load a year of readings for every metered building and it ranks them side by side, so you know where to start.'),
  ('Is it really free, and is our data uploaded?',
   'It is free, with no account. Nothing is uploaded: the analysis runs in your web browser and the meter files stay on your computer.'),
  ('What do we need to get started?',
   'One half-hourly file per electricity meter, ideally twelve months, from your supplier, energy bureau or buying organisation. Chrome or Edge on a laptop or desktop. <a href="get-your-data.html">How to get the data</a>.'),
  ('Which buildings should we look at first?',
   'Usually leisure centres and the largest offices, because that is where the money is, then the worst performers within each building type. The analyser ranks them for you. <a href="building-types.html">Building types compared</a>.'),
  ('Is there still grant funding for council buildings?',
   'Less than there was. The Public Sector Decarbonisation Scheme is not taking new projects in England, so councils now combine smaller grants with borrowing and partner finance. The <a href="funding-tracker.html">funding tracker</a> shows what is open this month.'),
  ('Can you help us deliver a programme?',
   'Yes. <a href="contact.html">Book a free 30-minute estate review</a> to talk through priorities, business cases, funding and delivery models, from a framework call-off to a long-term partnership.'),
]


PAGES['index.html'] = ('Council estate energy analysis and decarbonisation | City Energy Partnerships',
  'Free tools for UK councils: analyse half-hourly data for every building on the estate, rank schools, leisure centres and offices, check heat pump headroom and plan decarbonisation.',
  f"""<div class="hero-wrap">
<div class="hero-media" aria-hidden="true"><picture><img src="images/photos/solar-carport-depot.jpg" srcset="images/photos/solar-carport-depot-800.jpg 800w, images/photos/solar-carport-depot.jpg 1600w" sizes="100vw" width="1600" height="900" alt="" fetchpriority="high"></picture></div>
<section class="hero" aria-labelledby="hero-h">
  <div class="hero-copy">
    <p class="hero-audience">For councils, combined authorities and their energy, estates and climate teams across the UK</p>
    <h1 id="hero-h">Decarbonising a council estate isn't 200 projects. It's one programme.</h1>
    <p class="hero-lead">Upload the half-hourly readings for every metered building you run. In a few minutes you'll see schools, leisure centres, offices, libraries and depots ranked side by side: where the waste is, which buildings have room for heat pumps, and which would use the most solar.</p>
    <p class="hero-check">Free, with no sign-up. Your data stays on your computer. Not sure where to find it? <a href="get-your-data.html">Here's how</a>.</p>
    <div class="hero-points">
      <div><strong>Whole estate at once</strong><span>One file per meter, every building ranked</span></div>
      <div><strong>Heat pump headroom</strong><span>Winter peaks against agreed capacity</span></div>
      <div><strong>Solar from your profile</strong><span>Measured share used, building by building</span></div>
    </div>
  </div>
  <div class="start-card">
    <h2>Step 1: upload your estate's HH data</h2>
    <p>An Excel or CSV file for each meter, ideally 12 months. All the common supplier and bureau layouts work.</p>
    <a href="analyser/" class="btn btn-gold btn-lg">Analyse my estate</a>
    <p class="start-sample"><a href="analyser/#sample-estate">Or try a sample council estate first</a></p>
    <div class="start-result">
      <div class="k">Then plan it as a programme</div>
      <div class="big">1 list</div>
      <div class="small">of buildings in priority order, from measured data rather than floor area and guesswork.</div>
    </div>
    <p class="or">Weighing up how to deliver it? <a href="energy-partnerships.html">Read about long-term energy partnerships</a>.</p>
  </div>
</section>
</div>

<section class="section home-answer">
  <div class="section-inner" style="max-width:900px">
    <p class="answer">City Energy Partnerships is a free half-hourly energy analyser and a set of sourced guides for UK councils. Load a year of readings for every metered building and it ranks your schools, leisure centres, offices, libraries and depots side by side, by base load, out-of-hours use, headroom for heat pumps and how much solar each would use. It all runs in your browser, so meter data never leaves your computer.</p>
  </div>
</section>

<section class="section band-mist home-funding">
  <div class="section-inner" style="max-width:900px">
    <h2 class="section-title">What funding is open this month?</h2>
    <p>Grant rounds open and close fast. The funding tracker lists what's open now, what's recently closed and what's expected across England, Scotland and Wales, plus the frameworks you can buy through. Every row is sourced and re-checked monthly.</p>
    <p style="margin-top:20px"><a href="funding-tracker.html" class="btn btn-teal">Open the funding tracker</a></p>
  </div>
</section>

<section class="section">
  <div class="section-inner">
    <div class="head-row">
      <h2 class="section-title">From meter data to a programme you can fund and deliver</h2>
      <p>Most councils already have half-hourly data for their larger buildings: suppliers and energy bureaux record it for billing. It's the evidence behind almost every decarbonisation decision, so the journey starts there.</p>
    </div>
    <div class="steps steps-5">
      <div><div class="step-head"><span class="step-n">1</span><span class="step-line"></span></div><h3>Upload</h3><p>Drag in one file per meter for every building. The analyser checks the readings, flags gaps and clock changes, and builds each building's year.</p></div>
      <div><div class="step-head"><span class="step-n">2</span><span class="step-line"></span></div><h3>Rank</h3><p>Set each building's type (school, leisure centre, office, library, depot) and see base load, out-of-hours use and unusual days, priced at your rates and ranked across the estate.</p></div>
      <div><div class="step-head"><span class="step-n">3</span><span class="step-line"></span></div><h3>Check headroom</h3><p>Compare each supply's peaks with its agreed capacity, and test the load from a heat pump or EV chargers before anyone designs one.</p></div>
      <div><div class="step-head"><span class="step-n">4</span><span class="step-line"></span></div><h3>Size solar</h3><p>Measure how much of a solar system's output each building would use, then map roofs and car parks in the <a href="solar-calculator.html">solar calculator</a>.</p></div>
      <div><div class="step-head"><span class="step-n">5</span><span class="step-line"></span></div><h3>Programme</h3><p>Download estate and building reports for your climate action plan, a capital bid, a funding application or a market engagement exercise.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-inner split">
    <div>
      <span class="section-kicker">Worked example</span>
      <h2 class="section-title">What a year of data showed at one leisure centre</h2>
      <p class="section-lead">We ran a year of readings from a made-up council leisure centre with a 25 metre pool through the analyser. It found pool hall plant that had stopped setting back at night, a hard limit on heat pump size, and a building that would use every unit of a well-sized solar system.</p>
      <p style="margin-top:24px"><a href="example-council-estate-analysis.html" class="btn btn-outline">See a whole estate analysed</a> <a href="example-leisure-centre-analysis.html" style="margin-left:16px;color:var(--blue);text-decoration:underline">One building in depth</a> <a href="sample-report.html" style="margin-left:16px;color:var(--blue);text-decoration:underline">Sample report</a></p>
    </div>
    <div class="stat-grid" style="grid-template-columns:1fr;margin:0">
      <div><strong>+18 kW</strong><span>on the base load from September, when the pool hall plant stopped setting back</span></div>
      <div><strong>60 kW</strong><span>heat pump fits its 250 kVA supply through winter. A 90 kW one doesn't</span></div>
      <div><strong>100%</strong><span>of a 184 kWp solar system's output used on site</span></div>
    </div>
  </div>
</section>

<section class="section band-mist">
  <div class="section-inner">
    <div class="head-row">
      <h2 class="section-title">Why councils find this hard</h2>
      <p>Climate emergency dates are close, the main grant scheme has closed, and the estate is hundreds of buildings of every age and type. <a href="council-estate-decarbonisation.html" style="color:var(--blue);text-decoration:underline">Read the full picture</a>.</p>
    </div>
    <div class="reasons">
      <div><h3>Targets set in 2019</h3><p>Most councils declared a climate emergency and many set net zero dates for their own operations of 2030 or soon after. <a href="council-net-zero-targets.html">Council net zero targets</a>.</p></div>
      <div><h3>The grant scheme has closed</h3><p>The Public Sector Decarbonisation Scheme is delivering projects already awarded, with no future funding. Great British Energy, the National Wealth Fund and partnerships fill some of the gap. <a href="decarbonisation-funding.html">Funding routes</a>.</p></div>
      <div><h3>Hundreds of buildings</h3><p>Schools, pools, offices, libraries, depots and street lights each need a different answer. Picking them off one grant at a time is slow and costly. <a href="building-types.html">Building types</a>.</p></div>
      <div><h3>The grid connection</h3><p>Heat pumps add winter load. Headroom on each supply decides what is possible, and when. <a href="supply-capacity.html">Supply capacity and headroom</a>.</p></div>
      <div><h3>Heat networks are coming</h3><p>Heat network zoning will designate areas of English towns and cities where buildings may be required to connect. Council buildings will often be the anchor loads. <a href="heat-networks.html">Heat networks and zoning</a>.</p></div>
      <div><h3>Delivery capacity</h3><p>Few councils have the in-house team to design, procure and deliver at the pace their targets need. That's why long-term partnerships are back on the table. <a href="energy-partnerships.html">Energy partnerships</a>.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-inner split">
    <div>
      <span class="section-kicker">The partnership approach</span>
      <h2 class="section-title">Treat the estate as one programme, with one partner</h2>
      <p class="section-lead">A growing number of councils have stopped running decarbonisation as a list of separate projects. They bundle buildings into a pipeline, bring in long-term private finance and delivery capacity through a partnership, and keep control through clear governance and shared targets.</p>
      <ul class="ticks">
        <li><strong>One pipeline</strong>: every building assessed and prioritised from measured data</li>
        <li><strong>Blended money</strong>: grants where they exist, borrowing and partner finance for the rest</li>
        <li><strong>Long-term delivery</strong>: a partner contracted for years, not one project</li>
        <li><strong>Local value</strong>: social value, jobs and community energy written into the contract</li>
      </ul>
      <p style="margin-top:24px"><a href="energy-partnerships.html" class="btn btn-outline">How energy partnerships work</a> <a href="delivery-models.html" style="margin-left:16px;color:var(--blue);text-decoration:underline">Compare delivery models</a></p>
    </div>
    <div>{photo('board-review', 'A council team reviewing an estate decarbonisation programme around a meeting table')}</div>
  </div>
</section>

<section class="section privacy-band">
  <div class="section-inner">
    <h2 class="section-title">Built for local government information governance</h2>
    <p class="section-lead">The analyser does all its work inside your web browser. Meter files are read on your own computer and are never sent to us or anyone else. There is no personal data involved, no account and no tracking.</p>
    <div class="reasons">
      <div><h3>Nothing uploaded</h3><p>No server is involved in the analysis. Once the page has loaded, you can disconnect from the internet and carry on working.</p></div>
      <div><h3>No account</h3><p>No sign-up, no email address needed to analyse. Analytics cookies are used only to count visits, and you can turn them off.</p></div>
      <div><h3>You keep the results</h3><p>Reports, spreadsheets and project files are saved to your computer. Save a project to come back to it later.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-inner split">
    <div>
      <span class="section-kicker">Who it's for</span>
      <h2 class="section-title">Council energy, property and climate teams</h2>
      <p class="section-lead">Built for the people who have to turn a climate action plan into buildings that actually change: energy managers, corporate property and estates teams, climate and sustainability officers, capital programme teams and finance. In district, county, unitary and metropolitan councils, and in combined authorities.</p>
      <ul class="ticks">
        <li><strong>Schools</strong>: waste in holidays and at weekends, and solar that fits term time</li>
        <li><strong>Leisure centres and pools</strong>: the biggest single energy users on most estates</li>
        <li><strong>Civic offices</strong>: half-empty buildings still lit and heated as if full</li>
        <li><strong>Libraries and community buildings</strong>: many small sites, one way to rank them</li>
        <li><strong>Depots and fleet</strong>: capacity for electric vehicles</li>
      </ul>
      <p style="margin-top:24px"><a href="building-types.html" class="btn btn-outline">Find your building type</a></p>
    </div>
    <div>{photo('switchroom-tablet', 'Engineers checking electrical switchgear with a tablet in a plant room')}</div>
  </div>
</section>

<section class="section band-mist">
  <div class="section-inner">
    <div class="head-row">
      <h2 class="section-title">Guides</h2>
      <p>Plain answers to the questions council teams ask, each sourced and dated.</p>
    </div>
    <div class="link-grid" style="margin-top:36px">
      {_card('council-estate-decarbonisation.html', 'The council estate challenge', 'Targets, funding, buildings, heat and delivery capacity in one place, and where to start.')}
      {_card('energy-partnerships.html', 'Long-term energy partnerships', 'How councils bundle an estate into one programme with a private partner.')}
      {_card('decarbonisation-funding.html', 'Funding routes', 'What replaced the Public Sector Decarbonisation Scheme, and what to do now.')}
    </div>
    <div class="home-more">
      <div><h3>Decarbonisation</h3><ul><li><a href="council-net-zero-targets.html">Council net zero targets</a></li><li><a href="delivery-models.html">Delivery models compared</a></li><li><a href="heat-networks.html">Heat networks and zoning</a></li><li><a href="solar-on-council-buildings.html">Solar on council buildings</a></li><li><a href="building-types.html">Building types</a></li></ul></div>
      <div><h3>Solar</h3><ul><li><a href="solar-calculator.html">The solar calculator</a></li><li><a href="solar.html">Sizing solar from half-hourly data</a></li><li><a href="solar-calculator-method.html">How the calculator works</a></li><li><a href="solar-cost.html">What solar costs</a></li><li><a href="solar-planning-and-grid.html">Planning and grid connection</a></li><li><a href="paying-for-solar.html">Paying for solar</a></li></ul></div>
      <div><h3>Your data</h3><ul><li><a href="get-your-data.html">Getting your half-hourly data</a></li><li><a href="base-load.html">Base load</a></li><li><a href="supply-capacity.html">Supply capacity and kVA</a></li><li><a href="reading-a-heatmap.html">Reading a heatmap</a></li><li><a href="non-energy-charges.html">Non-energy charges</a></li><li><a href="glossary.html">Glossary</a></li></ul></div>
    </div>
    <p style="margin-top:24px"><a href="guides.html" class="btn btn-outline">All guides</a></p>
  </div>
</section>

<section class="section">
  <div class="section-inner" style="max-width:860px">
    <h2 class="section-title" id="questions">Questions councils ask</h2>
    <div class="faq" style="margin-top:24px">
      {''.join(f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in HOME_FAQ)}
    </div>
    <p style="margin-top:24px"><a href="faq.html" class="btn btn-outline">More questions and answers</a></p>
  </div>
</section>

{cta('Want help turning results into a programme?', 'We help councils prioritise the estate, build the business case, find the funding and choose the right delivery model, from a single framework call-off to a long-term partnership.')}
""")

# ── HOW IT WORKS ────────────────────────────────────────────────────────
PAGES['how-it-works.html'] = ('How the council estate energy analyser works | City Energy Partnerships',
  'How the free analyser turns half-hourly data for council buildings into findings: file checks, building type presets, base load, out-of-hours use, headroom and solar.',
  page_hero('How it works', 'What the analyser does with your data',
            'From the file your supplier or bureau sends to the figures in the report, step by step. Every finding in the analyser also has a "show calculation and evidence" link with the full working.',
            crumbs=[HOME, ('How it works', 'how-it-works.html')], image='how-it-works') +
  guide(updated_line() + '''
<p class="answer">You load one half-hourly file per meter. The analyser checks the readings, applies the right calendar for each building (a school, a leisure centre, an office, a library, a depot or a 24-hour site), measures base load and peaks, prices the patterns at your rates, ranks every building across the estate, tests headroom for new load such as heat pumps, and estimates how much solar each building would use. It runs in your browser, so the meter data never leaves your computer.</p>
''' + photo('switchroom-tablet', 'Engineers checking electrical switchgear with a tablet', 'The analyser points to where and when. Someone who knows the building works out why.') + guide_download('Want the practical steps?') + '''

<h2 id="files">1. Loading the meter files</h2>
<p>Each file becomes a site. A council estate usually means dozens or hundreds of half-hourly meters: civic offices, leisure centres, schools, depots, libraries, museums, car parks and more. Load them all at once. Excel (.xlsx, .xls) and CSV both work, in any of the three layouts suppliers, bureaux and monitoring systems use: one day per row with 48 readings, one day per column, or one timestamped reading per row. The analyser shows how it read each file, including whether readings were kWh or kW and what it ignored. Files longer than a year are analysed over the last 12 months by default, while the trend charts use everything.</p>
<p>Meters behind the same connection, such as two incomers on one civic centre, can be grouped so capacity is checked against their combined demand.</p>

<h2 id="checks">2. Checking the readings first</h2>
<p>Bad data makes confident-looking wrong answers, so the checks come before any figures:</p>
<ul>
<li>missing half hours are left out, never treated as zero</li>
<li>whole days of zeros, and two-hour runs of exact zeros inside normal days, are flagged as likely data faults</li>
<li>the two clock-change days and any duplicate dates are held back for you to review</li>
<li>isolated spikes far above the normal peak are listed</li>
</ul>
<p>Each site gets a Good, Check or Poor rating. You can exclude readings you know are wrong, with a note of why, and the note stays with the analysis.</p>

<h2 id="calendar">3. The right calendar for each building</h2>
<p>New sites start on the <strong>civic office</strong> preset: open 07:00 to 19:00 on weekdays. Set each building to its own preset in one go: <strong>school</strong>, <strong>leisure centre or pool</strong>, <strong>library or community centre</strong>, <strong>depot</strong>, <strong>market, museum or visitor attraction</strong>, or <strong>24-hour site</strong> for care homes, control rooms and hostels. Then add term dates, evening lettings and closures. The calendar is marked unconfirmed until you check it, and findings that depend on it carry lower confidence until you do.</p>

<h2 id="base">4. Base load, and use while closed</h2>
<p><strong>Base load</strong> is the 5th percentile of valid half-hourly demand: the level the building stays above 95% of the time. In a leisure centre that's pool pumps and air handling; in an office it's IT, lifts, fridges and anything left on. The analyser also charts it month by month, because a step that doesn't follow the weather is often a fault, such as a ventilation setback that stopped working. See <a href="base-load.html">base load</a>.</p>
<p><strong>Closed-hours excess</strong> is the electricity used outside opening hours above the base load, priced at your rates and split by weeknights, Saturdays, Sundays and bank holidays. Buildings are ranked by it across the estate, so the worst school or office gets looked at first. See <a href="out-of-hours-electricity.html">out-of-hours use</a>.</p>

<h2 id="costs">5. Costs and annual figures</h2>
<p>Costs use the unit rates you enter, flat or by time of day, and leave out standing, capacity and other fixed charges. They're what a pattern costs now, not a promised saving. Annual figures are scaled from the valid hours: marked indicative below about 11 months of good data, and withheld below six.</p>

<h2 id="findings">6. Findings, impact and confidence</h2>
<p>Every finding carries two ratings. <strong>Impact</strong> reflects its cost and share of use. <strong>Confidence</strong> reflects the data quality, how many comparable days there were and whether the calendar is confirmed. High impact with low confidence means check before you quote it in a cabinet report.</p>

<h2 id="capacity">7. Capacity and headroom</h2>
<p>Enter the agreed supply capacity in kVA from the bill and a power factor (0.95 if you don't know it). The analyser compares every half hour with it, keeps a safety margin, and reports the firm headroom: the constant extra load that fits in every half hour. You can then test a specific load, such as a 60 kW heat pump running October to April or depot EV chargers overnight, and see how many half hours it would breach. It's an early screen; only the network operator can confirm capacity. See <a href="supply-capacity.html">supply capacity and headroom</a>.</p>

<h2 id="solar">8. Solar</h2>
<p>The Solar tab overlays a typical UK solar day, scaled to your region, on the building's own readings to estimate how much of a system's output it would use at a dozen sizes. <strong>Size solar for this site</strong> opens the <a href="solar-calculator.html">solar calculator</a> with that summary, so you can draw the roofs and car parks and see cost, savings and payback. The readings themselves are never passed. See <a href="solar.html">sizing solar from half-hourly data</a>.</p>

<h2 id="limits">What it can't tell you</h2>
<ul>
<li>A main meter shows when electricity is used, not which plant uses it. Findings are things to check on site.</li>
<li>Import meters miss what on-site solar supplies. Load the generation meter as its own file to see total demand.</li>
<li>Gas and heat aren't analysed yet, and figures aren't weather-adjusted.</li>
<li>Smaller buildings on non-half-hourly meters need their data from the supplier or a smart meter first.</li>
<li>Carbon uses one conversion factor for the year, which you choose.</li>
</ul>
''' + related([('example-leisure-centre-analysis.html', 'Worked example', 'The method applied to one leisure centre, step by step.'),
               ('base-load.html', 'Base load', 'The part of the bill that never switches off.'),
               ('supply-capacity.html', 'Supply capacity', 'Headroom for heat pumps and EV charging.')]), '''    <nav class="toc" aria-label="On this page"><div class="toc-title">On this page</div><ol>
      <li><a href="#files">Loading the meter files</a></li><li><a href="#checks">Checking the readings</a></li><li><a href="#calendar">The right calendar</a></li><li><a href="#base">Base load and use while closed</a></li><li><a href="#costs">Costs and annual figures</a></li><li><a href="#findings">Findings</a></li><li><a href="#capacity">Capacity and headroom</a></li><li><a href="#solar">Solar</a></li><li><a href="#limits">What it can't tell you</a></li></ol></nav>''')
  + cta('Try it on your own estate', "It's free, there's no sign-up, and nothing is uploaded."))

# ── GET YOUR DATA ───────────────────────────────────────────────────────
GET_DATA_FAQS = [
    ('Who holds half-hourly data for council buildings?', 'The electricity supplier, always. Often also the council\'s energy team or energy bureau through an automatic monitoring and targeting system, the public buying organisation that runs the energy contract, and for outsourced buildings the leisure operator, the school or the PFI facilities management provider.'),
    ('How much data should we ask for?', 'At least 12 months for every half-hourly meter, and up to three years if it exists. A full year captures term time and holidays, winter heating and summer peaks.'),
    ('Is there a charge?', 'Business customers with a smart or advanced meter can ask for up to 12 months of historic data free of charge. Many suppliers and bureaux also offer downloads in their online portals.'),
    ('Does the data contain personal information?', 'No. It is the electricity used by the building in each half hour, nothing more. The analyser also keeps it on your computer.'),
]

PAGES['get-your-data.html'] = ('How councils get half-hourly electricity data for their buildings',
  'Where councils find half-hourly electricity data for schools, leisure centres, offices and depots: suppliers, energy bureaux, monitoring systems, operators, and what to ask for.',
  page_hero('Guide', 'Getting half-hourly data for your buildings',
            "Your council almost certainly has this data already for its larger buildings. The trick is knowing who holds it. Here's where to look and what to ask for.",
            crumbs=[HOME, GUIDES, ('Getting your half-hourly data', 'get-your-data.html')], image='get-your-data') +
  guide(updated_line() + '''
<p class="answer">For each half-hourly electricity meter, ask your supplier, or whoever manages your energy contract, for 12 months of half-hourly consumption in kWh, one file per meter, as Excel or CSV. If your energy team runs a monitoring and targeting system, it probably already holds the same data and is quicker to export. For buildings run by someone else, such as a leisure operator or an academy trust, ask them.</p>

<h2 id="who">Who holds it in a council</h2>
<div class="table-wrap"><table><thead><tr><th>Who</th><th>What they usually have</th></tr></thead><tbody>
<tr><td>The electricity supplier</td><td>Settlement data for every half-hourly meter, often downloadable from a business portal</td></tr>
<tr><td>The council's energy team or energy bureau</td><td>A monitoring and targeting system with every meter in it, often already importing half-hourly data each day</td></tr>
<tr><td>The public buying organisation that runs the energy contract</td><td>Access to supplier portals and bureau services for the councils it buys for</td></tr>
<tr><td>Leisure operators and trusts</td><td>On outsourced leisure centres, often the supply contract and the meter data</td></tr>
<tr><td>Schools and academy trusts</td><td>Maintained schools are often on the council's contract; academies usually buy their own energy</td></tr>
<tr><td>PFI or facilities management providers</td><td>On PFI schools, offices and leisure buildings, often the supply and the data</td></tr>
</tbody></table></div>
<p>Most councils buy electricity through a public sector framework, so the relationship with the supplier may sit with a corporate energy or procurement team rather than property or estates. Start with whoever pays the bill.</p>

<h2 id="which">Which meters to ask for</h2>
<ul>
<li><strong>Every half-hourly import meter</strong> on the estate, including second incomers on larger buildings.</li>
<li><strong>Generation meters</strong> for any solar or CHP, so you can see true building demand, not just import.</li>
<li><strong>Sub-meters</strong> for pool plant, sports halls, data rooms or tenanted floors, if you have them. They make findings much more specific.</li>
<li><strong>Schools, offices and libraries</strong> with half-hourly meters, which is where out-of-hours savings usually sit.</li>
</ul>
<p>The MPAN, the 13-digit supply number on the bill, identifies each meter. <a href="mpan-profile-class.html">How to read an MPAN</a>.</p>

<h2 id="ask">What to ask for</h2>
<div class="note"><strong>Example request</strong><br>Please send half-hourly consumption data (kWh) for the MPANs listed below, from [date] to [date], as one Excel or CSV file per meter, with one row per day and 48 half-hourly columns. Please name each file after the site.</div>
<ul>
<li><strong>One file per meter, named after the site.</strong> The analyser uses the file name as the site name.</li>
<li><strong>Twelve months minimum</strong>; up to three years shows trends and a before-and-after for past projects.</li>
<li><strong>kWh per half hour</strong> is best. kW works too, and the analyser says which it found.</li>
</ul>
<p><a href="downloads/half-hourly-data-request.docx" download><strong>Download a request letter template</strong></a> (Word), with spaces for your MPANs and dates.</p>

<h2 id="right">Your right to the data</h2>
<p>Since 1 December 2022, business customers with a smart or advanced (AMR) meter, and anyone they nominate, can ask their supplier for up to 12 months of historic smart meter data free of charge, in a machine-readable format. The supplier must reply within 10 working days.<sup><a href="#sources">1</a></sup> For supplier-specific routes, see our guides to <a href="half-hourly-data-british-gas.html">British Gas</a>, <a href="half-hourly-data-edf.html">EDF</a>, <a href="half-hourly-data-eon-next.html">E.ON Next</a>, <a href="half-hourly-data-npower-business-solutions.html">npower Business Solutions</a> and <a href="half-hourly-data-totalenergies.html">TotalEnergies</a>.</p>

<h2 id="formats">Formats the analyser reads</h2>
<p>Excel (.xlsx, .xls) or CSV, laid out as one day per row with 48 readings, one day per column, or one timestamped reading per row. Extra columns such as meter references are ignored. If a file can't be read, the analyser says why. To see what a good file looks like, <a href="samples/example-leisure-centre.csv" download>download our example leisure centre file</a>.</p>
''' + guide_download('Got your files?') + '''

<h2 id="ig">Information governance</h2>
<p>Half-hourly electricity data records energy use, not people, so it contains no personal information. The analyser reads files on your own computer and uploads nothing. If your information governance team wants the detail, share the <a href="privacy.html">privacy notice</a>.</p>

<h2 id="no-data">If a site has no half-hourly meter</h2>
<p>Ask the supplier whether the meter can be replaced with a smart or advanced meter that records half-hourly. Check whether the BMS or a monitoring system logs the main meter's pulse output. Monthly readings show the seasons, but not the nights, weekends and peaks this analysis depends on.</p>
''' + sources([GOV_OFFER]) + faq_section(GET_DATA_FAQS) + related([
    ('example-leisure-centre-analysis.html', 'Worked example', 'What a year of data shows about one leisure centre.'),
    ('how-it-works.html', 'How the analyser works', 'What it does with your files, step by step.'),
    ('base-load.html', 'Base load', 'The part of the bill that never switches off.')]), '''    <nav class="toc" aria-label="On this page"><div class="toc-title">On this page</div><ol><li><a href="#who">Who holds it</a></li><li><a href="#which">Which meters</a></li><li><a href="#ask">What to ask for</a></li><li><a href="#right">Your right to the data</a></li><li><a href="#formats">Formats</a></li><li><a href="#ig">Information governance</a></li><li><a href="#no-data">No half-hourly meter</a></li></ol></nav>''')
  + cta('Got your files?', 'Load them now. It takes about a minute and the data stays on your computer.'))

# ── Q&A ─────────────────────────────────────────────────────────────────
# The Q&A area. Each answer is short and links to the guide where the figures
# are sourced, so check the linked guide when a figure changes. Funding answers
# change fastest: review them with the funding tracker each month.
FAQ = [
  ('start', 'Getting started', [
    ('Where should a council start decarbonising its estate?',
     'With the half-hourly data it already has for its larger buildings. Rank every metered building, fix the waste that costs nothing to fix, check which supplies have room for heat pumps, add solar where buildings use their own output, and plan heat pumps before boilers fail. Then package the work into one programme. See <a href="council-estate-decarbonisation.html">the council estate challenge</a>.'),
    ('Do we need a net zero target for any of this to be worth it?',
     'No. Cutting waste, generating electricity on your own roofs and replacing failing boilers with cheaper-to-run heat save money whatever the council\'s climate policy. See <a href="council-net-zero-targets.html">council net zero targets</a>.'),
    ('What data do we need?',
     'One half-hourly file per electricity meter, ideally twelve months. Most councils can get it from their supplier, energy bureau or buying organisation, and leisure operators and PFI providers often hold it for their sites. See <a href="get-your-data.html">getting your data</a>.'),
    ('Should we fix waste first or go straight to new kit?',
     'Fix waste first. Timetables, controls and always-on loads cost little to sort, and every kilowatt you cut makes the heat pump, the solar system and any supply upgrade smaller and cheaper.'),
    ('How long does a first look at the estate take?',
     'Loading the files takes minutes, and you\'ll have a first ranking the same day. Confirming each building\'s opening hours and closures takes longer, but it\'s what turns a rough list into one you can act on.'),
  ]),
  ('analyser', 'The analyser and your data', [
    ('Who is City Energy Partnerships for?', 'Energy, property, estates, climate and capital programme teams in UK councils and combined authorities: district, county, unitary, metropolitan and London borough councils, and Scottish and Welsh councils too. Finance teams use the reports as well.'),
    ('Is it a government service?', 'No. It is independent, run by Kinetic Energy Consulting, and not part of or endorsed by any government department, council or funding body. The guides summarise published policy and link to the originals.'),
    ('What does it cost?', f'Nothing. There is no fee, no account and no limit on buildings. If you want help taking the results further, <a href="contact.html">get in touch</a>, but there is no obligation. A <a href="{GUIDE_PDF}" download>user guide</a> (PDF) is free too.'),
    ('What do I need to run it?', 'Chrome or Edge on a laptop or desktop, and one half-hourly file per meter. Nothing to install. The charts need a big screen, so it is not built for phones.'),
    ('Is any data uploaded?', 'No. Everything runs in your web browser and the files are read on your own computer. Nothing is sent to us or anyone else, and once the page has loaded you can work offline. The <a href="privacy.html">privacy notice</a> has the detail.'),
    ('Will our information governance team approve it?', 'Half-hourly electricity data records energy, not people, so it holds no personal information, and the files never leave your computer. Share the <a href="privacy.html">privacy notice</a> if they want to review it.'),
    ('What happens to gaps and errors in our files?', 'The analyser checks before it reports. Missing readings are left out, never counted as zero; zero days, clock-change days and duplicates are held back for you to decide on.'),
    ('What about buildings without a half-hourly meter?', 'Smaller libraries, community centres and public toilets are often on non-half-hourly meters. Ask the supplier whether a smart meter can provide half-hourly data, or start with the larger buildings, which usually account for most of the consumption.'),
    ('Can I keep my work and come back to it?', 'Yes. Save a project file to your computer. It holds the readings and every setting, so store it as you would the original meter data.'),
    ('Can I try it without our own data?', 'Yes. <a href="analyser/#sample-estate">Open the sample council estate</a>: twelve made-up buildings that behave like real ones. The <a href="example-council-estate-analysis.html">worked example</a> walks through what it shows.'),
  ]),
  ('buildings', 'Council buildings', [
    ('Which council buildings use the most energy?', 'Usually leisure centres with pools, because pool plant runs around the clock. Large civic offices and secondary schools are often next. In councils that run highway lighting, street lighting is often the single biggest electricity use. See <a href="building-types.html">building types compared</a>.'),
    ('Can it handle a whole council estate?', 'Yes. Load every half-hourly meter at once, set each building\'s type in one step, and the analyser ranks them side by side.'),
    ('How do we deal with school term dates?', 'Set schools to the school preset, then add the holidays as dated closures. Holiday weeks are often where the biggest out-of-hours waste shows up. See <a href="schools.html">schools</a>.'),
    ('Our leisure centres are run by an operator. Can we still use it?', 'Yes, if you can get the meter data. Many operators hold the supply contract, so ask them. The findings are useful in contract reviews and energy cost-sharing discussions. See <a href="leisure-centres.html">leisure centres</a>.'),
    ('Can it find a heating or ventilation setback that has stopped working?', 'Often, yes. A failed setback shows as a step up in base load by month, and darker nights and weekends on the heatmap. The <a href="example-leisure-centre-analysis.html">leisure centre example</a> shows one.'),
    ('How do we cut office energy now staff work hybrid?', 'Match heating, ventilation and lighting to the floors and days actually used, put people on fewer floors on quiet days, and deal with always-on loads like server rooms. See <a href="civic-offices.html">civic offices</a>.'),
    ('How do we tackle lots of small community buildings?', 'Bundle them. Start with heating controls that follow opening hours and bookings, then draught-proofing and insulation, then heat pumps and solar where the building has a future. See <a href="libraries-and-community-buildings.html">libraries and community buildings</a>.'),
    ('Does it cover street lighting?', 'Not directly. Most street lights are unmetered supplies, billed from an inventory of lights and switching regimes rather than a meter. Keeping that inventory up to date after LED and dimming is a saving in itself. See <a href="street-lighting.html">street lighting</a>.'),
  ]),
  ('heat', 'Heat pumps and heat networks', [
    ('Can our building take a heat pump?', 'Three things decide it: whether the electricity supply has room for the extra winter load, whether the radiators can heat the building at lower water temperatures, and how leaky the building is. The analyser answers the first from your data. See <a href="supply-capacity.html">supply capacity and headroom</a>.'),
    ('Can the analyser size a heat pump?', 'It answers the electrical half: whether the supply can take the heat pump\'s load through the heating months. Sizing the heat side needs heat data and a designer.'),
    ('Can a listed building have a heat pump?', 'Often, yes. Hillingdon Council is replacing the four main gas boilers at its Grade II listed civic centre with 30 air source heat pumps. Listing affects where plant goes and how it looks, but rarely rules it out. See <a href="civic-offices.html">civic offices</a>.'),
    ('What is heat network zoning, and does it affect council buildings?', 'Zoning will identify areas of England where heat networks are the lowest-cost low carbon heat. Some buildings in a zone may have to connect, and council buildings are often the anchor loads. See <a href="heat-networks.html">heat networks and zoning</a>.'),
    ('Our gas boiler has failed. Should we replace it like for like?', 'Try not to, but have a plan before it happens. Check whether the building is in a likely heat network zone and whether its supply could take a heat pump. If a gas boiler is unavoidable as a stopgap, size it for the waste you\'ve already cut.'),
  ]),
  ('solar', 'Solar', [
    ('Which council buildings suit solar?', 'Buildings that use power when the sun shines: leisure centres, depots on weekdays, offices and libraries open in the daytime. Schools need careful sizing because they\'re empty for much of the summer. See <a href="solar-on-council-buildings.html">solar on council buildings</a>.'),
    ('How big should a council solar system be?', 'Big enough that the building uses most of what it makes, which is usually smaller than the whole roof. The analyser measures the share each building would use at different sizes, and the <a href="solar-calculator.html">solar calculator</a> works out cost and payback.'),
    ('Can we have solar without capital?', 'Yes, through a power purchase agreement: a provider funds and owns the panels and sells you the power at an agreed price. You save less than owning outright, but spend nothing upfront. See <a href="delivery-models.html">delivery models compared</a>.'),
    ('Is solar worth it on a community hall?', 'It depends when the hall is used. Halls used mainly in the evening use little of their own solar output unless a battery is added. Libraries and centres open in the day do much better.'),
  ]),
  ('funding', 'Funding', [
    ('Is the Public Sector Decarbonisation Scheme still open?', 'Not for new projects in England. Projects already awarded remain funded, and Phase 4 runs until 31 March 2028. See <a href="decarbonisation-funding.html">funding routes</a>.'),
    ('What funding can we apply for right now?', 'It changes month to month. The <a href="funding-tracker.html">funding tracker</a> lists what\'s open, recently closed and expected across England, Scotland and Wales, checked every month.'),
    ('What is the Local Power Plan?', 'A plan from Great British Energy and the UK government, published in February 2026 and backed by up to £1 billion over the Spending Review period, to fund local and community clean energy through grants and loans. Councils are key partners.'),
    ('Does the National Wealth Fund lend to councils?', 'Yes. It has £4 billion of lending capacity for local authorities across the UK for strategically important projects, at gilts plus 40 basis points, alongside advisory support.'),
    ('Is there funding for depot charging?', 'The government\'s Depot Charging Scheme part-funds charging at fleet depots, with £170 million over 2026 to 2030. It\'s aimed mainly at road freight and coaches, so check whether council fleets qualify. See <a href="depots-and-fleet.html">depots and fleet</a>.'),
    ('How do we get ready for the next funding round?', 'Know which buildings you\'d put forward before the window opens, with measured data, costs and headroom checks done. Rounds are often short and reward councils that are ready.'),
  ]),
  ('delivery', 'Delivery, procurement and partnerships', [
    ('What is a long-term energy partnership?', 'A contract, often 10 to 20 years, in which a council appoints one private partner to develop, finance and deliver energy and decarbonisation projects across its estate and area, under a shared business plan. See <a href="energy-partnerships.html">long-term energy partnerships</a>.'),
    ('Which councils have energy partnerships?', 'Coventry City Council has a 15-year Strategic Energy Partnership. Bristol City Council entered Bristol City Leap, a 20-year partnership with Ameresco and Vattenfall Heat UK, in January 2023. Oldham Council launched a search for a strategic energy partner in March 2026.'),
    ('Should we use a framework or a partnership?', 'A framework such as RE:FIT 5 gives you a pre-procured route to an energy services company for a defined package of buildings, with guaranteed savings. Providers on it include SSE Energy Solutions and Ameresco. A partnership covers more, for longer. Many councils start with a framework. See <a href="delivery-models.html">delivery models compared</a>.'),
    ('What is an energy performance contract?', 'A contract in which the provider designs and installs measures and guarantees the energy savings they\'ll deliver. If the savings fall short, the provider makes up the difference. RE:FIT is the main public sector framework for them.'),
    ('What is the biggest risk in an energy partnership?', 'A pipeline that exists on paper but not in practice. Test the opportunities with measured data and realistic prices before signing, and agree what happens to projects the partner declines.'),
    ('Can we use the results in a procurement?', 'Yes. Measured data for each building is what bidders need to price a programme, and it cuts the risk allowance they add when they have to guess.'),
  ]),
  ('nations', 'Scotland and Wales', [
    ('What is an LHEES?', 'A Local Heat and Energy Efficiency Strategy. Every Scottish council must publish one with a delivery plan and update them at least every five years. See <a href="scotland-council-decarbonisation.html">Scotland</a>.'),
    ('Do Scottish public buildings have to stop using gas by 2038?', 'It has been proposed but isn\'t yet law. The Scottish Government consulted on requiring buildings owned by Scottish public authorities to use clean heating by the end of 2038, and plans to bring its heat in buildings bill forward during 2026 to 2027.'),
    ('Can Scottish or Welsh councils use PSDS?', 'No. The Public Sector Decarbonisation Scheme covered England. Scottish councils use Scottish Government schemes run by Salix, and Welsh councils use the Wales Funding Programme and Ymestyn.'),
    ('Does the Welsh public sector have to be net zero by 2030?', 'It\'s a collective ambition set by the Welsh Government, not a legal target for each body. In November 2026 Audit Wales reported that it is unlikely to be met. See <a href="wales-council-decarbonisation.html">Wales</a>.'),
    ('What is Ymestyn?', 'A Welsh Government grant, supported by Great British Energy, for ready-to-build renewable projects with paybacks over 10 years. It\'s open to public bodies and community enterprises, but not to projects developed with commercial companies.'),
  ]),
  ('results', 'Using the results', [
    ('Are the costs in the report savings?', 'No. They are what a pattern costs now at your rates. A saving depends on what you change, and should be confirmed from the meter data afterwards. See <a href="proving-savings.html">proving a saving worked</a>.'),
    ('How far can we trust a finding?', 'Each one has an impact rating and a separate confidence rating, with the evidence and calculation behind it. Confirm the calendar for each building and confidence goes up.'),
    ('How do we share results with members or a funder?', 'Download a PDF or Excel report for a building or the whole estate, or create a password-protected dashboard containing only the buildings you choose.'),
    ('Can someone help us turn the results into a programme?', 'Yes. <a href="contact.html">Book a free 30-minute estate review</a> to talk through priorities, business cases, funding and how to deliver it.'),
  ]),
]

PAGES['faq.html'] = ('Questions and answers on council decarbonisation | City Energy Partnerships',
  'Plain answers for council teams: where to start, data, buildings, heat pumps, solar, funding, partnerships, Scotland and Wales, and the free estate analyser.',
  page_hero('Q&amp;A', 'Questions and answers', 'Straight answers to what council energy, estates and climate teams ask us. Each links to the guide with the detail and sources. If yours isn\'t here, <a href="contact.html">ask us</a>.', image='faq') +
  '<section class="section"><div class="section-inner" style="max-width:860px">'
  '<p class="answer">The quickest route to a lower-carbon council estate starts with data you probably already have: half-hourly readings for your larger buildings. '
  'Rank the buildings, fix the waste, check which supplies can take heat pumps, and package the rest into one programme you can fund and deliver. '
  'The answers below cover each step, and the free analyser does the ranking in your browser.</p>'
  '<div class="qa-tools"><label for="qa-search" class="qa-label">Search the answers</label>'
  '<input id="qa-search" type="search" placeholder="For example: heat pump, PSDS, schools" autocomplete="off">'
  '<p class="qa-count" aria-live="polite"></p></div>'
  '<nav class="qa-topics" aria-label="Topics">' + ''.join(f'<a href="#{gid}">{g}</a>' for gid, g, _ in FAQ) + '</nav>' +
  ''.join(f'<h2 class="faq-group" id="{gid}">{g}</h2><div class="faq">' + ''.join(
      f'<details><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in items) + '</div>'
          for gid, g, items in FAQ) +
  '''<p class="qa-none" hidden>No answers match. Try another word, or <a href="contact.html">ask us</a>.</p>
</div></section>
<script>
(() => {
  const box = document.getElementById('qa-search'), count = document.querySelector('.qa-count'), none = document.querySelector('.qa-none');
  const items = [...document.querySelectorAll('.faq details')];
  box.addEventListener('input', () => {
    const q = box.value.trim().toLowerCase();
    let shown = 0;
    items.forEach((d) => {
      const hit = !q || d.textContent.toLowerCase().includes(q);
      d.hidden = !hit; if (hit) shown++;
      d.open = !!q && hit;
    });
    document.querySelectorAll('.faq').forEach((g) => {
      const any = [...g.querySelectorAll('details')].some((d) => !d.hidden);
      g.hidden = !any; g.previousElementSibling.hidden = !any;
    });
    count.textContent = q ? `${shown} answer${shown === 1 ? '' : 's'} found` : '';
    none.hidden = shown > 0;
  });
})();
</script>''' + cta('Still have a question?', 'Try the analyser with the sample council estate, or book a free 30-minute estate review.'))

# ── CONTACT ─────────────────────────────────────────────────────────────
PAGES['contact.html'] = ('Book a call | City Energy Partnerships',
  'Talk to us about prioritising your council estate, building the business case, funding, and choosing a delivery model or partner for decarbonisation.',
  page_hero('Contact', 'Book a call',
            "The analyser shows you where to look. If you'd like help turning it into a programme, tell us about your estate and we'll arrange a call. There's no obligation.",
            image='contact') +
  f'''<section class="section"><div class="section-inner contact-grid">
<div class="contact-info">
  <a href="{OPERATOR_URL}" target="_blank" rel="noopener noreferrer" class="kec-logo-link">
    <span class="kec-sponsored-by">Sponsored by</span>
    <img src="images/kec-logo.svg" alt="{OPERATOR}" class="kec-logo-img" width="220" height="105">
  </a>
  {photo('contact-photo', 'A laptop showing an electricity demand chart on a desk, beside a printed report and a notebook')}
  <h2>{CONTACT_NAME}</h2>
  <p>Managing Director of {OPERATOR}. <a href="about.html">About Paul, and why the analyser is free</a>.</p>
  <p>We help councils with:</p>
  <ul>
    <li>estate prioritisation from measured data</li>
    <li>outline business cases and cabinet reports</li>
    <li>funding strategy and applications</li>
    <li>choosing a delivery model, from a framework call-off to a long-term partnership</li>
    <li>market engagement and procurement support</li>
  </ul>
  <p>We aim to reply within one working day.</p>
  <dl class="contact-details">
    <div><dt>Email</dt><dd><a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></dd></div>
    <div><dt>Response time</dt><dd>Within 1 working day</dd></div>
    <div><dt>Coverage</dt><dd>Across the UK</dd></div>
  </dl>
</div>
<form class="form" id="enquiry" name="enquiry" method="POST" action="{FORM_ENDPOINT}" data-netlify="true" netlify-honeypot="_gotcha">
  <input type="hidden" name="form-name" value="enquiry">
  <input type="hidden" name="subject" value="New City Energy Partnerships enquiry">
  <input type="hidden" name="site" value="City Energy Partnerships">
  <input type="hidden" name="from_page" id="fromPage" value="">
  <p class="hp"><label>Leave this empty <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>
  <div class="form-row">
    <div><label for="name">Name <span class="req">*</span></label><input id="name" name="name" autocomplete="name" required></div>
    <div><label for="email">Email <span class="req">*</span></label><input id="email" name="email" type="email" autocomplete="email" required></div>
  </div>
  <div class="form-row">
    <div><label for="org">Organisation</label><input id="org" name="organisation" autocomplete="organization"></div>
    <div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
  </div>
  <div class="form-row">
    <div><label for="sector">Organisation type</label><select id="sector" name="sector"><option value="">Choose one</option><option>District council</option><option>County council</option><option>Unitary council</option><option>Metropolitan or London borough</option><option>Combined or mayoral authority</option><option>Scottish or Welsh council</option><option>Other public body</option></select></div>
    <div><label for="sites">Number of buildings</label><select id="sites" name="sites"><option value="">Choose one</option><option>Fewer than 20</option><option>20 to 100</option><option>100 to 500</option><option>More than 500</option></select></div>
  </div>
  <div><label for="message">How can we help? <span class="req">*</span></label><textarea id="message" name="message" required placeholder="For example: we've run our leisure centres and civic buildings through the analyser and want to understand whether a long-term partnership would work for our estate."></textarea>
  <p class="help">Please don't paste meter data here. If we need it, we'll agree a secure way to share it.</p></div>
  <label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree to you storing these details to reply to my enquiry, as set out in the <a href="privacy.html" style="color:var(--blue);text-decoration:underline">privacy notice</a>. <span class="req">*</span></span></label>
  <p class="form-error" role="alert" hidden></p>
  <div><button class="btn btn-gold btn-lg" type="submit">Send enquiry</button></div>
  <p class="help">If the form doesn't work for you, email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> instead. Please don't attach meter files.</p>
</form>
</div></section>
<script>
// Send the enquiry to Netlify Forms, then show our own thank-you page.
// Without JavaScript the form posts to Netlify directly and lands on the same page.
// Record which page on this site the visitor came from, so enquiries can be traced to a guide. Other sites are ignored.
try {{ const r = new URL(document.referrer); if (r.origin === location.origin) document.getElementById('fromPage').value = r.pathname; }} catch (_) {{}}
document.getElementById('enquiry').addEventListener('submit', async (e) => {{
  e.preventDefault();
  const form = e.target, btn = form.querySelector('button[type=submit]'), err = form.querySelector('.form-error');
  btn.disabled = true; btn.textContent = 'Sending…'; err.hidden = true;
  try {{
    const res = await fetch('/', {{ method: 'POST', headers: {{ 'Content-Type': 'application/x-www-form-urlencoded' }}, body: new URLSearchParams(new FormData(form)).toString() }});
    if (res.ok) {{
      // Count the enquiry only once the form service has accepted it, then go to the thank-you page
      var go = function () {{ window.location.href = 'thanks.html'; }};
      if (window.siteAnalytics) window.siteAnalytics.track('generate_lead', {{ form_id: 'enquiry' }}, {{ then: go }}); else go();
      return;
    }}
    err.textContent = 'Something went wrong. Please try again, or email us instead.';
  }} catch {{
    err.textContent = 'We could not send your enquiry. Please check your connection and try again, or email us instead.';
  }}
  err.hidden = false; btn.disabled = false; btn.textContent = 'Send enquiry';
}});
</script>''')

PAGES['thanks.html'] = ('Thank you | City Energy Partnerships', 'Your enquiry has been sent.',
  page_hero('Contact', 'Thank you', 'Your enquiry has been sent. We\'ll reply by email to arrange a call, usually within one working day.',
            '\n    <a href="analyser/" class="btn btn-gold btn-lg">Back to the analyser</a>'),
  '  <meta name="robots" content="noindex">\n')

# ── PRIVACY ─────────────────────────────────────────────────────────────
PAGES['privacy.html'] = ('Privacy | City Energy Partnerships',
  'How City Energy Partnerships handles your data: meter files never leave your computer, and enquiry details are only used to reply.',
  page_hero('Privacy', 'Privacy notice', 'In short, your meter data never leaves your computer. If you contact us, we only use your details to reply.') +
  guide(f'''
<h2 id="analyser">The analyser</h2>
<p>The analyser runs entirely in your web browser. Meter files you load are read on your own computer. They are never uploaded and we never see them. The same goes for everything you enter (opening hours, rates, notes) and everything you download (PDFs, spreadsheets, project files and customer dashboards).</p>
<p>If you choose "Size solar for this site" on a site's Solar tab, the analyser opens this site's solar calculator in a new tab. It passes only that site's annual use, the estimated share of solar output used on site and, if you entered one on the Solar tab, the site postcode, in the part of the web address after "#", which browsers do not send to any server. Your readings are not passed. The calculator uses the postcode to set the sunshine for your area and to fill in its map search; it is sent to Google Maps only if you then choose to search the map there.</p>

<h2 id="calculator">The solar calculator</h2>
<p>The solar calculator also runs in your browser and remembers your last inputs in your browser's local storage, so they are there when you come back. If you use the map, your address search and the map view are handled by Google Maps, whose own privacy policy applies. If you ask for the PDF report by email, we receive the email address you enter and the headline figures of your estimate, sent through EmailJS, and we email you a summary. We use your email only to send the report and, if you reply, to follow up your enquiry. {OPERATOR} is the data controller; we keep these details for 24 months from our last contact with you, unless you ask us to delete them sooner.</p>
<p>The analyser stores nothing in your browser between visits. Save a project file if you want to come back to your work.</p>

<h2 id="editions">If you create a customer edition</h2>
<p>Before the analyser makes a customer edition (a locked dashboard for handing to someone else), it asks for your name, your organisation and your work email, and whether you would like to hear about licences and updates. It sends those details to us by email, with the number of sites in the edition and the date. It does not send the meter data, the site names, any figures or anything else in the file.</p>
<p>We ask because customer editions are how dashboards are handed to others, and using the analyser to produce work for clients needs a licence under our <a href="terms.html">terms of use</a>. We use the details to know who uses the feature and to contact you about licensing, which is in our legitimate interests. If you tick the box, we will also tell you about licences and updates, with your consent, which you can withdraw at any time by emailing us.</p>
<p>{OPERATOR} is the data controller. The details are sent through EmailJS, an email-sending service, which passes them to our inbox. EmailJS may process data outside the UK; its own privacy policy explains how. We keep these details for 24 months from our last contact with you and then delete them, unless we have to keep them for a legal reason. You can ask us to delete them sooner at any time.</p>

<h2 id="enquiries">Enquiries</h2>
<p>If you send the contact form, we receive the details you enter: your name, email, organisation, phone, sector, number of sites and message, plus the page on this site you came to the form from. We only use them to reply to your enquiry and any follow-up you ask for. We don't sell them or add you to a mailing list.</p>
<p>{OPERATOR} is responsible for the details you send (the data controller). The form is handled by Netlify, which hosts this website: it keeps a copy of your enquiry in our Netlify account and emails it to us. Netlify may process data outside the UK; its own privacy policy explains how.</p>
<p>We keep enquiry details only for as long as we need them to deal with your enquiry and any follow-up you ask for. We then delete them, from our email and from Netlify, unless we have to keep them for a legal reason. You can ask us to delete them sooner at any time.</p>

<h2 id="updates">The monthly funding update</h2>
<p>If you sign up for the monthly funding update, we receive your email address, your organisation if you give it, and which page you signed up on. We use them only to send you the update, with your consent, which you can withdraw at any time by replying to any update or emailing us. We don't sell them or use them for anything else.</p>
<p>{OPERATOR} is the data controller. The sign-up is handled by Netlify, which hosts this website and keeps a copy in our Netlify account. Netlify may process data outside the UK; its own privacy policy explains how. We delete your details within a month of you unsubscribing.</p>

<h2 id="cookies">Cookies and tracking</h2>
<p>This site runs no advertising. The only cookies it sets are for Google Analytics, described below.</p>

<h2 id="analytics">Analytics</h2>
<p>We use Google Analytics to see how the site is used, so we know which pages and tools are useful and what to improve. We use it only for these statistics. Advertising features, Google Signals and ad personalisation are switched off, Google's data-sharing settings are off, and we don't use it to identify you, build a profile of you or make decisions about you.</p>
<p>Google Analytics sets cookies (named <code>_ga</code> and <code>_ga_</code> followed by a code) that recognise a returning browser, kept for up to 2 years. It records the pages you view, how you arrived (for example a search engine, another website or a campaign link), roughly where you are (worked out from your IP address, which Google doesn't store) and your type of device and browser. It also records a few actions so we can see whether the tools work: that a tool was started or finished, that a file was added to the analyser, that a report was downloaded, that a contact link was used or an enquiry was sent, and that you followed a link to another site.</p>
<p>It never receives anything you type or upload: no meter data, no file names or contents, no figures or results, and nothing from the enquiry form. Your meter files are still read only on your own computer. Google processes this data for us under its terms, and some of it may be handled outside the UK under appropriate safeguards. We keep Google Analytics data for 2 months, then only the totals remain.</p>
<p>UK law allows cookies used only for statistics like this without asking first, as long as we explain them and make it easy to say no. To turn analytics off on this device, press the button. We'll then send nothing to Google from this browser.</p>
<p><button type="button" class="btn btn-outline btn-sm" data-analytics-toggle hidden>Turn off analytics</button> <span data-analytics-state></span></p>
<p>Blocking or clearing cookies in your browser, or using Google's <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">opt-out add-on</a>, also works.</p>
<p>Every download from the analyser (PDFs, spreadsheets, chart images and customer editions) is marked "Made with City Energy Partnerships", but that is printed in the file; it does not track you. Fonts are served from this site rather than a third party.</p>

<h2 id="rights">Your rights</h2>
<p>You can ask what we hold about you, and ask us to correct or delete it, by emailing <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>. You can also complain to the Information Commissioner's Office (ico.org.uk).</p>
'''))

# ── TERMS OF USE ────────────────────────────────────────────────────────
# Plain-English terms. Have them reviewed by a solicitor before relying on them.
PAGES['terms.html'] = ('Terms of use | City Energy Partnerships',
  'City Energy Partnerships is free for your own organisation. Using it to produce reports, dashboards or advice for clients needs a licence.',
  page_hero('Terms', 'Terms of use', 'Free for your own organisation. If you use it to produce work for clients, you need a licence.') +
  guide(f'''
<p class="byline">Last updated {UPDATED_MARK}</p>
<p class="answer">You can use City Energy Partnerships free of charge to analyse your own organisation's electricity data. If you use it to produce reports, dashboards or advice for other organisations, as part of paid work or to win it, you need a licence from us.</p>

<h2 id="who">Who we are</h2>
<p>City Energy Partnerships (cityenergypartnerships.co.uk) is run by {OPERATOR}. See <a href="about.html">about us</a>. These terms apply to the website, the analyser and everything you download from it.</p>

<h2 id="free">Free use</h2>
<p>Any organisation can use the analyser, the guides and the downloads free for its own sites and buildings. That includes energy and estates managers, finance teams and facilities staff analysing their own organisation's data, and sharing the reports, spreadsheets and customer editions within their organisation and with its own board, landlord or auditors.</p>

<h2 id="licence">Work for clients needs a licence</h2>
<p>If you are a consultant, broker, supplier, installer or anyone else using the analyser to produce reports, dashboards, customer editions or advice for another organisation, as part of paid work or to win it, you need a licence. That includes handing a customer edition or a PDF from the analyser to a client. <a href="contact.html">Contact us</a> about a licence.</p>

<h2 id="attribution">Keep our name on what you download</h2>
<p>Every PDF page, spreadsheet, chart image and customer edition made with the analyser is marked "Made with City Energy Partnerships" with this website's address. Do not remove, hide or change that marking, or present the output as made by another tool, unless your licence allows it.</p>

<h2 id="copying">Copying the site</h2>
<p>Do not copy the analyser or this website, in whole or in part, to offer a similar service, and do not resell access to it.</p>

<h2 id="estimates">Estimates, not advice</h2>
<p>Results are estimates from the data you load and the settings you enter. Costs are energy cost at the rates entered, not guaranteed savings, and the guides are general information, not financial, tax or legal advice. Check anything important before you rely on it. We are not responsible for decisions made on the results, but nothing in these terms limits liability that the law does not allow us to limit.</p>

<h2 id="data">Your data</h2>
<p>Your meter data stays on your computer. The <a href="privacy.html">privacy notice</a> explains the few things we do receive, such as contact form enquiries and the details asked for when you create a customer edition.</p>

<h2 id="changes">Changes and law</h2>
<p>We may update these terms; the date at the top shows the latest version. These terms are governed by the law of England and Wales.</p>
'''))

# ── SAMPLE REPORT ───────────────────────────────────────────────────────
# Figures are the leisure centre worked example (site/samples/example-leisure-centre.csv)
# as the analyser reports them, locked in analyser/tests/website-claims.test.ts.
# Keep this page and example-leisure-centre-analysis.html in step.
PAGES['sample-report.html'] = ('Sample council leisure centre energy report from half-hourly data',
  'A sample report for a made-up council leisure centre: base load, a pool hall plant fault, peaks against supply capacity, heat pump headroom and solar.',
  page_hero('Sample report', 'What a report looks like',
            'See the kind of results the analyser produces before you find your own meter data. This is a made-up council leisure centre with made-up readings.',
            crumbs=[HOME, ('Sample report', 'sample-report.html')]) +
  '''<section class="section"><div class="section-inner sample">
<div class="note"><strong>Made-up example.</strong> The leisure centre and its meter readings are invented, so nothing here is a real council's result. Every figure is what the analyser reports for our example file, on the leisure centre preset, at an illustrative 25p/kWh and an agreed supply capacity of 250 kVA.</div>

<p class="answer">This made-up leisure centre, with a 25 metre pool, a learner pool, a sports hall, a gym and a cafe, used about 830,000 kWh of electricity in a year, costing about £207,000 at 25p/kWh. More than half of it (58%) is base load, the demand that never switches off, because pool pumps and pool hall air handling run around the clock. From September that base load stepped up by about 18 kW when the pool hall plant stopped setting back at night.</p>

<h2 class="section-title">The year at a glance</h2>
<p class="section-lead">One half-hourly meter, open 06:00 to 22:30 on weekdays and 07:00 to 20:00 at weekends, with 363 days of valid readings.</p>
<div class="stat-grid">
  <div><strong>829,765 kWh</strong><span>electricity a year, costing about £207,441</span></div>
  <div><strong>54.5 kW</strong><span>base load across the year, 58% of all use</span></div>
  <div><strong>155.3 kW</strong><span>busiest half hour, on a July evening in a hot spell</span></div>
  <div><strong>26%</strong><span>of all use happens while the centre is closed</span></div>
</div>

<figure class="figure"><img src="images/heatmap-leisure-centre.png" width="1460" height="520" alt="Heatmap of the leisure centre year: a dark band through opening hours, darker weekday evenings, and nights that get darker from September" loading="lazy"><figcaption>Every half hour of the year on one chart: one column per day, darker for higher demand. Nights stay fairly dark because the pool plant never stops. From early September they get darker and stay that way.</figcaption></figure>

<h2 class="section-title">What the report shows</h2>
<div class="finding-grid">
  <article class="finding">
    <span class="finding-tag medium">Base load trend</span>
    <h3>Base load stepped up in September</h3>
    <p class="finding-value">52.5 kW to 70.2 kW</p>
    <p>Base load by month rose from 52.5 kW in August to 70.2 kW in September and stayed above 70 kW all winter. The heatmap shows the extra load only while the centre is closed. The analyser prices closed-hours use above its reference at about £12,400 a year.</p>
    <p><strong>What to check:</strong> the pool hall air handling night setback and the pool cover routine, after the summer controls work.</p>
  </article>
  <article class="finding">
    <span class="finding-tag info">Capacity</span>
    <h3>Room for a 60 kW heat pump, not 90 kW</h3>
    <p class="finding-value">58 kW firm headroom</p>
    <p>A July hot spell sets the year's peak, leaving 58 kW of constant headroom within a 10% margin. Tested over October to April only, a 60 kW heat pump fits (215 kVA of 225 usable); a 90 kW one goes over in 923 half hours on 149 days.</p>
    <p><strong>What to check:</strong> the agreed capacity on the bill, before any pool heat pump design goes further.</p>
  </article>
  <article class="finding">
    <span class="finding-tag low">Solar</span>
    <h3>All of a well-sized system would be used</h3>
    <p class="finding-value">100% at 184 kWp</p>
    <p>At UK average output, a 184 kWp system would generate about 165,000 kWh a year and the centre would use all of it, covering 20% of its electricity. At 276 kWp it would still use 94%.</p>
    <p><strong>What to check:</strong> usable roof and car park area, then open the solar calculator from the Solar tab.</p>
  </article>
</div>
<p>The base load itself is separate from these: 54.5 kW running all year is about £119,000. In a pool, much of it has to run, but every kilowatt removed is worth about £2,190 a year at 25p/kWh.</p>

<h2 class="section-title">What could actually be saved?</h2>
<p>The figures are what each pattern costs now, not a promised saving. To turn them into one:</p>
<ol class="sample-steps">
  <li><strong>Take the base load step to the operator and the BMS contractor</strong> and have the night setback and pool covers restored.</li>
  <li><strong>Walk the building after closing</strong> with the duty manager and list what's running in empty areas.</li>
  <li><strong>Change one thing at a time</strong>, so each change shows up clearly in the data.</li>
  <li><strong>Compare matched weeks before and after</strong> with the analyser's before-and-after view, for a measured saving rather than an estimate.</li>
</ol>

<div class="sample-cta">
  <a class="btn btn-gold btn-lg" href="analyser/">Analyse my own estate</a>
  <a class="btn btn-outline btn-lg" href="samples/example-leisure-centre.csv" download>Download the example file</a>
</div>
<p>For every figure explained step by step, read the <a href="example-leisure-centre-analysis.html">leisure centre worked example</a>. To understand your own results, see <a href="how-it-works.html">how the analyser works</a>.</p>
</div></section>''' + cta('Ready to see your own results?', 'Load your half-hourly meter files. It takes a few minutes and the data stays on your computer.'))

PAGES['404.html'] = ('Page not found | City Energy Partnerships', 'This page does not exist.',
  page_hero('404', 'Page not found', 'That page doesn\'t exist. Try the home page or open the analyser.',
            '\n    <a href="index.html" class="btn btn-gold btn-lg">Home</a>'),
  '  <meta name="robots" content="noindex">\n')


# ── ABOUT ───────────────────────────────────────────────────────────────
PAGES['about.html'] = ('About City Energy Partnerships and Paul Johnston',
  'Who runs City Energy Partnerships, why the tools are free, how the guides are sourced and kept current, and how we are paid.',
  page_hero('About', 'About City Energy Partnerships',
            f'An independent site for council energy, property and climate teams, run by {OPERATOR}.',
            crumbs=[HOME, ('About', 'about.html')]) +
  f'''<section class="section"><div class="section-inner about">
<p class="answer">City Energy Partnerships gives UK councils three free things: a half-hourly estate energy analyser that runs in the browser, a solar calculator fed by the measured profile, and guides to decarbonising the council estate and delivering it at scale, each sourced and dated. It's run by {OPERATOR}, whose team writes, sources and reviews the guides. It is independent and not part of, or endorsed by, any council, government department or funding body.</p>

<div class="about-person" id="paul-johnston">
  <img src="images/people/paul-johnston.jpg" width="480" height="600" alt="Paul Johnston, Managing Director of {OPERATOR}" loading="lazy">
  <div>
    <h2>Paul Johnston</h2>
    <p class="about-role">Managing Director, {OPERATOR}</p>
    <p>Paul's career has been in the UK energy market, at some of the country's largest suppliers and with private-equity-backed start-ups building new energy businesses.</p>
    <p>The suppliers showed him how much detail the industry already records about when and how organisations use electricity. The start-ups showed him what happens when that detail reaches someone who can act on it. Councils are where the gap is widest: hundreds of buildings, climate emergency dates that are close, and too few people to deliver at the pace the targets need.</p>
    <p><a href="contact.html">Book a call with Paul</a></p>
  </div>
</div>

<h2 id="why">Why this site exists</h2>
<p>Council teams are asked to decarbonise a whole estate of schools, pools, offices, libraries and depots, usually with less capital and fewer people than the plan needs. The evidence for most of those decisions is already sitting with the electricity supplier as half-hourly data, recorded for billing. It rarely reaches the energy, property and capital teams who need it, in a form that ranks the estate.</p>
<p>So the site starts there. Load the data, see what each building is doing, check the headroom for heat pumps, measure how much solar each would use, and build a programme. Then decide how to deliver it: building by building, through a framework, or through a long-term partnership.</p>

<h2 id="paid">Why it's free, and how we're paid</h2>
<p>The tools and guides cost nothing and need no sign-up. {OPERATOR} is paid when a council asks for help beyond them, for example with estate prioritisation, business cases, funding applications, choosing a delivery model, or market engagement and procurement. Using the site never commits you to that. Because the analysis runs in your browser, we only see your data if you choose to send it.</p>

<h2 id="guides">Who writes the guides</h2>
<p>The guides are written, sourced and reviewed by the {OPERATOR} team, and credited to the company rather than to one person. Each one shows the date it was last checked and lists its sources, so you can check any figure against the original.</p>

<h2 id="standards">How we keep the guides accurate</h2>
<ul>
<li><strong>Funding checked monthly.</strong> The <a href="funding-tracker.html">funding tracker</a> is re-checked against every source each month.</li>
<li><strong>Primary sources.</strong> Figures cite GOV.UK, Great British Energy, Salix, the devolved governments, Ofgem or the organisation concerned, with the date we checked.</li>
<li><strong>A review cycle.</strong> Other funding and policy pages are reviewed every six months and straight away when a scheme opens or closes. Prices and rates are reviewed every April.</li>
<li><strong>Tested examples.</strong> The worked example leisure centre is made up, and says so, but every figure on its page is checked against the analyser by automated tests.</li>
<li><strong>Costs, not promises.</strong> We show what a pattern costs now, not a guaranteed saving, and say where findings overlap.</li>
<li><strong>Corrections.</strong> If something is wrong or out of date, <a href="contact.html">tell us</a> and we'll fix it and update the date.</li>
</ul>

<p>Follow {OPERATOR} on <a href="https://www.linkedin.com/company/kinetic-energy-consulting/" rel="noopener">LinkedIn</a>.</p>

<h2 id="family">Related sites</h2>
<p>The analyser started as <a href="{kit.HHI_SITE}">Half Hourly Insights</a>, a general-purpose version for any business, and the calculator as the <a href="{kit.SOLAR_SITE}">UK Solar Calculator</a> for commercial solar. This site brings both together for councils, with building presets and guides written for local government.</p>
</div></section>''' + cta('See what your estate data shows', "It's free, there's no sign-up, and your files stay on your computer."))


def core_pages():
    """The pages above, with breadcrumbs, schema and llms.txt lines."""
    home = ('Home', 'index.html')
    meta = {
        'index.html': dict(schema=[APP], faqs=HOME_FAQ, section='Core pages',
                           summary='Free half-hourly estate analyser for UK councils: upload HH data for every building, rank schools, leisure centres, offices, libraries and depots by base load and out-of-hours use, check heat pump headroom, size solar, and plan decarbonisation as one programme; analysis runs in the browser.'),
        'how-it-works.html': dict(crumbs=[home, ('How it works', 'how-it-works.html')], article=True, section='Core pages',
                                  summary='The method in full: reading files, data checks, building type presets (civic office default, school, leisure, library, depot, 24-hour), base load (5th percentile), closed-hours excess, costs, annualisation, findings, capacity and headroom, solar hand-off, and limits.'),
        'get-your-data.html': dict(crumbs=[home, ('Guides', 'guides.html'), ('Getting your half-hourly data', 'get-your-data.html')],
                                   article=True, faqs=GET_DATA_FAQS, section='Guides',
                                   summary='Who holds half-hourly data in a council (supplier, energy bureau, buying organisation, leisure operators, schools, PFI providers), what to ask for and the file layouts the analyser reads.'),
        'faq.html': dict(crumbs=[home, ('Questions and answers', 'faq.html')], faqs=[qa for _, _, items in FAQ for qa in items], section='Core pages',
                         summary='Over 50 plain answers for council teams: where to start, data and information governance, building types, heat pumps and heat network zoning, solar, funding after PSDS, frameworks and partnerships, Scotland and Wales, and using the results.'),
        'contact.html': dict(crumbs=[home, ('Contact', 'contact.html')], section='Core pages',
                             summary=f'Book a call with {OPERATOR} about estate prioritisation, business cases, funding and delivery models.'),
        'thanks.html': dict(noindex=True),
        'privacy.html': dict(crumbs=[home, ('Privacy', 'privacy.html')]),
        'terms.html': dict(crumbs=[home, ('Terms of use', 'terms.html')]),
        'sample-report.html': dict(crumbs=[home, ('Sample report', 'sample-report.html')], section='Core pages',
                                   summary='A sample report for a made-up council leisure centre: 830 MWh a year, 58% base load, a September base load step from 52.5 kW to 70.2 kW, room for a 60 kW heat pump on a 250 kVA supply but not 90 kW, and all of a 184 kWp solar system used on site.'),
        '404.html': dict(noindex=True),
        'about.html': dict(crumbs=[home, ('About', 'about.html')], section='Core pages',
                           summary=f'Who runs the site ({OPERATOR}), why the analyser is free, and how the guides are written, sourced and checked.'),
    }
    out = []
    for file, (title, desc, body, *extra) in PAGES.items():
        extra_head = (extra[0] if extra else '').replace('  <meta name="robots" content="noindex">\n', '')
        out.append(Page(file, title, desc, body, extra_head=extra_head, **meta.get(file, {})))
    return out
