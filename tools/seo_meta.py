"""
Search titles and descriptions, kept to what results pages show: titles up to
about 60 characters, descriptions 120 to 160. They override what the page
modules set, so the wording on the page itself can run longer.
Check with: python3 tools/build_pages.py (it warns about any page outside the limits).
"""
from kit import CANONICAL_ELSEWHERE

SEO = {
    'tools.html': ('Free council energy tools: estate analyser, solar and funding',
        'Free tools for councils: half-hourly estate analyser, solar calculator and funding tracker, plus sister sites for solar estimates, HH data and NHS estates.'),
    'index.html': ('City Energy Partnerships: council estate energy tools',
                  'Free tools for UK councils: analyse half-hourly data for every building, rank schools, leisure centres and offices, and plan decarbonisation.'),
    'council-estate-decarbonisation.html': ('Decarbonising a council estate: where to start',
                                           'The council estate decarbonisation challenge: buildings, heat, grid capacity, funding after PSDS, and why one programme beats 200 projects.'),
    'energy-partnerships.html': ('Long-term energy partnerships for councils',
                                'How strategic energy partnerships between councils and private partners work: scope, finance, governance, benefits and the risks to manage.'),
    'delivery-models.html': ('Council decarbonisation delivery models compared',
                            'Single projects, frameworks, energy performance contracts and RE:FIT, PPAs and long-term partnerships compared for council estates.'),
    'decarbonisation-funding.html': ('Council decarbonisation funding after PSDS',
                                    'Funding for council buildings in 2026: PSDS status, Great British Energy and the Local Power Plan, National Wealth Fund lending and PPAs.'),
    'council-net-zero-targets.html': ('Council net zero targets and climate plans',
                                     'Council climate emergency declarations and own-estate net zero targets: what they cover, and how half-hourly data turns a target into a plan.'),
    'heat-networks.html': ('Heat network zoning: what it means for councils',
                          'Heat network zoning in England explained for councils: what zones are, which buildings may have to connect, and how to prepare your estate.'),
    'solar-on-council-buildings.html': ('Solar on council buildings: which suit it',
                                       'Which council buildings suit solar PV, how to size it from half-hourly data, funding and PPAs, and the common pitfalls on public buildings.'),
    'building-types.html': ('Council building types: how each one uses energy',
        'How schools, leisure centres, offices, libraries, depots, street lighting and housing use and waste energy, compared, with where to start.'),
    'schools.html': ('School energy use: what HH data shows',
                    'Energy in council-maintained schools: out-of-hours and holiday use, heating controls, sizing solar for term time, and working with academies.'),
    'leisure-centres.html': ('Leisure centre and pool energy: where it goes',
                            'Energy in council leisure centres and swimming pools: pool plant base load, covers, heat recovery, solar, operator contracts and funding.'),
    'civic-offices.html': ('Civic office and town hall energy after hybrid working',
        'Cutting energy in council civic offices and town halls: hybrid working, server rooms, which office to keep, heat pumps in listed buildings and solar.'),
    'libraries-and-community-buildings.html': ('Libraries and community buildings: decarbonising small sites',
        'Energy in council libraries, community centres and halls: controls that follow bookings, asset transfers, and how councils packaged small sites.'),
    'depots-and-fleet.html': ('Council depots and electric fleets: getting the power right',
        'Council depots and electric fleets: HGV phase-out dates, sizing overnight charging, supply upgrades, managed charging, solar, batteries and funding.'),
    'street-lighting.html': ('Council street lighting: LED, dimming and unmetered supplies',
        'Council street lighting energy: its share of emissions, LED results, dimming and part-night lighting, central management and the unmetered inventory.'),
    'council-housing.html': ('Council housing retrofit and the wider estate',
                            'How council housing retrofit links with corporate estate decarbonisation through heat networks, communal supplies, solar and shared procurement.'),
    'example-leisure-centre-analysis.html': ('Worked example: a council leisure centre',
                                            'A year of half-hourly data from a made-up council leisure centre: base load, a plant fault, peaks against capacity, heat pump headroom and solar.'),
    'funding-tracker.html': ("Council decarbonisation funding tracker: what's open now",
                             'Which decarbonisation grants, loans and frameworks UK councils can use now, with recently closed and expected rounds. Checked monthly.'),
    'scotland-council-decarbonisation.html': ('Council decarbonisation in Scotland: LHEES, duties and funding',
                                              'What Scottish councils need to know: LHEES, climate duties reporting, the 2038 clean heat proposal, heat network zones and Scottish funding.'),
    'wales-council-decarbonisation.html': ('Council decarbonisation in Wales: 2030 ambition and funding',
                                           'What Welsh councils need to know: the 2030 public sector ambition, Audit Wales findings, the Wales Funding Programme, Ymestyn and support.'),
    'example-council-estate-analysis.html': ('Worked example: a council estate analysed',
                                            'Twelve made-up council buildings analysed from half-hourly data: ranking, quick wins, solar candidates and heat pump headroom.'),
    'base-load.html': ('Base load in council buildings: what never stops',
                      'What makes up base load in council buildings, how to measure it from half-hourly data, and safe ways to cut it in pools, offices and schools.'),
    'out-of-hours-electricity.html': ('Out-of-hours electricity in council buildings',
                                     'How much electricity council offices, schools, libraries and depots use while closed, how to measure it from half-hourly data and cut it.'),
    'supply-capacity.html': ('Supply capacity and kVA headroom for heat pumps',
                            'Agreed supply capacity, kVA and power factor explained, and how to check headroom for heat pumps and EV charging from half-hourly data.'),
    'reading-a-heatmap.html': ('How to read an electricity heatmap',
                              'Every half hour of a year on one chart: how to read an electricity heatmap for a council building, and the patterns that point to waste.'),
    'proving-savings.html': ('Proving energy savings with half-hourly data',
                            'How councils can prove an energy saving worked: fair before and after comparisons, weather, opening hours and measurement and verification.'),
    'get-your-data.html': ('How councils get half-hourly electricity data',
                          'Where councils find half-hourly electricity data: suppliers, energy bureaux, monitoring systems and operators, what to ask for and file formats.'),
    'glossary.html': ('Glossary of council energy and HH data terms',
                     'Plain-English definitions of kW, kVA, base load, MPAN, half-hourly settlement, PSDS, RE:FIT, PPAs, heat network zones and more.'),
    'guides.html': ('Guides for councils: estate energy and net zero',
                   'Guides for council energy, property and climate teams: estate decarbonisation, funding, partnerships, heat networks, solar and half-hourly data.'),
    'how-it-works.html': ('How the council estate energy analyser works',
                         'How the free estate analyser reads half-hourly files, ranks buildings, measures base load and out-of-hours use, checks headroom and sizes solar.'),
    'faq.html': ('Council decarbonisation questions and answers',
                'Plain answers for council teams on where to start, half-hourly data, building types, heat pumps, solar, funding after PSDS, partnerships, Scotland and Wales.'),
    'solar.html': ('Council solar sizing from half-hourly data',
                  'How much solar would a council building use? Measure it from half-hourly data, building by building, then size and cost it in the calculator.'),
    'solar-payback.html': ('Solar payback on council buildings',
                          'What sets solar payback on council buildings: share used on site, unit price, mounting, roof condition and funding, and how to shorten it.'),
    'solar-planning-and-grid.html': ('Council solar: planning and grid connection',
                                    'Planning and grid connection for solar on council buildings: G99, export limits, permitted development, listed buildings, schools and timelines.'),
    'paying-for-solar.html': ('Paying for solar on council buildings',
                             'How councils pay for solar: capital and borrowing, Great British Energy grants, National Wealth Fund lending, PPAs and business rates.'),
    'sample-report.html': ('Sample council estate energy report',
                          'What the analyser’s downloadable report looks like for a council building: headline figures, charts, findings and next steps, from made-up data.'),
}


def apply(pages):
    for p in pages:
        if p.file in SEO:
            p.title, p.description = SEO[p.file]
    for p in pages:
        if p.noindex or p.file in CANONICAL_ELSEWHERE:
            continue
        if len(p.title) > 62 or not 110 <= len(p.description) <= 160:
            print(f'  check search snippet: {p.file} (title {len(p.title)}, description {len(p.description)})')
