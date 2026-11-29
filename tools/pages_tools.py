"""
Tools: everything on this site you can use, plus the three sister sites run by
the same team. Screenshots live in site/images/screens (1440 x 900 plus an
-800 copy); retake them when a tool's look changes.

Keep links to the sister sites relevant and in context. Don't add them to
every page's footer with keyword anchors: that reads as a link network.
"""
from kit import OPERATOR
from pages_guides import HOME, guide_page

SOLAR_SITE = 'https://uksolarcalculator.co.uk/'
HHI_SITE = 'https://hhinsights.co.uk/'
HOSPITAL_SITE = 'https://hospitalenergy.co.uk/'


def screen(name, alt, caption='', lazy=True):
    big, small = f'images/screens/{name}.jpg', f'images/screens/{name}-800.jpg'
    cap = f'<figcaption>{caption}</figcaption>' if caption else ''
    load = ' loading="lazy"' if lazy else ''
    return (f'<figure class="figure screen"><img src="{big}" srcset="{small} 800w, {big} 1440w" '
            f'sizes="(max-width: 860px) 100vw, 860px" width="1440" height="900" alt="{alt}"{load}>{cap}</figure>')


def tool(id_, name, href, who, body, uses, links, img, alt, ext=False):
    tgt = ' rel="noopener"' if ext else ''
    use = ''.join(f'<li>{u}</li>' for u in uses)
    more = ''.join(f'<li><a href="{h}"{tgt}>{t}</a></li>' for h, t in links)
    head = name[4:] if name.startswith('the ') else name
    head = head[0].upper() + head[1:]
    return f'''
<section class="tool-block" id="{id_}">
<h2>{head}</h2>
<p class="tool-who">{who}</p>
{screen(img, alt)}
{body}
<h3>Use it for</h3>
<ul>{use}</ul>
<h3>Start here</h3>
<ul class="tool-links">{more}</ul>
<p><a class="btn btn-teal" href="{href}"{tgt}>Open {name}</a></p>
</section>'''


ON_SITE = (
  tool('analyser', 'the estate analyser', 'analyser/', 'Built for council estates',
       '<p>Load a year of half-hourly readings for every metered building and it ranks them side by side: base load, use while closed, headroom for heat pumps and chargers, and how much solar each would use. It then groups the buildings into a programme outline: quick wins, solar first, heat pump ready and capacity check. It runs in your browser, so meter data never leaves your computer.</p>',
       ['ranking every building at once, with presets for schools, leisure, offices and depots',
        'finding heating, lighting and plant left on while buildings are shut',
        'checking supply headroom before a heat pump or charging scheme',
        'portfolio and building reports in PDF or Excel for members and funders'],
       [('analyser/#sample-estate', 'Open the twelve-building sample estate'), ('example-council-estate-analysis.html', 'Worked example: a council estate'), ('how-it-works.html', 'How the analyser works')],
       'cep-analyser', 'The estate analyser showing a made-up council estate of 12 buildings ranked, with a programme outline of quick wins and solar-first buildings'),
  tool('solar', 'the solar calculator', 'solar-calculator.html', 'For a council roof, car park or site',
       '<p>Draw a roof or car park on a satellite map, or enter its size, and it works out system size, cost, generation, savings and payback, for buying outright or a power purchase agreement. Send a building from the analyser and it uses that building\'s measured demand, not a typical profile.</p>',
       ['sizing solar to what a building really uses',
        'comparing buying outright with a power purchase agreement',
        'a first business case before a feasibility study'],
       [('solar-calculator-method.html', 'How the calculator works'), ('solar-on-council-buildings.html', 'Solar on council buildings'), ('solar-payback.html', 'Solar payback')],
       'cep-solar', 'The solar calculator showing estimated first-year savings, payback and 25-year benefit for a flat roof'),
  tool('tracker', 'the funding tracker', 'funding-tracker.html', 'Checked every month',
       '<p>What\'s open, recently closed and expected in council decarbonisation funding and frameworks across England, Scotland and Wales, each with a source. Sign up and the changes come to you by email once a month.</p>',
       ['knowing when a grant window opens before it closes',
        'seeing which frameworks you can buy through',
        'planning feasibility work so you\'re ready for the next round'],
       [('decarbonisation-funding.html', 'Funding routes explained'), ('scotland-council-decarbonisation.html', 'Scotland'), ('wales-council-decarbonisation.html', 'Wales')],
       'cep-tracker', 'The funding and frameworks tracker page, checked monthly'),
)

SISTERS = (
  tool('uk-solar-calculator', 'UK Solar Calculator', SOLAR_SITE, 'For commercial and public sector solar',
       '<p>Our longest-running tool: a free solar calculator and guides for UK businesses and public bodies. Use it for a quick estimate from a postcode and roof area, and for its guides on cost, payback, funding and grid connection, which apply to council buildings as much as commercial ones.</p>',
       ['a two-minute estimate from a postcode and roof area',
        'plain guides to solar cost, payback and zero upfront cost deals',
        'planning permission and grid connection questions'],
       [(SOLAR_SITE + 'cities.html', 'Solar for councils and local authorities'), (SOLAR_SITE + 'zero-upfront-cost-solar.html', 'How zero upfront cost solar works'), (SOLAR_SITE + 'planning-and-grid.html', 'Planning permission and grid connection')],
       'uksolar-home', 'The UK Solar Calculator home page with a quick solar estimate', ext=True),
  tool('half-hourly-insights', 'Half Hourly Insights', HHI_SITE, 'For any business or public sector meter',
       '<p>The original half-hourly analyser, for any organisation with half-hourly meters. Its guides go deeper on the data itself: reading heatmaps, base load, supply capacity, benchmarks, and how to get data from each of the big suppliers.</p>',
       ['step-by-step help getting half-hourly data from your supplier',
        'understanding what a heatmap or base load figure is telling you',
        'electricity prices, non-energy charges and where they\'re heading'],
       [(HHI_SITE + 'offices-council-buildings.html', 'Offices and council buildings: what the data shows'), (HHI_SITE + 'example-school-analysis.html', 'Worked example: a primary school'), (HHI_SITE + 'non-energy-costs-outlook.html', 'Where non-energy costs are heading')],
       'hhinsights-heatmap', 'Half Hourly Insights showing a year of half-hourly readings as a heatmap, with opening and closing times marked', ext=True),
  tool('hospital-energy-insights', 'Hospital Energy Insights', HOSPITAL_SITE, 'For NHS and healthcare estates',
       '<p>The healthcare version, for NHS trusts, health boards and independent hospitals. Councils often share sites, heat networks and partners with local NHS bodies, and many of the hard questions overlap: replacing CHP, electrical capacity for heat pumps, and paying for it all.</p>',
       ['moving away from gas CHP, common in council leisure centres too',
        'electrical capacity for heat pumps on large sites',
        'joint projects with local NHS bodies on shared or neighbouring sites'],
       [(HOSPITAL_SITE + 'moving-away-from-chp.html', 'Moving away from CHP'), (HOSPITAL_SITE + 'hospital-electrical-capacity.html', 'Electrical capacity for heat pumps'), (HOSPITAL_SITE + 'healthcare-estates-decarbonisation.html', 'The healthcare estates challenge')],
       'hospital-site', 'Hospital Energy Insights showing a 24-hour hospital site with its base load and cost', ext=True),
)

PAGES = [guide_page(
  'tools.html',
  'Free council energy tools: estate analyser, solar and funding',
  'Tools',
  'Everything here is free and runs in your browser. Use the estate analyser, solar calculator and funding tracker on this site, and our three sister sites for single sites, the data itself and healthcare estates.',
  'Free tools for councils: half-hourly estate analyser, solar calculator, funding tracker, and sister sites UK Solar Calculator, Half Hourly Insights and Hospital Energy Insights.',
  f'''
<p class="answer">City Energy Partnerships has three free tools for councils: an estate analyser that ranks every metered building from its half-hourly data, a solar calculator, and a monthly funding tracker. The same team runs three sister sites: UK Solar Calculator for quick solar estimates and guides, Half Hourly Insights for help with the data itself, and Hospital Energy Insights for NHS estates. None of them needs an account, and the analysers keep your data on your own computer.</p>

<h2 id="which">Which tool when</h2>
<div class="table-wrap"><table><thead><tr><th>You want to</th><th>Use</th></tr></thead><tbody>
<tr><td>Rank every council building and plan a programme</td><td><a href="#analyser">Estate analyser</a></td></tr>
<tr><td>Size and cost solar on a council roof or car park</td><td><a href="#solar">Solar calculator</a></td></tr>
<tr><td>Know what funding is open this month</td><td><a href="#tracker">Funding tracker</a></td></tr>
<tr><td>Get a two-minute solar estimate from a postcode</td><td><a href="#uk-solar-calculator">UK Solar Calculator</a></td></tr>
<tr><td>Get half-hourly data from your supplier, or understand it better</td><td><a href="#half-hourly-insights">Half Hourly Insights</a></td></tr>
<tr><td>Work with the NHS on a shared site, or replace CHP</td><td><a href="#hospital-energy-insights">Hospital Energy Insights</a></td></tr>
</tbody></table></div>

<h2 id="here" class="tools-heading">On this site</h2>
{''.join(ON_SITE)}

<h2 id="sisters" class="tools-heading">Our sister sites</h2>
<p>All three are run by {OPERATOR}, the team behind this site, and use the same methods and assumptions, so results carry across.</p>
{''.join(SISTERS)}
''',
  [('which', 'Which tool when'), ('analyser', 'Estate analyser'), ('solar', 'Solar calculator'), ('tracker', 'Funding tracker'),
   ('uk-solar-calculator', 'UK Solar Calculator'), ('half-hourly-insights', 'Half Hourly Insights'), ('hospital-energy-insights', 'Hospital Energy Insights')],
  [('Are the tools really free?', 'Yes. There is no fee, no account and no limit on buildings, on this site or the sister sites.'),
   ('Who runs the sister sites?', 'The same team, Kinetic Energy Consulting. UK Solar Calculator, Half Hourly Insights and Hospital Energy Insights use the same methods and assumptions as this site.'),
   ('Is my data shared between the sites?', 'No. The analysers run in your web browser and nothing is uploaded, so no data passes between sites or to us.')],
  [('how-it-works.html', 'How the analyser works', 'The method behind the estate analyser.'),
   ('example-council-estate-analysis.html', 'Worked example: a council estate', 'Twelve buildings ranked.'),
   ('faq.html', 'Questions and answers', 'Plain answers for council teams.')],
  'Free tools for council estates (estate analyser, solar calculator, funding tracker) and three sister sites: UK Solar Calculator, Half Hourly Insights and Hospital Energy Insights.',
  crumbs=[HOME, ('Tools', 'tools.html')], section='Tools')]
