"""
Data guides, the worked example, the glossary and the guides index. Each guide
opens with a direct answer (what search and AI answer engines quote), carries
a few questions marked up as FAQPage, and ends with links to related guides.

Written for council energy, property and climate teams: plain words, terms
explained on first use, as long as it needs to be and no longer.
"Closed-hours excess" is the analyser's figure; "out-of-hours use" is the
general idea.

Figures in the worked example come from the analyser run on
site/samples/example-leisure-centre.csv (made-up data), locked in
analyser/tests/website-claims.test.ts. Re-check them if the file or the
engine changes.
"""
import re

import kit

from kit import (NAV_PARENT, SOLAR_URL, Page, cta, link_card, faq_section, guide, page_hero, photo, related, sources, strip_tags, toc,
                 updated_line)

HOME = ('Home', 'index.html')
GUIDES = ('Guides', 'guides.html')
TYPES = ('Building types', 'building-types.html')
SOLAR = f'<a href="{SOLAR_URL}">solar calculator</a>'


def ref(*n):
    return f'<sup><a href="#sources">{",".join(str(x) for x in n)}</a></sup>'


def guide_page(file, title, h1, lead, description, main, toc_items, faqs, next_links, summary, crumbs=None, section=None):
    crumbs = crumbs or [HOME, GUIDES, (h1, file)]
    NAV_PARENT.setdefault(file, crumbs[1][1])
    body = (page_hero(crumbs[1][0] if crumbs[1] != GUIDES else 'Guide', h1, lead, crumbs=crumbs, image=file[:-5])
            + guide(updated_line() + main + faq_section(faqs) + related(next_links), toc(toc_items + [('questions', 'Questions people ask')]))
            + cta('Try it on your own estate', "It's free, there's no sign-up, and your files stay on your computer."))
    return Page(file, title, description, body, crumbs=crumbs, faqs=faqs, article=True, summary=summary,
                section=section or ('Guides' if crumbs[1] == GUIDES else 'Building types'))


PAGES = []

# ── WORKED EXAMPLE ──────────────────────────────────────────────────────
# Figures: the analyser run on site/samples/example-leisure-centre.csv (made
# up) with the leisure preset, 25p/kWh, 250 kVA agreed capacity, power factor
# 0.95 and a 10% margin. Locked in analyser/tests/website-claims.test.ts.
PAGES.append(guide_page(
  'example-leisure-centre-analysis.html',
  'Worked example: a year of HH data from a council leisure centre',
  'Worked example: a council leisure centre, one year',
  'We ran a year of half-hourly electricity data from a council leisure centre with a 25 metre pool through the analyser. The centre and its readings are made up, but every figure below is what the analyser reports for that file.',
  'A year of half-hourly data from a council leisure centre: base load, a pool hall plant fault, peaks against capacity, heat pump headroom and how much solar it would use.',
  f'''
<p class="answer">This leisure centre spends about £119,000 a year on load that never switches off, because pool pumps and pool hall air handling run around the clock. From September that load stepped up by about 18 kW when the pool hall plant stopped setting back at night. The supply has room for a 60 kW heat pump through the winter but not a 90 kW one, and the centre would use every unit from a solar system of up to about 180 kWp.</p>

<div class="note"><strong>Made-up data.</strong> We invented this leisure centre so we could show the method without using anyone's real data. <a href="samples/example-leisure-centre.csv" download>Download the file</a> and load it into the <a href="analyser/">analyser</a> to follow along. Set it to the <strong>leisure centre or swimming pool</strong> preset and enter 250 kVA as the agreed supply capacity to match the figures here.</div>

<h2 id="site">The building</h2>
<p>A council-owned leisure centre with a 25 metre pool, a learner pool, a four-court sports hall, a gym and a cafe, on one half-hourly meter. It's open 06:00 to 22:30 on weekdays and 07:00 to 20:00 at weekends and on bank holidays, and busiest on weekday evenings. Pool filtration, circulation and the pool hall air handling run around the clock. Gym cooling adds load on summer afternoons.</p>

<h2 id="headline">The headline figures</h2>
<div class="table-wrap"><table><thead><tr><th>Measure</th><th class="num">Value</th><th>What it means</th></tr></thead><tbody>
<tr><td>Electricity a year</td><td class="num">829,765 kWh</td><td>Scaled from 363 days of valid readings. The two clock-change days are held back.</td></tr>
<tr><td>Energy cost a year</td><td class="num">£207,441</td><td>At a flat 25p/kWh, before standing and capacity charges</td></tr>
<tr><td>Base load</td><td class="num">54.5 kW</td><td>The level demand rarely falls below across the whole year</td></tr>
<tr><td>Share that is base load</td><td class="num">58%</td><td>About £119,000 a year of continuous load</td></tr>
<tr><td>Used while closed</td><td class="num">26%</td><td>Of all electricity, overnight and before opening</td></tr>
<tr><td>Busiest half hour</td><td class="num">155.3 kW</td><td>16 July 2024 at 18:00, in a hot spell</td></tr>
</tbody></table></div>
<p>A pool never really closes: water has to be filtered and the pool hall kept dry around the clock. So the questions that matter are what's in the base load, whether it's moving, and how much room is left on the connection for a heat pump.</p>

<h2 id="base">Finding 1: base load stepped up in September and stayed up</h2>
<p>The yearly base load of 54.5 kW hides a change. The base load by month chart shows it:</p>
<div class="table-wrap"><table><thead><tr><th>Month</th><th class="num">Base load</th><th>Month</th><th class="num">Base load</th></tr></thead><tbody>
<tr><td>Apr 2024</td><td class="num">55.9 kW</td><td>Oct 2024</td><td class="num">72.7 kW</td></tr>
<tr><td>May 2024</td><td class="num">54.0 kW</td><td>Nov 2024</td><td class="num">74.3 kW</td></tr>
<tr><td>Jun 2024</td><td class="num">52.8 kW</td><td>Dec 2024</td><td class="num">75.3 kW</td></tr>
<tr><td>Jul 2024</td><td class="num">52.3 kW</td><td>Jan 2025</td><td class="num">76.4 kW</td></tr>
<tr><td>Aug 2024</td><td class="num">52.5 kW</td><td>Feb 2025</td><td class="num">76.1 kW</td></tr>
<tr><td>Sep 2024</td><td class="num">70.2 kW</td><td>Mar 2025</td><td class="num">74.4 kW</td></tr>
</tbody></table></div>
<p>Between August and September the base load rose by about 18 kW. The weather barely changes between those two months, so this isn't heating. Some of the later rise is seasonal, but a step that size in one month points to something that started running and didn't stop.</p>
<p>The heatmap shows where: from 2 September, the hours the centre is closed are darker (higher demand), while opening hours look the same as before. In our made-up story, a controls change over the summer left the pool hall air handling at its daytime rate overnight, and the pool covers stopped going on at night, so the dehumidifiers worked harder. The analyser prices closed-hours use above its reference at about £12,400 a year.</p>
<p>It doesn't show up as an unusual day, because each day only moves a little. That's why the monthly base load chart is worth checking on every pool.</p>

<h2 id="capacity">Finding 2: summer sets the peak, winter sets the heat pump limit</h2>
<p>The busiest half hours fell in the hot week of 15 to 19 July, on weekday evenings when the gym and sports hall were full and the cooling was working hardest. The peak of 155.3 kW is about 163 kVA at an assumed power factor of 0.95, which is 65% of the 250 kVA agreed capacity. Holding back a 10% margin leaves 225 kVA usable.</p>
<p>The largest constant load that fits in every half hour of the year is about 58 kW. A pool heat pump runs mainly from October to April, so the analyser's headroom test lets you check a load in the heating months only:</p>
<ul>
<li><strong>A 60 kW heat pump, running around the clock from October to April, fits.</strong> The highest half hour with it added is about 215 kVA against 225 kVA usable. That's tight.</li>
<li><strong>A 90 kW heat pump doesn't fit.</strong> It would go over the usable capacity in 923 half hours on 149 days, by up to 21 kVA, mostly on winter weekday evenings. That needs a capacity increase from the network operator, a smaller heat pump with a buffer, or controls that hold it back at peak times.</li>
</ul>
<p>This is the check to run before anyone designs a heat pump to replace the pool boilers. See <a href="supply-capacity.html">supply capacity and headroom</a> and <a href="leisure-centres.html">leisure centres and pools</a>.</p>

<h2 id="solar">Finding 3: it would use every unit of a well-sized solar system</h2>
<p>A leisure centre is open long hours seven days a week and the pool plant runs all day, so there's a lot of daytime demand to soak up solar. At UK average output (905 kWh per kWp a year), the analyser estimates:</p>
<div class="table-wrap"><table><thead><tr><th>System size</th><th class="num">Output a year</th><th class="num">Used on site</th><th class="num">Share of centre's use</th></tr></thead><tbody>
<tr><td>184 kWp</td><td class="num">164,919 kWh</td><td class="num">100%</td><td class="num">20%</td></tr>
<tr><td>276 kWp</td><td class="num">247,378 kWh</td><td class="num">94%</td><td class="num">28%</td></tr>
<tr><td>551 kWp</td><td class="num">494,756 kWh</td><td class="num">64%</td><td class="num">38%</td></tr>
<tr><td>919 kWp</td><td class="num">824,683 kWh</td><td class="num">44%</td><td class="num">44%</td></tr>
</tbody></table></div>
<p>Up to about 180 kWp, the centre would use all of it. Few leisure centre roofs take much more than that, so the limit is usually space and roof condition, not demand. A car park canopy is often the way to add more. See <a href="solar-on-council-buildings.html">solar on council buildings</a>, then open the {SOLAR} from the analyser's Solar tab to cost a system.</p>

<h2 id="next-steps">What we'd do next</h2>
<ol>
<li><strong>Take the base load step to the operator and the BMS contractor.</strong> Restore the pool hall night setback and the pool cover routine, then load the next three months of data to confirm the base load has dropped back (see <a href="proving-savings.html">proving a saving worked</a>).</li>
<li><strong>Look for other continuous load.</strong> Even at 54.5 kW, base load is 58% of the bill. Check variable speed drives on pool pumps, filtration turnover rates at night, and lighting in the pool hall and car park.</li>
<li><strong>Confirm the agreed capacity</strong> on the bill before anyone designs a heat pump, and get the 90 kW option priced with and without a capacity increase.</li>
<li><strong>Size solar to the roof and car park you have.</strong> On this profile, all of it would be used on site.</li>
<li><strong>Do the same for every building.</strong> A leisure centre like this is often the single biggest electricity user on a council estate. Load the rest of the estate to see where it ranks.</li>
</ol>
''',
  [('site', 'The building'), ('headline', 'The headline figures'), ('base', 'Base load stepped up in September'),
   ('capacity', 'Peaks and heat pump headroom'), ('solar', 'How much solar it would use'), ('next-steps', "What we'd do next")],
  [('Is this real data?', "No. We made up the leisure centre and its readings so we could show the method without using anyone's real data. Every figure is what the analyser reports for the example file."),
   ('Why is the base load so high?', 'Because pool filtration, circulation and the pool hall air handling run around the clock. Some of it has to; the question is how much, and whether it drops at night when the pool is covered.'),
   ('Can I run the same checks on my own leisure centres?', 'Yes. Ask your supplier or the operator for a year of half-hourly data for each meter, load it into the analyser, set the leisure preset and enter your agreed supply capacity. It runs in your browser and nothing is uploaded.'),
   ('Are these figures savings?', "No. They're what each pattern costs now at 25p/kWh. A saving depends on what you change, and should be confirmed from the meter data afterwards.")],
  [('leisure-centres.html', 'Leisure centres and pools', 'What normal looks like, and what to check first.'),
   ('supply-capacity.html', 'Supply capacity', 'Headroom for heat pumps and EV charging.'),
   ('get-your-data.html', 'Get your own data', 'What to ask your supplier for.')],
  'A made-up council leisure centre run through the analyser: 830 MWh a year, 58% base load, an 18 kW pool hall plant setback fault from September, closed-hours use above reference about £12,400 a year, a 60 kW heat pump fits a 250 kVA supply but 90 kW does not, and it would use all output from up to about 180 kWp of solar.',
  crumbs=[HOME, GUIDES, ('Worked example', 'example-leisure-centre-analysis.html')]))
# The example file, marked up as a free dataset so it can be found and cited.
PAGES[-1].schema.append({
    '@type': 'Dataset', 'name': 'Example half-hourly electricity data for a made-up council leisure centre',
    'description': ('A synthetic year (1 April 2024 to 31 March 2025) of half-hourly electricity import readings for an invented '
                    'council leisure centre with a swimming pool, made to show the City Energy Partnerships analyser: one row per day, '
                    '48 half-hourly kWh readings. Not real data.'),
    'url': kit.url('example-leisure-centre-analysis.html'), 'isAccessibleForFree': True, 'creator': {'@id': kit.ORG_ID},
    'temporalCoverage': '2024-04-01/2025-03-31', 'spatialCoverage': 'United Kingdom',
    'variableMeasured': 'Electricity imported, kWh per half hour',
    'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'text/csv', 'contentUrl': kit.url('samples/example-leisure-centre.csv')}],
})

# ── OUT-OF-HOURS ────────────────────────────────────────────────────────
PAGES.append(guide_page(
  'out-of-hours-electricity.html',
  'Out-of-hours electricity in council buildings: find it and fix it',
  'Out-of-hours use in council buildings',
  'Most council buildings close every evening, every weekend and for whole weeks in the school holidays. Many keep running plant as if they were open, because nobody changed the schedule.',
  'How to find electricity used while council offices, schools, libraries and depots are closed, what usually causes it, and how to fix it.',
  '''
<p class="answer">Out-of-hours use is electricity a building uses while it's closed, above what has to run all the time. On a council estate, look for it in civic offices, schools in the holidays, libraries, community centres and depots. The analyser measures it against each building's own opening hours, prices it at your rates and ranks every building, so the worst gets looked at first.</p>

<h2 id="where">Where to look on a council estate</h2>
<ul>
<li><strong>Civic offices and town halls</strong>, often half-empty since hybrid working, but lit, heated and ventilated as if full.</li>
<li><strong>Schools in the holidays</strong>, where heating and ventilation often run to the term-time schedule for weeks with nobody in.</li>
<li><strong>Libraries and community centres</strong>, open a few days a week but on a weekday-every-day BMS schedule.</li>
<li><strong>Depots</strong>, where workshop heaters, compressors and yard lighting stay on after the shift ends.</li>
<li><strong>Museums, markets and visitor attractions</strong> with seasonal hours that the controls never learned.</li>
</ul>
<p>In the analyser, set each building to its own preset (civic office, school, library or community centre, depot, or market and museum), then adjust the hours. Leave leisure centres on the leisure preset and true 24-hour buildings on the 24-hour preset.</p>

<h2 id="calendar">Get the calendar right first</h2>
<p>Every out-of-hours figure depends on the calendar. Council buildings have patterns that a simple office calendar misses: school term dates, evening lettings of school halls and community rooms, Saturday library opening, election days in polling stations, and council meetings in the evening. Add them as open hours or dated closures, so the figure only shows use that could be avoided.</p>

<h2 id="find">Finding it in the data</h2>
<ul>
<li><strong>Rank the estate.</strong> Load every building at once and sort by closed-hours excess, so the worst school or office gets looked at first.</li>
<li><strong>Split it by type of day.</strong> Weeknights, Saturdays, Sundays and bank holidays each point to different causes.</li>
<li><strong>Look at the heatmap.</strong> Nights and weekends should be pale. Darker blocks show what's running and when it started.</li>
<li><strong>Check the holidays.</strong> A school whose August looks like June has its plant on the term schedule.</li>
</ul>

<h2 id="causes">What usually causes it</h2>
<ul>
<li><strong>Heating and ventilation on the wrong schedule</strong>, or on a weekday-every-day timer.</li>
<li><strong>Bank holidays and school holidays missing</strong> from the BMS calendar.</li>
<li><strong>One evening letting running the whole building</strong>, because the controls can't zone a single hall.</li>
<li><strong>Server rooms, comms cupboards and vending machines</strong>, some needed, many forgotten.</li>
<li><strong>External and car park lighting</strong> on timers that drifted, or photocells that failed on.</li>
<li><strong>Electric heaters and water heaters</strong> left on in empty spaces.</li>
</ul>

<h2 id="fix">Fixing it</h2>
<p>Most fixes are BMS schedule changes, holiday calendars and timers, and they cost little. Agree changes with whoever runs the building (the head teacher, the library manager, the depot supervisor) and keep anything that has to run for safety, security or water hygiene. Then check the next month's data: the closed-hours figure should fall and stay down. See <a href="proving-savings.html">proving a saving worked</a>.</p>
''',
  [('where', 'Where to look'), ('calendar', 'Get the calendar right'), ('find', 'Finding it in the data'), ('causes', 'What usually causes it'), ('fix', 'Fixing it')],
  [('How much out-of-hours use is normal?', 'It depends on the building, so compare similar buildings with each other. A civic office or library should fall close to its base load when closed; a big step above that is worth investigating.'),
   ('What about school holidays?', 'Set schools to the school preset and add the holidays as dated closures. Holiday weeks are often where the biggest waste shows up, because plant runs to the term-time schedule with nobody in.'),
   ('Will fixing it affect building users?', 'Done properly, no. Schedules should match real use, including evening lettings. Agree changes with the people who run each building before you make them.')],
  [('base-load.html', 'Base load', 'What runs all the time, and how to cut it.'),
   ('reading-a-heatmap.html', 'Reading a heatmap', 'See exactly when the waste happens.'),
   ('building-types.html', 'Building types', 'What normal looks like for each kind of council building.')],
  'Out-of-hours electricity on council estates: where to look (offices, schools in holidays, libraries, depots), getting the calendar right, ranking the estate, common causes and fixes.'))

# ── BASE LOAD ───────────────────────────────────────────────────────────
PAGES.append(guide_page(
  'base-load.html',
  'Base load in council buildings: what never switches off',
  'Base load',
  "The load that never switches off is often a big part of a building's bill, and the part most often left unexamined. In a leisure centre it can be more than half.",
  'What makes up base load in council buildings, how to measure it from half-hourly data, and safe ways to reduce it. 1 kW all year is 8,766 kWh.',
  '''
<p class="answer">Base load is the level of electricity a building never drops below, day or night. In a leisure centre it's pool pumps and air handling; in an office it's IT, lifts, fridges, emergency lighting and anything left on. Measure it, watch it month by month, and every kilowatt you remove saves about £2,190 a year at 25p/kWh.</p>

<h2 id="measure">How the analyser measures it</h2>
<p>The analyser converts every valid half-hourly reading to kW and takes the level demand stays above 95% of the time (the 5th percentile). It doesn't use the single lowest reading, because a meter fault or a power cut would drag that down. Two views matter most:</p>
<ul>
<li><strong>Base load by month.</strong> A step up that doesn't follow the weather means something started running and didn't stop. Check this chart on every building.</li>
<li><strong>Base load across the estate.</strong> Rank buildings by base load per square metre, or against similar buildings, to see which carry the most continuous load for their size.</li>
</ul>

<h2 id="what">What makes it up in council buildings</h2>
<div class="table-wrap"><table><thead><tr><th>Building</th><th>Typical continuous load</th><th>Often reducible</th></tr></thead><tbody>
<tr><td>Leisure centres and pools</td><td>Filtration and circulation pumps, pool hall air handling and dehumidification</td><td>Pool covers and night setback, variable speed drives, lower night turnover where water quality allows</td></tr>
<tr><td>Civic offices</td><td>IT, comms rooms, lifts, emergency lighting, fridges</td><td>Floors left lit and ventilated, oversized server cooling, plant in hand</td></tr>
<tr><td>Schools</td><td>IT, kitchen fridges and freezers, security</td><td>Heating and ventilation in the holidays, IT left on</td></tr>
<tr><td>Libraries and community buildings</td><td>Small IT, security, fridges</td><td>Water heaters, lighting, heating on a 7-day timer</td></tr>
<tr><td>Depots</td><td>Security lighting, comms, compressors</td><td>Workshop heaters and compressors left on overnight</td></tr>
</tbody></table></div>

<h2 id="reduce">How to cut it safely</h2>
<ol>
<li><strong>Walk the building when it's closed</strong> with whoever runs it. Note what's on in empty areas and plant rooms.</li>
<li><strong>Sort it into three lists:</strong> must run (safety, security, water hygiene, fridges), could run less (pumps, fans, lighting, IT cooling), and shouldn't be on.</li>
<li><strong>Switch off the third list first.</strong> It costs nothing.</li>
<li><strong>Then the "could run less" list:</strong> setbacks, variable speed drives, LED and sensors.</li>
<li><strong>Check base load by month afterwards.</strong> It should step down and stay down.</li>
</ol>
<p>Never switch off fire, security, emergency lighting or water safety systems to save energy.</p>

<h2 id="solar">Base load and solar</h2>
<p>Base load runs through every sunny afternoon, including weekends, so it soaks up solar output. That's why leisure centres and other long-hours buildings usually use nearly all of what a well-sized system generates, while a school closed for six weeks in summer uses less. The analyser's Solar tab estimates the share from your own profile. See <a href="solar.html">sizing solar from half-hourly data</a>.</p>

<h2 id="worth">Working out the saving</h2>
<p>Multiply the kilowatts you remove by the hours they would have run and by your unit rate. A load running all year is 8,766 hours (the average year, allowing for leap years), so 1 kW is about £2,190 a year at 25p/kWh. A load that only runs while a building is closed is worth less: work out the closed hours from the calendar.</p>
''',
  [('measure', 'How it is measured'), ('what', 'What makes it up'), ('reduce', 'How to cut it safely'), ('solar', 'Base load and solar'), ('worth', 'Working out the saving')],
  [('What share of a building\'s electricity is base load?', 'It varies, so measure your own. In a leisure centre with a pool it is commonly more than half; in our made-up example it is 58%. In an office or school it is usually much less.'),
   ('Why not use the lowest reading?', 'Because one odd half hour, such as a power cut or a meter fault, would drag it down. The 5th percentile is a level the building genuinely stays above.'),
   ('What does 1 kW of base load cost?', 'About 8,766 kWh a year, or about £2,190 at 25p/kWh.')],
  [('out-of-hours-electricity.html', 'Out-of-hours use', 'The waste on top of base load while buildings are closed.'),
   ('example-leisure-centre-analysis.html', 'Worked example', 'How a base load step showed up in one leisure centre.'),
   ('leisure-centres.html', 'Leisure centres and pools', 'The biggest base loads on most estates.')],
  'Base load in council buildings: measured as the 5th percentile, base load by month and across the estate; what makes it up by building type; how to cut it safely; 1 kW all year is 8,766 kWh, about £2,190 at 25p/kWh.'))

PAGES.append(guide_page(
  'supply-capacity.html',
  'Supply capacity in council buildings: kVA headroom for heat pumps',
  'Supply capacity and headroom',
  'Heat pumps, EV fleets and electric depots all add electrical load. Before any of them, check how close your busiest half hours already come to the agreed supply capacity.',
  'How to check a council building\'s agreed supply capacity against half-hourly peaks in kVA, and test a heat pump or EV charging load before a network application.',
  '''
<p class="answer">Agreed supply capacity is the most your connection is contracted to take, in kVA, and it's on your electricity bill. Convert your busiest half hours from kW to kVA (divide by the power factor), keep a safety margin, and the gap is your headroom. For heat pumps, test the heating months only: summer chiller peaks don't matter for a load that runs from October to April.</p>

''' + photo('plant-outside', 'Two engineers with a tablet beside packaged plant, flues and pipework outside a large building', "Heat pumps replacing gas boilers land on the electrical supply. Check the headroom before the design gets too far.") + '''
<h2 id="why">Why capacity decides decarbonisation plans</h2>
<p>Most routes to net zero on a council estate move heat from gas to electricity. A heat pump producing 300 kW of heat at a seasonal efficiency (COP) of 3 draws about 100 kW of electricity. Switching a refuse fleet, pool cars or minibuses to electric adds charging load at the depot, often overnight. If the connection can't take it, the network operator (DNO) has to increase it, which can take years and cost far more than the plant. See <a href="depots-and-fleet.html">depots and fleet</a> and <a href="heat-networks.html">heat networks</a>, which can avoid the question for buildings in a zone.</p>

<h2 id="kva">kW, kVA and power factor</h2>
<p>Half-hourly data gives average demand in each half hour, in kW. Capacity is set in kVA, which also counts reactive power drawn by motors, fans and older lighting. The link is the power factor:</p>
<div class="note"><strong>kVA = kW ÷ power factor.</strong> At 0.95, a 285 kW peak is 300 kVA. If your bill has reactive power charges, your power factor is lower than that, and your real headroom is smaller than a 0.95 assumption suggests.</div>

<h2 id="headroom">Working out headroom from half-hourly data</h2>
<ol>
<li><strong>Use at least a full year</strong>, so you catch both winter heating peaks and summer chiller peaks.</li>
<li><strong>Enter the agreed capacity</strong> from the bill and your power factor (0.95 if you don't know it).</li>
<li><strong>Keep a margin</strong>, typically 10%, for growth and short spikes the half-hour average hides.</li>
<li><strong>Read the firm headroom</strong>: the largest constant extra load that fits in every half hour of the year.</li>
<li><strong>Test the real load.</strong> The analyser's headroom test takes a load in kW, the hours it runs and whether it runs all year or October to April only, and counts the half hours it would push over the limit.</li>
</ol>
<p>In our <a href="example-leisure-centre-analysis.html#capacity">worked example</a>, a leisure centre on a 250 kVA supply has 58 kW of firm headroom across the year, because a July hot spell sets the peak. Tested over the heating months, a 60 kW heat pump fits and a 90 kW one doesn't.</p>

<h2 id="council">What to watch on a council estate</h2>
<ul>
<li><strong>Leisure centres run close to their limits.</strong> Pools have high, steady demand, so a pool heat pump often needs careful sizing or a capacity increase. Test it over the heating months.</li>
<li><strong>Depots charge overnight.</strong> Overnight fleet charging usually fits in the trough, but a whole fleet arriving back at once does not. Test the real charging pattern, and look at smart charging to stagger it.</li>
<li><strong>Schools peak in winter mornings.</strong> Heating start-up, kitchens and IT all land at once. Test a heat pump against those mornings, not the average day.</li>
<li><strong>Several meters, one connection.</strong> Where a site has more than one meter behind one connection, add them up before comparing with capacity. The analyser can group meters into one site.</li>
</ul>

<h2 id="limits">What half-hourly data can't tell you</h2>
<p>Half-hour averages smooth out spikes such as motor starts, so treat the result as an early screen, not a design. Network capacity upstream of your site, fault levels and the cost of an increase come from the DNO. Use the analyser to decide which option to take to them, and to show them your measured profile.</p>

<h2 id="solar">Solar and your connection</h2>
<p>Solar lowers daytime import but adds export capacity questions under G99. On a long-hours building such as a leisure centre, most output is used on site, so export limits rarely cost much; on a school closed for the summer, they can. See <a href="solar-planning-and-grid.html">solar planning and grid connection</a>.</p>
''',
  [('why', 'Why capacity matters'), ('kva', 'kW, kVA and power factor'), ('headroom', 'Working out headroom'), ('council', 'What to watch on a council estate'), ('limits', 'What the data cannot tell you'), ('solar', 'Solar and your connection')],
  [('Where do I find our agreed supply capacity?', 'On the electricity bill, usually as agreed, authorised or available capacity in kVA. Your supplier or DNO can confirm it, and the connection agreement sets it.'),
   ('Why test a heat pump over the heating months only?', 'Because it runs mainly from October to April. A summer chiller peak sets the all-year headroom figure, but it does not coincide with heat pump load.'),
   ('What power factor should I use?', 'Use the figure from your bill or power quality data if you have it. If not, 0.95 is a reasonable starting point; it is probably lower if you pay reactive power charges.'),
   ('Is this enough for a DNO application?', 'No. It is the evidence to decide what to ask for. The DNO studies the network and makes the formal offer.')],
  [('depots-and-fleet.html', 'Depots and fleet', 'Capacity for electric vehicle charging.'),
   ('heat-networks.html', 'Heat networks', 'Where connecting beats an on-site heat pump.'),
   ('example-leisure-centre-analysis.html', 'Worked example', 'Summer peaks and heat pump headroom at one leisure centre.')],
  'Agreed supply capacity for council buildings: kW to kVA, headroom from a year of HH peaks with a margin, testing heat pumps over the heating months, depot fleet charging, school winter mornings, and what to take to the DNO.'))

# ── READING A HEATMAP ───────────────────────────────────────────────────
PAGES.append(guide_page(
  'reading-a-heatmap.html',
  'How to read a half-hourly electricity heatmap',
  'How to read a half-hourly heatmap',
  'One chart, every half hour of the year. It shows things no monthly bill can: a setback that stopped working, a school heated through the holidays, a depot that never switches off.',
  'How to read a half-hourly electricity heatmap for a council building: what normal looks like for offices, schools and leisure centres, and the patterns that point to faults or waste.',
  '''
<p class="answer">A heatmap has one column per day and one row per half hour, coloured by demand. Read the night rows (your base load), the opening-hours band, weekends and holidays (which should be pale in most council buildings), and any date where the pattern changes and stays changed.</p>

<figure class="figure"><img src="images/heatmap-leisure-centre.png" width="1460" height="520" alt="Heatmap of a made-up leisure centre year: a dark band through opening hours, darker weekday evenings, and nights that get darker from September" loading="lazy"><figcaption>Our made-up <a href="example-leisure-centre-analysis.html">leisure centre</a>. Opening hours are the dark band, longest on weekdays. Nights stay fairly dark because the pool plant never stops. From early September the nights get darker still: the pool hall plant has stopped setting back.</figcaption></figure>

<h2 id="axes">What you're looking at</h2>
<ul><li><strong>Across:</strong> days, from the start of the period to the end.</li><li><strong>Down:</strong> time of day, midnight at the top.</li><li><strong>Colour:</strong> demand in each half hour, pale for low and dark for high.</li></ul>
<p>A year is about 17,500 half hours. A table can't show them; a heatmap shows them all, which is why it's the fastest way to understand a site you've never visited.</p>

<h2 id="normal">What normal looks like in council buildings</h2>
<ul>
<li><strong>Offices and libraries:</strong> a dark weekday band and pale nights, weekends and bank holidays.</li>
<li><strong>Schools:</strong> the same in term time, and pale whole weeks in the holidays.</li>
<li><strong>Leisure centres:</strong> a long dark band seven days a week, and nights that never go pale because the pool plant runs all the time. How dark the night rows are is your base load.</li>
<li><strong>Depots:</strong> an early start, often from 05:00 or 06:00, and pale afternoons once the crews are out.</li>
</ul>
<p>If a building that should close doesn't look like that, read <a href="out-of-hours-electricity.html">out-of-hours use</a>.</p>

<h2 id="patterns">Patterns worth checking</h2>
<div class="table-wrap"><table><thead><tr><th>What you see</th><th>What it often means</th></tr></thead><tbody>
<tr><td>Nights and weekends darker from a particular date</td><td>A setback or schedule has stopped working, often after a controls change or maintenance</td></tr>
<tr><td>School holidays as dark as term time</td><td>Heating, ventilation or lighting left on the term-time schedule</td></tr>
<tr><td>One evening a week dark in an otherwise pale row</td><td>An evening letting or meeting, which may be lighting and heating the whole building</td></tr>
<tr><td>Darker afternoons only in hot spells</td><td>Chillers and split cooling; these days usually set the year's peak</td></tr>
<tr><td>Weekday band starting well before the building opens</td><td>Optimum start or fixed timers set too early</td></tr>
<tr><td>Bank holidays as dark as weekdays</td><td>Holiday dates missing from the BMS calendar</td></tr>
<tr><td>A single dark or pale column</td><td>One unusual day: an election count, an outage, works or a reading error</td></tr>
<tr><td>Grey gaps</td><td>Missing readings, not zero use. The analyser never counts missing data as zero</td></tr>
</tbody></table></div>

<h2 id="next">From what you see to what it costs</h2>
<p>The heatmap tells you where to look; the figures tell you whether it matters. In the analyser, click any day to compare it with a typical day of the same kind. Then check base load by month for lasting steps, the unusual days list for one-offs, and the headroom tab for the peak days.</p>
''',
  [('axes', "What you're looking at"), ('normal', 'Normal in council buildings'), ('patterns', 'Patterns worth checking'), ('next', 'From what you see to what it costs')],
  [('What is a carpet plot?', 'Another name for the same chart: one column per day, one row per half hour, coloured by demand.'),
   ('Why is our school dark all through August?', 'Something is running to the term-time schedule with nobody in, most often heating, ventilation or hot water. Check the BMS holiday calendar.'),
   ('Why are some days grey?', 'They have no valid readings. Missing data is shown as missing, so a gap never looks like the site was switched off.'),
   ('Can I see one day in detail?', 'Yes. Click any day in the analyser to compare its half hours with a typical day of the same kind.')],
  [('example-leisure-centre-analysis.html', 'Worked example', 'The leisure centre in the heatmap, finding by finding.'),
   ('out-of-hours-electricity.html', 'Out-of-hours use', 'What the pale rows should look like.'),
   ('base-load.html', 'Base load', 'What the night rows are telling you.')],
  'Reading a half-hourly heatmap for council buildings: night rows as base load, the opening-hours band, schools in the holidays, leisure centres, depots, and patterns such as failed setback, evening lettings and missing data.'))

# ── PROVING A SAVING ────────────────────────────────────────────────────
PAGES.append(guide_page(
  'proving-savings.html',
  'Proving council energy savings with half-hourly data',
  'Proving a saving worked',
  "Funders, boards and finance teams all want to see that a project delivered. Half-hourly data can show it, as long as you compare like with like on a site that never stops changing.",
  'How council energy teams can use half-hourly data to show an energy project worked: matched periods, the right measure for the change, weather, and when you need formal M&V.',
  '''
<p class="answer">Compare a period before the change with a matching period after it, using the same types of day and four to eight weeks either side. Measure the part of demand the change should affect, such as nights and weekends for a ventilation setback, rather than the total bill. Total consumption moves with use, weather and new equipment, so a real saving can easily get lost in it.</p>

''' + photo('board-review', 'A team reviewing charts and printed reports around a meeting table', 'A saving is easier to sign off when the before-and-after comparison is fair and the method is written down.') + '''
<h2 id="why">Why it matters for councils</h2>
<p>Grant-funded projects usually have to report what they saved, energy performance contracts pay on measured savings, partnerships report against agreed targets, and members want evidence before funding the next phase. Even when nobody asks, checking the data is how you find out a setback was overridden or a timer reset after maintenance. The same check run monthly keeps savings from quietly drifting away.</p>

<h2 id="match">Compare like with like</h2>
<ul>
<li><strong>Same types of day.</strong> Weekdays with weekdays, weekends with weekends. Keep bank holidays and the Christmas period out of both sides unless the change is about them.</li>
<li><strong>Enough data.</strong> Four to eight weeks either side usually shows a real change. One week can be thrown by a single unusual day.</li>
<li><strong>Close together.</strong> The nearer the two periods, the less the weather and seasons get in the way.</li>
<li><strong>Leave out the works.</strong> Skip the days when contractors were on site or plant was isolated.</li>
<li><strong>Write down anything else that changed</strong>, such as a change in opening hours, a new tenant or a building closure, so you can explain the result.</li>
</ul>

<h2 id="measure">Measure the right thing</h2>
<div class="table-wrap"><table><thead><tr><th>Change</th><th>What to compare</th></tr></thead><tbody>
<tr><td>Ventilation or pool hall setback</td><td>Demand at night and at weekends, and base load by month</td></tr>
<tr><td>LED and sensors</td><td>Daytime demand, plus nights in buildings with lighting left on</td></tr>
<tr><td>Variable speed drives on pumps and fans</td><td>Base load, and demand in the hours the plant runs</td></tr>
<tr><td>BMS schedules in offices, schools and libraries</td><td>Closed-hours excess, by type of day</td></tr>
<tr><td>Solar</td><td>Daytime import on sunny days against the solar estimate (imports should fall)</td></tr>
<tr><td>Heat pumps replacing gas boilers</td><td>Electricity rises, as expected. Measure the fall in gas alongside it, and check the new peak against capacity</td></tr>
</tbody></table></div>

<h2 id="weather">Weather and seasons</h2>
<p>Chillers, electric heating and heat pumps follow the weather. If the before period was hotter or colder than the after period, some of the change is weather. For weather-sensitive changes, compare the same weeks a year apart as a cross-check, or adjust using degree days.</p>

<h2 id="analyser">In the analyser</h2>
<ul>
<li><strong>Did a change make a difference?</strong> on the Base load tab compares matched weeks either side of a date you choose.</li>
<li><strong>Compare periods</strong> on the Heatmap tab puts any two periods side by side.</li>
<li><strong>Persistent changes</strong> on the Unusual days tab flags lasting shifts, so you can check the change appears when you'd expect it to.</li>
</ul>

<h2 id="mv">When you need formal M&amp;V</h2>
<p>For an energy performance contract or a funded project with savings targets, agree a measurement and verification plan before work starts. The International Performance Measurement and Verification Protocol (IPMVP) sets out recognised methods: the baseline period, what gets adjusted for (weather, occupancy, operating hours) and how savings are reported. The half-hourly checks above are a good way to watch progress between formal reports.</p>
''',
  [('why', 'Why it matters'), ('match', 'Compare like with like'), ('measure', 'Measure the right thing'), ('weather', 'Weather and seasons'), ('analyser', 'In the analyser'), ('mv', 'Formal M&V')],
  [('How long should we wait before checking?', 'Four to eight weeks after the change, compared with the same length of time before it, is usually enough to see a real change.'),
   ('Why has the bill not gone down after our project?', 'Use, weather, prices and new equipment all move the total. Compare the specific part of demand the change should affect.'),
   ('Our electricity went up after installing heat pumps. Did it fail?', 'Not necessarily. Heat pumps move heat from gas to electricity, so electricity rises. Judge them on total energy, cost and carbon, with gas included.'),
   ('Can this replace a formal M&amp;V report?', 'No. It is a good check, but formal measurement and verification, for example under IPMVP, agrees the baseline and adjustments up front.')],
  [('base-load.html', 'Base load', 'The measure most switch-off changes affect.'),
   ('delivery-models.html', 'Delivery models', 'Energy performance contracts pay on measured savings.'),
   ('decarbonisation-funding.html', 'Funding', 'Where the projects being proved come from.')],
  'Proving an energy saving on a council estate with HH data: matched periods, the right measure per change (setback, LED, VSDs, BMS schedules, solar, heat pumps), weather, analyser tools and formal M&V under IPMVP.'))

# ── MHHS ────────────────────────────────────────────────────────────────
PAGES.append(guide_page(
  'half-hourly-settlement.html',
  'Market-wide half-hourly settlement (MHHS) explained',
  'Market-wide half-hourly settlement explained',
  "Britain is moving every electricity meter onto half-hourly settlement. Here's what that means for businesses and public sector organisations, and why it makes your half-hourly data more useful.",
  'What market-wide half-hourly settlement (MHHS) is, the timetable to 2027, who runs it, and what it means for business and public sector electricity customers.',
  '''
<p class="answer">Market-wide half-hourly settlement (MHHS) means suppliers will be charged for the electricity their customers actually use in each half hour, instead of an estimate based on standard usage profiles. The move began in October 2025 and is due to finish in May 2027. If you have a smart or advanced meter, your half-hourly readings become part of how your electricity is settled, so it's worth asking your supplier for them.</p>

''' + photo('site-plans-substation', 'Four people in hard hats and high-visibility vests reviewing site plans next to a substation and solar panels') + '''
<h2 id="what">What it is</h2>
<p>Large sites have been settled half-hourly for years. Most smaller sites have been settled using standard profiles, which are estimates of when a typical customer uses electricity. MHHS replaces those estimates with actual half-hourly readings wherever a meter can provide them.<sup><a href="#sources">1</a></sup></p>
<p>The programme's stated objective is "to maximise the opportunities provided by smart metering by developing and implementing an enduring process for MHHS, that delivers benefits for consumers and enables a smart, flexible energy system."<sup><a href="#sources">2</a></sup></p>

<h2 id="who">Who runs it</h2>
<p>Ofgem decided to go ahead with MHHS on 20 April 2021.<sup><a href="#sources">1</a></sup> Ofgem is the programme sponsor and appointed Elexon as Senior Responsible Owner and Implementation Manager. Delivery is led by the energy industry.<sup><a href="#sources">2</a></sup></p>

<h2 id="timeline">The timetable</h2>
<div class="table-wrap"><table><thead><tr><th>Date</th><th>Milestone</th></tr></thead><tbody>
<tr><td>20 April 2021</td><td>Ofgem decision to introduce MHHS (originally planned to finish in October 2025)</td></tr>
<tr><td>21 October 2025</td><td>Migration to the new arrangements began, for all meter types</td></tr>
<tr><td>7 May 2027</td><td>Migration due to be complete, with all energy settled under the new arrangements</td></tr>
<tr><td>2 July 2027</td><td>Settlement moves from a 14-month to a four-month timetable</td></tr></tbody></table></div>
<p>Dates as published by Ofgem and the MHHS programme in November 2026. Check the programme's milestone page for the latest.<sup><a href="#sources">1, 3</a></sup></p>

<h2 id="you">What it means for your organisation</h2>
<ul><li><strong>You don't need to do anything to be moved across.</strong> Your supplier handles it.</li><li><strong>Microbusinesses can't opt out.</strong> Ofgem's decision says half-hourly data will be processed for settlement for domestic customers unless they opt out, and that microbusiness customers will not be able to opt out.<sup><a href="#sources">1</a></sup></li><li><strong>Tariffs may change.</strong> Ofgem expects MHHS to encourage suppliers to offer tariffs that reward using electricity at cheaper times of day, known as time-of-use tariffs.<sup><a href="#sources">1</a></sup></li><li><strong>Half-hourly data becomes standard.</strong> If your meter records half-hourly readings, your supplier uses them. Ask for a copy and you can see exactly when your sites use electricity.</li></ul>
<p>Under half-hourly settlement and time-of-use tariffs, the time of day you use electricity will matter more. Understanding your half-hourly pattern now, including what runs overnight and at weekends, will help you choose a suitable tariff and reduce costs.</p>
''' + sources([
    ('Ofgem: Electricity Retail Market-wide Half-hourly Settlement: Decision and Full Business Case (20 April 2021)', 'https://www.ofgem.gov.uk/decision/electricity-retail-market-wide-half-hourly-settlement-decision-and-full-business-case'),
    ('MHHS Programme: Programme overview', 'https://www.mhhsprogramme.co.uk/programme-information/programme-overview'),
    ('MHHS Programme: Key programme milestones', 'https://www.mhhsprogramme.co.uk/programme-information/key-programme-milestones')]),
  [('what', 'What it is'), ('who', 'Who runs it'), ('timeline', 'The timetable'), ('you', 'What it means for your organisation')],
  [('When does market-wide half-hourly settlement finish?', "Migration is due to be complete on 7 May 2027, with the move to a four-month settlement timetable on 2 July 2027, according to the MHHS programme's published milestones."),
   ('Do I need to do anything?', 'No. Your supplier moves your meters across. It is worth asking them for your half-hourly data, so you can see when your sites use electricity.'),
   ('Can a business opt out of half-hourly data collection?', "Ofgem's 2021 decision says microbusiness customers will not be able to opt out of their half-hourly data being processed for settlement. Domestic customers can opt out.")],
  [('get-your-data.html', 'Getting your data', 'What to ask your supplier for.'),
   ('glossary.html', 'Glossary', 'Settlement, MPAN, kVA and other terms.'),
   ('out-of-hours-electricity.html', 'Out-of-hours use', 'The first thing to look at in your data.')],
  'Market-wide half-hourly settlement: Ofgem decision 20 April 2021; migration began 21 October 2025, due complete 7 May 2027; four-month settlement timetable from 2 July 2027; microbusinesses cannot opt out.'))


# ── GLOSSARY ────────────────────────────────────────────────────────────
GLOSSARY_GROUPS = [
  ('Councils and delivery', [
    ('Climate emergency declaration', 'A formal council motion recognising the climate crisis, usually with a target date for the council\'s own emissions to reach net zero. <a href="council-net-zero-targets.html">More</a>.'),
    ('Climate action plan', 'A council\'s plan for reaching its net zero targets, covering its own estate and fleet and, usually, the wider area. <a href="council-net-zero-targets.html#plans">More</a>.'),
    ('Concession', 'A long contract in which a partner is given the right to deliver and operate services or assets, and takes much of the risk in return. Some council energy partnerships use this structure. <a href="energy-partnerships.html#structures">More</a>.'),
    ('Display Energy Certificate (DEC)', 'A certificate showing the actual energy use of a public building, required for larger buildings occupied by public authorities and frequently visited by the public.'),
    ('Energy performance contract (EPC)', 'A contract in which a provider designs and installs energy measures and guarantees the savings they will deliver. Not to be confused with an Energy Performance Certificate. <a href="delivery-models.html#epc">More</a>.'),
    ('Great British Energy (GBE)', 'The publicly owned energy company set up by the UK government. It funds solar on schools and other public buildings and leads the Local Power Plan. <a href="decarbonisation-funding.html#gbe">More</a>.'),
    ('Investment grade proposal (IGP)', 'The detailed design, price and guaranteed savings a provider produces under an energy performance contract before works start. <a href="delivery-models.html#epc">More</a>.'),
    ('Local Net Zero Hubs', 'Government-funded regional hubs in England that give councils free help to develop net zero projects and attract investment. <a href="decarbonisation-funding.html#support">More</a>.'),
    ('Local Power Plan', 'The UK government and Great British Energy\'s 2026 plan for community and local energy, backed by up to £1 billion. <a href="decarbonisation-funding.html#gbe">More</a>.'),
    ('National Wealth Fund (NWF)', 'The government-owned investment bank. Among other things it lends to local authorities for clean energy and infrastructure projects. <a href="decarbonisation-funding.html#borrowing">More</a>.'),
    ('Public Sector Decarbonisation Scheme (PSDS)', 'The government grant scheme, delivered by Salix, that funded heat decarbonisation and energy efficiency in public buildings. No future funding is available beyond projects already awarded. <a href="decarbonisation-funding.html#psds">More</a>.'),
    ('Re:fit', 'A national framework for energy performance contracting, run by Local Partnerships and the Greater London Authority. The current version is RE:FIT 5. <a href="delivery-models.html#epc">More</a>.'),
    ('Salix', 'Salix Finance, the government-owned body that delivers public sector decarbonisation grants and loans across the UK. <a href="decarbonisation-funding.html">More</a>.'),
    ('Social value', 'The wider economic, social and environmental benefit a contract delivers for a place, such as local jobs, apprenticeships and community energy. Usually scored in procurement and tracked over the contract. <a href="energy-partnerships.html#value">More</a>.'),
    ('Strategic energy partnership', 'A long-term contract between a council and a private partner to plan, finance and deliver a pipeline of decarbonisation projects across an area, rather than one project at a time. <a href="energy-partnerships.html">More</a>.'),
    ('Unmetered supply (UMS)', 'Electricity billed from an inventory of equipment and agreed operating hours rather than a meter. Most street lighting is supplied this way. <a href="street-lighting.html">More</a>.'),
    ('Heat network zone', 'An area in England designated as one where heat networks are expected to be the lowest-cost way to decarbonise heat. <a href="heat-networks.html#zoning">More</a>.'),
    ('Zone coordinator', 'The body, often a council or combined authority, that will plan and oversee a heat network zone under the zoning regulations. <a href="heat-networks.html#zoning">More</a>.'),
  ]),
  ('Heat, solar and the grid', [
    ('Agreed supply capacity', 'The most a site\'s connection is contracted to draw, in kVA, shown on larger electricity bills. Also called authorised or available capacity. <a href="supply-capacity.html">More</a>.'),
    ('Combined heat and power (CHP)', 'A gas engine that generates electricity on site and uses its waste heat for heating and hot water. Found on some leisure centres and civic buildings; as the grid gets cleaner, its carbon advantage over grid electricity has largely gone.'),
    ('Coefficient of performance (COP)', 'Heat delivered by a heat pump per unit of electricity used. A COP of 3 means 3 kWh of heat for 1 kWh of electricity. Averaged over a season it is the SCOP.'),
    ('Distribution network operator (DNO)', 'The company that runs the local electricity network, agrees your supply capacity and approves generation such as solar. The first two digits of the MPAN show which one you are on. <a href="mpan-profile-class.html#bottom">More</a>.'),
    ('Export limit', 'A cap, agreed with the DNO and enforced by a control system, on how much a site\'s solar or batteries can send back to the network. Usually costs a long-hours building such as a leisure centre little. <a href="solar-planning-and-grid.html#g99">More</a>.'),
    ('Firm headroom', 'The largest constant extra load a supply could take in every half hour of the period without going over its agreed capacity less a safety margin. <a href="supply-capacity.html#headroom">More</a>.'),
    ('G99', 'The engineering recommendation setting how larger generators, including most larger council solar systems and batteries, apply to the DNO to connect. <a href="solar-planning-and-grid.html#g99">More</a>.'),
    ('Power purchase agreement (PPA)', 'A contract to buy electricity from a generator at an agreed rate, often from a solar system a funder owns on your site. <a href="paying-for-solar.html#ppa">More</a>.'),
    ('Self-consumption', 'The share of a solar system\'s output used on site at the time it is generated rather than exported. On a long-hours building such as a leisure centre it is usually high. <a href="solar.html#share">More</a>.'),
  ]),
  ('Reading half-hourly data', [
    ('Annualised figure', 'A yearly total scaled up from the valid readings, used when the data falls short of a full year or has gaps. The analyser withholds it below six months.'),
    ('Base load', 'The level a site\'s demand rarely falls below, measured by the analyser as the 5th percentile of half-hourly demand. In a leisure centre it is often more than half the bill. <a href="base-load.html">More</a>.'),
    ('Closed-hours excess', 'Electricity used while a building should be closed, above its base load. Used for offices, schools, libraries and depots, not 24-hour buildings. <a href="out-of-hours-electricity.html">More</a>.'),
    ('Coverage', 'The share of expected half-hourly readings that are present and valid.'),
    ('Degree days', 'A measure of how cold or warm a period was, used to compare heating or cooling energy across periods with different weather.'),
    ('Half-hourly (HH) data', 'The electricity a meter records in each half hour: 48 readings a day, 17,520 in a normal year.'),
    ('Heatmap', 'One chart of every half hour in a period, a column per day and a row per half hour, coloured by demand. Also called a carpet plot. <a href="reading-a-heatmap.html">More</a>.'),
    ('kVA', 'Kilovolt-ampere, the unit of apparent power that supply capacity is set in. kVA = kW ÷ power factor.'),
    ('kW', 'Kilowatt, the rate electricity is being used. A half-hourly reading in kWh divided by 0.5 gives the average kW for that half hour.'),
    ('kWh', 'Kilowatt-hour, the unit of energy you are billed for. 1 kW for one hour is 1 kWh.'),
    ('Load factor', 'Average demand divided by peak demand. Leisure centres have high load factors because demand never falls far.'),
    ('Low-activity window', 'The hours the analyser treats as a 24-hour site\'s quietest, 01:00 to 05:00 by default, in place of closed hours.'),
    ('MPAN', 'Meter point administration number: the 13-digit number on the bottom line of the supply number on an electricity bill. <a href="mpan-profile-class.html">More</a>.'),
    ('Peak demand', 'The highest half-hourly average demand in a period, in kW or kVA. In many council buildings it falls on a cold winter morning; in buildings with cooling, on a hot summer afternoon.'),
    ('Power factor', 'The ratio of real power (kW) to apparent power (kVA), between 0 and 1. Motors and fans lower it.'),
  ]),
  ('On the electricity bill', [
    ('Capacity Market (CM)', 'A scheme paying providers to keep reliable capacity available, charged on use between 4pm and 7pm on working days from November to February. <a href="non-energy-charges.html#cm">More</a>.'),
    ('Climate Change Levy (CCL)', 'A tax per kWh on energy used by businesses and public bodies. <a href="non-energy-charges.html#ccl">More</a>.'),
    ('Distribution Use of System (DUoS)', 'Charges for using the local network, set by the DNO: unit rates by time band, capacity charges and daily charges. <a href="non-energy-charges.html#duos">More</a>.'),
    ('Market-wide half-hourly settlement (MHHS)', 'The move to settle every electricity meter in Great Britain on half-hourly data. <a href="half-hourly-settlement.html">More</a>.'),
    ('Non-energy costs', 'Everything in the electricity price apart from the wholesale energy: network charges, policy costs and taxes. <a href="non-energy-charges.html">More</a>.'),
    ('Profile class', 'The first two digits of the top line of the supply number. 00 means the supply is settled half-hourly. <a href="mpan-profile-class.html#top">More</a>.'),
    ('Transmission Network Use of System (TNUoS)', 'Charges for the national high-voltage network, mainly a fixed daily charge per site for business supplies. <a href="non-energy-charges.html#tnuos">More</a>.'),
  ]),
]

for _, items in GLOSSARY_GROUPS:
    items.sort(key=lambda t: t[0].lower())
GLOSSARY = [t for _, items in GLOSSARY_GROUPS for t in items]


def _term_id(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower().split(' (')[0]).strip('-')


NAV_PARENT['glossary.html'] = 'guides.html'
PAGES.append(Page(
  'glossary.html', 'Glossary of council energy and half-hourly data terms',
  'Plain definitions of council energy and half-hourly electricity terms: base load, kVA, MPAN, PSDS, Re:fit, energy performance contracts, heat network zones and more.',
  page_hero('Guide', 'Glossary', 'The council, energy and data terms used on this site, in plain words.',
            crumbs=[HOME, GUIDES, ('Glossary', 'glossary.html')], image='glossary')
  + guide(updated_line() + '<p class="answer">These are the terms council teams meet when they work with half-hourly electricity data and plan decarbonisation: delivery and funding terms such as Re:fit, PSDS and energy performance contracts; heat, solar and grid terms; the measures the analyser reports; and the charges on an electricity bill.</p>'
          + ''.join(f'<h2 id="{_term_id(g)}">{g}</h2><dl class="glossary">' + ''.join(
              f'<div id="{_term_id(t)}"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items) + '</dl>' for g, items in GLOSSARY_GROUPS),
          toc([(_term_id(g), g) for g, _ in GLOSSARY_GROUPS]))
  + cta('See the terms in your own data', "It's free, there's no sign-up, and nothing is uploaded."),
  crumbs=[HOME, GUIDES, ('Glossary', 'glossary.html')], article=True, section='Guides',
  summary='Definitions for council energy and half-hourly data: climate emergency, Re:fit, energy performance contracts, IGP, PSDS, Salix, Great British Energy, Local Power Plan, National Wealth Fund, strategic partnerships, social value, heat network zones, unmetered supply, kVA, base load, firm headroom, self-consumption and bill charges.',
  schema=[{'@type': 'DefinedTermSet', 'name': 'Council energy and half-hourly data glossary', 'hasDefinedTerm': [
      {'@type': 'DefinedTerm', 'name': t, 'description': strip_tags(d).replace(' More.', '')} for t, d in GLOSSARY]}]))

GUIDE_GROUPS = [
  ('Decarbonising the council estate', [
    ('council-estate-decarbonisation.html', 'The council estate challenge', 'Targets, funding, buildings, heat and delivery capacity in one place, and where to start.'),
    ('council-net-zero-targets.html', 'Council net zero targets', 'Climate emergency declarations, own-estate targets and climate action plans.'),
    ('decarbonisation-funding.html', 'Funding routes', 'After PSDS: Great British Energy, borrowing, the National Wealth Fund and devolved schemes.'),
    ('funding-tracker.html', 'Funding and frameworks tracker', "What's open, closed and expected, checked every month."),
    ('scotland-council-decarbonisation.html', 'Scotland', 'LHEES, climate duties, the 2038 clean heat proposal and Scottish funding.'),
    ('wales-council-decarbonisation.html', 'Wales', 'The 2030 public sector ambition, Audit Wales findings and Welsh funding.'),
    ('energy-partnerships.html', 'Long-term energy partnerships', 'Treating the estate as one programme, with one partner.'),
    ('delivery-models.html', 'Delivery models compared', 'Projects, frameworks, energy performance contracts, PPAs and partnerships.'),
    ('heat-networks.html', 'Heat networks and zoning', 'What zoning means for council buildings, and the zone coordinator role.'),
    ('solar-on-council-buildings.html', 'Solar on council buildings', 'Which buildings suit it, and how to size it from your data.'),
    ('building-types.html', 'Building types', 'Schools, leisure centres, offices, libraries, depots, street lighting and housing.'),
  ]),
  ('Solar', [
    ('solar.html', 'Sizing solar from half-hourly data', 'How the analyser measures the share you would use.'),
    ('solar-calculator-method.html', 'How the solar calculator works', 'Method, sunshine data and every assumption.'),
    ('solar-cost.html', 'What solar costs', 'Installed costs by roof and mounting type.'),
    ('solar-payback.html', 'Solar payback', 'How long it takes, and what moves it.'),
    ('solar-generation.html', 'How much solar generates', 'Output by region, orientation and tilt.'),
    ('solar-planning-and-grid.html', 'Planning and grid connection', 'Permitted development, G99 and other hurdles.'),
    ('paying-for-solar.html', 'Paying for solar', 'Buying, borrowing, leasing and PPAs.'),
  ]),
  ('Your half-hourly data', [
    ('get-your-data.html', 'Getting your half-hourly data', 'Who has it, what to ask for, a letter template, and the file formats the analyser reads.'),
    ('example-council-estate-analysis.html', 'Worked example: a council estate', 'Twelve buildings ranked and sorted into a first programme.'),
    ('example-leisure-centre-analysis.html', 'Worked example: a leisure centre', 'What the analyser found in a year of data from one leisure centre.'),
    ('reading-a-heatmap.html', 'How to read a heatmap', 'Every half hour of a year on one chart, and the patterns to look for.'),
    ('base-load.html', 'Base load', 'What always runs, how to measure it and how to reduce it.'),
    ('out-of-hours-electricity.html', 'Out-of-hours electricity use', 'Offices, schools, libraries and depots while closed.'),
    ('supply-capacity.html', 'Supply capacity and kVA', 'Capacity, power factor and headroom for heat pumps and EV charging.'),
    ('proving-savings.html', 'Proving a saving worked', 'How to compare before and after fairly.'),
    ('half-hourly-settlement.html', 'Half-hourly settlement (MHHS)', 'What the move to half-hourly settlement means.'),
    ('mpan-profile-class.html', 'Reading your MPAN', 'Profile class, network region and meter type.'),
    ('electricity-benchmarks.html', 'Electricity benchmarks', 'Typical kWh per m² by building type.'),
    ('glossary.html', 'Glossary', 'kW, kVA, Re:fit, PSDS, heat network zones and other terms.'),
  ]),
  ('Prices and bills', [
    ('business-electricity-price.html', "What's in a non-domestic electricity price", 'Wholesale, network, policy, tax and supplier costs.'),
    ('non-energy-charges.html', 'Non-energy charges explained', 'TNUoS, DUoS, BSUoS, levies and taxes.'),
    ('electricity-prices-ten-years.html', 'Ten years of electricity prices', 'What organisations paid from 2015 to 2026, and why.'),
    ('non-energy-costs-outlook.html', 'Where non-energy costs are heading', 'Published forecasts and decisions for 2027 and beyond.'),
  ]),
]
GUIDE_LIST = [g for _, items in GUIDE_GROUPS for g in items]


def guide_group(title, items):
    """One group on the guides page: our own guides as picture cards, then any
    general pages whose original lives on a sister site as a plain list, so
    the page isn't a wall of near-identical cards."""
    own = [i for i in items if i[0] not in kit.CANONICAL_ELSEWHERE]
    ref = [i for i in items if i[0] in kit.CANONICAL_ELSEWHERE]
    out = f'<h2 class="section-title" style="margin-top:40px">{title}</h2>'
    if own:
        out += '<div class="link-grid">' + ''.join(link_card(f, t, d) for f, t, d in own) + '</div>'
    if ref:
        out += ('<div class="ref-list"><h3>' + ('General reference' if own else 'Reference guides') + '</h3><ul>'
                + ''.join(f'<li><a href="{f}">{t}</a><span>{d}</span></li>' for f, t, d in ref) + '</ul></div>')
    return out


NAV_PARENT['get-your-data.html'] = 'guides.html'
PAGES.append(Page(
  'guides.html', 'Guides for councils: estate decarbonisation, partnerships, solar and data',
  'Plain guides for council energy, property and climate teams: net zero targets, funding after PSDS, energy partnerships, delivery models, heat networks, solar and half-hourly data.',
  page_hero('Guides', 'Guides for council teams', 'Clear answers to the questions energy, property and climate teams ask about decarbonising the council estate, funding it and delivering it.',
            crumbs=[HOME, GUIDES], image='guides') +
  '<section class="section"><div class="section-inner">' +
  ''.join(guide_group(g, items) for g, items in GUIDE_GROUPS) +
  '<p class="note" style="margin-top:32px">Looking for your type of building? See <a href="building-types.html" style="color:var(--blue);text-decoration:underline">what to look for by building type</a>.</p></div></section>'
  + cta('Ready to look at your own estate?', "It's free, there's no sign-up, and nothing is uploaded."),
  crumbs=[HOME, GUIDES], section='Guides', summary='Index of guides.'))
