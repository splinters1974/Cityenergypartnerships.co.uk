"""
Funding and frameworks tracker: one page listing what's open, what closed
recently, what's expected and which frameworks councils can buy through, with
an email sign-up for the monthly update.

THE MONTHLY REFRESH EDITS ONLY THIS FILE: update CHECKED and the TRACKER and
FRAMEWORKS lists, adding, moving or removing rows as rounds open and close,
then rewrite the summary paragraph (class="answer") and the first two FAQ
answers so they match the open and closed rows.
Every row needs a public source. Keep Ameresco and Bristol City Leap among the
other names, never singled out, and only from public sources.
"""
from kit import long_date
from pages_council import INDEPENDENT, TOPIC, srcs
from pages_guides import HOME, guide_page

CHECKED = '2026-12-02'

# status: 'open' | 'closed' (closed recently) | 'expected' (announced or likely, not yet open) | 'running' (no application route)
# nation: E England, S Scotland, W Wales, UK. Every row: name, nation, who, what, status, when, sources [(title, url)].
TRACKER = [
    dict(name='Wales Funding Programme', nation='W', status='open',
         who='Public bodies in Wales, including councils and schools',
         what='Loans for energy efficiency and decarbonisation projects, run by Salix for the Welsh Government. Bodies without borrowing powers can use the interest-free Invest to Save route.',
         when='Open. To claim funding in 2026/27, Salix asked for applications by 6 November 2026. Later applications may get a revised interest rate',
         sources=[('Salix Finance: Wales Funding Programme', 'https://www.salixfinance.co.uk/loans/welsh-loans')]),
    dict(name='Scotland Recycling Fund', nation='S', status='open',
         who='Scottish public bodies, including councils',
         what='A ring-fenced energy efficiency fund held by the public body, with Scottish Government capital through Salix matched by the body itself.',
         when='Open for 2026/27 loan applications',
         sources=[('Salix Finance: Scotland Recycling Fund', 'https://www.salixfinance.co.uk/scotland-recycling-fund')]),
    dict(name='National Wealth Fund lending', nation='UK', status='open',
         who='Local authorities across the UK',
         what='£4 billion of lending capacity for complex, strategically important projects, with advisory support.',
         when='No fixed rounds',
         sources=[('National Wealth Fund: Regional Project Accelerator for local government',
                   'https://www.nationalwealthfund.org.uk/news/national-wealth-fund-launches-new-regional-project-accelerator-local-government')]),
    dict(name='Heat Network Efficiency Scheme, Round 14', nation='E', status='open',
         who='Public, private and third sector owners and operators of existing heat networks in England and Wales',
         what='Grants to improve existing district and communal heating that is performing poorly. Part of a £107 million programme running to 2029/30. Round 13 closed on 9 October 2026.',
         when='Open. Request an expression of interest by 22 January 2027 to get the application form',
         sources=[('GOV.UK: Heat Network Efficiency Scheme', 'https://www.gov.uk/government/publications/heat-network-efficiency-scheme-hnes'),
                  ('GOV.UK: Heat Network Efficiency Scheme overview', 'https://www.gov.uk/government/publications/heat-network-efficiency-scheme-hnes/heat-network-efficiency-scheme-hnes-overview')]),
    dict(name='GBE Partnerships Grant', nation='E', status='closed',
         who='English councils working with a community energy group',
         what='Up to £40,000 for partnership forming and feasibility, or up to £100,000 for development. Up to £5 million over 2026 to 2027.',
         when='Closed 12 November 2026. No next round announced',
         sources=[('Great British Energy: GBE Partnerships Grant', 'https://www.gbe.gov.uk/funding/gbe-partnerships-grant')]),
    dict(name='GBE Community Fund', nation='UK', status='closed',
         who='Community energy organisations in England, Wales and Northern Ireland',
         what='£20 million of staged grants for community-owned clean energy. Worth knowing for councils partnering with local groups.',
         when='Closed 12 November 2026',
         sources=[('South West Net Zero Hub: community energy funding', 'https://www.swnetzerohub.org.uk/what-we-do/community-energy/community-energy-fund/')]),
    dict(name='Green Heat Network Fund, Round 12', nation='E', status='closed',
         who='Public, private and third sector organisations in England',
         what='Capital grants for new low carbon heat networks and for retrofitting and expanding existing ones.',
         when='Closed 25 September 2026. Funding can be drawn down until 2029/30',
         sources=[('GOV.UK: Green Heat Network Fund, guidance on how to apply',
                   'https://www.gov.uk/government/publications/green-heat-network-fund-ghnf-guidance-on-how-to-apply')]),
    dict(name='Decarbonisation Project Design and Development Grant', nation='W', status='closed',
         who='Welsh public bodies that report under Public Sector Net Zero Reporting, including councils',
         what='Half of design and development costs (designs, surveys, planning, procurement support) for building decarbonisation projects, up to £50,000 per application.',
         when='This round ran from 1 to 25 September 2026. Check the source for the next round',
         sources=[('Welsh Government: Decarbonisation Project Design and Development Grant guidance',
                   'https://www.gov.wales/decarbonisation-project-design-and-development-grant-guidance')]),
    dict(name="Scotland's Public Sector Clean Heat Development Fund", nation='S', status='closed',
         who='Scottish public bodies, including councils',
         what='Up to £30,000 for feasibility work on connecting public buildings to heat networks in designated zones, or on clean heat for off-gas-grid buildings.',
         when='Closed 9 September 2026. About £246,000 was awarded to 10 projects on 25 November 2026',
         sources=[('Scottish Government: Public Sector Clean Heat Development Fund',
                   'https://www.gov.scot/publications/public-sector-clean-heat-development-fund/'),
                  ('Scottish Government: Improving public buildings across Scotland (November 2026)',
                   'https://www.gov.scot/news/improving-public-buildings-across-scotland/')]),
    dict(name="Scotland's Heat Network Fund, optimisation studies", nation='S', status='closed',
         who='Owners of existing heat networks in Scotland',
         what='Grants for studies into improving how existing heat networks perform.',
         when='Closed 7 October 2026',
         sources=[("Scottish Government: Scotland's Heat Network Fund optimisation study grants",
                   'https://www.gov.scot/publications/scotlands-heat-network-fund-optimisation-study-grant-funding/')]),
    dict(name='Local Power Plan, further rounds', nation='UK', status='expected',
         who='Councils and community energy groups',
         what='The September 2026 funds were the first £30 million of up to £1 billion from Great British Energy, through grants, loans and investment.',
         when='No dates published yet',
         sources=[('GOV.UK: Welsh communities given support to build local energy projects (September 2026)',
                   'https://www.gov.uk/government/news/welsh-communities-given-support-to-build-local-energy-projects-to-tackle-climate-change')]),
    dict(name='Green Heat Network Fund, Round 13', nation='E', status='expected',
         who='Public, private and third sector organisations in England',
         what='Government has committed £195 million a year for the Green Heat Network Fund to 2029/30.',
         when='No official date published yet',
         sources=[('GOV.UK: Heat network upgrades to lower bills for families and businesses (May 2026)',
                   'https://www.gov.uk/government/news/heat-network-upgrades-to-lower-bills-for-families-and-businesses')]),
    dict(name="Scotland's Public Sector Heat Decarbonisation Fund", nation='S', status='running',
         who='Scottish public bodies, including councils',
         what='Capital grants for heat decarbonisation in public buildings. More than £15 million was shared by 17 organisations in November 2026, including Aberdeen City, City of Edinburgh, Fife, Glasgow City, Midlothian, Moray and Shetland Islands councils.',
         when='Awards made 25 November 2026. No new round announced',
         sources=[('Scottish Government: Improving public buildings across Scotland (November 2026)',
                   'https://www.gov.scot/news/improving-public-buildings-across-scotland/')]),
    dict(name='Warm Homes: Social Housing Fund', nation='E', status='running',
         who='Councils and housing associations with social homes',
         what='Wave 3 (£1.29 billion) is closed to applications and being delivered until September 2028. No Wave 4 has been announced.',
         when='Delivery only',
         sources=[('GOV.UK: Warm Homes: Social Housing Fund Wave 3', 'https://gov.uk/government/publications/warm-homes-social-housing-fund-wave-3')]),
    dict(name='Public Sector Decarbonisation Scheme', nation='E', status='running',
         who='Public bodies already awarded funding',
         what='No new funding beyond projects already awarded. Phase 4 projects run until 31 March 2028.',
         when='Delivery only',
         sources=[('Salix Finance: Public Sector Decarbonisation Scheme update', 'https://www.salixfinance.co.uk/news/public-sector-decarbonisation-scheme')]),
    dict(name='Great British Energy Solar Partnership', nation='E', status='running',
         who='Schools, colleges and NHS sites chosen by government',
         what='Up to £255 million for rooftop solar and batteries. A further 100 schools and colleges were added in July 2026, with 150 more in a private sector pilot. There is no application route.',
         when='Selected sites only',
         sources=[('GOV.UK: Hundreds more schools to save on bills as government solar drive slashes millions off energy costs (July 2026)',
                   'https://www.gov.uk/government/news/hundreds-more-schools-to-save-on-bills-as-government-solar-drive-slashes-millions-off-energy-costs')]),
]

FRAMEWORKS = [
    dict(name='RE:FIT 5', nation='UK',
         what='The national energy performance contracting framework, run by the Greater London Authority, for 2026 to 2030, with providers appointed in July 2026. A single lot: providers develop costed proposals for a client\'s buildings and deliver them with energy performance guarantees. Providers include Ameresco and SSE Energy Solutions. Local Partnerships supports councils outside London.',
         sources=[('Find a Tender: RE:FIT 5 National Carbon and Energy Performance Contracting Framework', 'https://www.find-tender.service.gov.uk/Procurement/ocds-h6vhtk-04e753'),
                  ('Ameresco: secures position on RE:FIT 5 framework', 'https://www.ameresco.com/ameresco-secures-position-on-refit-5-framework-uk/'),
                  ('SSE Energy Solutions: RE:FIT 5', 'https://www.sseenergysolutions.co.uk/re-fit-5-turning-public-sector-decarbonisation-into-action')]),
    dict(name="Scotland's Public Sector Heat Decarbonisation (SPSHD) Framework", nation='S',
         what='The Scottish Government\'s Non-Domestic Energy Efficiency (NDEE) framework expired on 31 March 2024 and is being procured again. The new SPSHD Framework is in the early stages of procurement, with award expected in early 2027. A Project Support Unit, to help public bodies run energy efficiency, renewables and heat retrofit projects, sits alongside it for February 2026 to February 2029.',
         sources=[('Scottish Government: Non-domestic energy efficiency framework, buyer\'s guide',
                   'https://www.gov.scot/publications/non-domestic-energy-efficiency-procurement-framework-buyers-guide/'),
                  ('Scottish Government: Public sector heat decarbonisation framework 2026 to 2029, buyer\'s guide',
                   'https://www.gov.scot/publications/procurement-scotlands-public-sector-heat-decarbonisation-framework-2026-to-2029-buyers-guide/pages/framework-overview/')]),
    dict(name='NEPO233 Retrofit and Energy Efficiency Works', nation='E',
         what='A retrofit framework being set up by the North East Procurement Organisation. Market engagement started in July 2026. No tender had been published when we last checked.',
         sources=[('Find a Tender: NEPO233 Retrofit and Energy Efficiency Works', 'https://www.find-tender.service.gov.uk/procurement/ocds-h6vhtk-06adac')]),
]

NATION = {'E': 'England', 'S': 'Scotland', 'W': 'Wales', 'UK': 'UK-wide'}
GROUPS = [('open', 'Open now', 'You can apply today.'),
          ('closed', 'Closed recently', 'Worth knowing what the last round looked like, because the next one is often similar.'),
          ('expected', 'Expected', 'Announced or committed, with no application window yet.'),
          ('running', 'Running, but not open to new applications', 'Being delivered, or for sites chosen by government.')]


def _all_sources():
    seen, out = set(), []
    for row in TRACKER + FRAMEWORKS:
        for s in row['sources']:
            if s[1] not in seen:
                seen.add(s[1])
                out.append(s)
    return out


SOURCES = _all_sources()


def _ref(row):
    nums = [SOURCES.index(next(s for s in SOURCES if s[1] == u)) + 1 for _, u in row['sources']]
    return f'<sup><a href="#sources">{",".join(map(str, nums))}</a></sup>'


def _table(status):
    rows = [r for r in TRACKER if r['status'] == status]
    if not rows:
        return '<p>Nothing at the moment.</p>'
    body = ''.join(
        f'<tr><td><strong>{r["name"]}</strong>{_ref(r)}</td><td>{NATION[r["nation"]]}</td><td>{r["who"]}</td>'
        f'<td>{r["what"]}</td><td>{r["when"]}</td></tr>' for r in rows)
    return ('<div class="table-wrap"><table class="tracker"><thead><tr><th>Scheme</th><th>Where</th><th>Who for</th>'
            f'<th>What it pays for</th><th>Dates</th></tr></thead><tbody>{body}</tbody></table></div>')


def _frameworks():
    return '<ul>' + ''.join(f'<li><strong>{f["name"]}</strong> ({NATION[f["nation"]]}).{_ref(f)} {f["what"]}</li>' for f in FRAMEWORKS) + '</ul>'


def signup(where):
    """The monthly update sign-up, posted to Netlify Forms as 'updates'. `where` records which page it was on."""
    return f'''
<section class="signup" aria-labelledby="signup-{where}">
<h2 id="signup-{where}">Get the monthly update</h2>
<p>One short email a month: what's opened, what's closing and what's changed for council decarbonisation funding. No sales emails. Unsubscribe any time by replying.</p>
<form class="form signup-form" name="updates" method="POST" action="funding-tracker.html" data-netlify="true" netlify-honeypot="_gotcha">
  <input type="hidden" name="form-name" value="updates">
  <input type="hidden" name="page" value="{where}">
  <p class="hp"><label>Leave this empty <input name="_gotcha" tabindex="-1" autocomplete="off"></label></p>
  <div class="form-row">
    <div><label for="u-email-{where}">Work email <span class="req">*</span></label><input id="u-email-{where}" name="email" type="email" required autocomplete="email"></div>
    <div><label for="u-org-{where}">Council or organisation</label><input id="u-org-{where}" name="organisation" autocomplete="organization"></div>
  </div>
  <label class="check"><input type="checkbox" name="consent" value="yes" required> Email me the monthly funding update. I can stop it at any time. See the <a href="privacy.html#updates">privacy notice</a>.</label>
  <p class="form-error" role="alert" hidden></p>
  <p class="form-done" role="status" hidden>Thanks, you're signed up. The next update goes out at the start of the month.</p>
  <div><button class="btn btn-gold" type="submit">Sign up</button></div>
</form>
</section>
<script>
document.querySelectorAll('form.signup-form').forEach((form) => form.addEventListener('submit', async (e) => {{
  e.preventDefault();
  const btn = form.querySelector('button[type=submit]'), err = form.querySelector('.form-error'), done = form.querySelector('.form-done');
  btn.disabled = true; err.hidden = true;
  try {{
    const res = await fetch('/', {{ method: 'POST', headers: {{ 'Content-Type': 'application/x-www-form-urlencoded' }}, body: new URLSearchParams(new FormData(form)).toString() }});
    if (res.ok) {{ if (window.siteAnalytics) window.siteAnalytics.track('sign_up', {{ form_id: 'funding_updates' }}); form.querySelectorAll('input:not([type=hidden]), button').forEach((el) => {{ el.disabled = true; }}); done.hidden = false; return; }}
    err.textContent = 'Something went wrong. Please try again.';
  }} catch {{
    err.textContent = 'We could not sign you up. Please check your connection and try again.';
  }}
  err.hidden = false; btn.disabled = false;
}}));
</script>'''


PAGES = []
PAGES.append(guide_page(
  'funding-tracker.html',
  'Council decarbonisation funding tracker: what\'s open now',
  'Funding and frameworks tracker',
  f"What's open, what's just closed and what's coming for council building decarbonisation across England, Scotland and Wales. Checked {long_date(CHECKED)} and refreshed every month.",
  'Which decarbonisation grants, loans and frameworks councils can use now: open, recently closed and expected rounds in England, Scotland and Wales, checked monthly.',
  f'''
<p class="answer">As of {long_date(CHECKED)}, the open money for council buildings is mostly loans: the Wales Funding Programme, the Scotland Recycling Fund and National Wealth Fund lending. The one open grant round is Heat Network Efficiency Scheme Round 14, for existing heat networks in England and Wales, with expressions of interest due by 22 January 2027. The autumn rounds (the GBE Partnerships Grant, the Green Heat Network Fund, the Welsh development grant and the Scottish clean heat funds) have closed, and Scotland announced its latest heat decarbonisation awards in November. Use the gap to rank buildings and get feasibility done, so you're ready when windows reopen.</p>
{INDEPENDENT}
<p class="help">Last checked {long_date(CHECKED)}. Windows open and close at short notice, so always check the source before you rely on a date.</p>

<h2 id="open">Open now</h2>
{_table('open')}

<h2 id="closed">Closed recently</h2>
<p>Worth knowing what the last round looked like, because the next one is often similar.</p>
{_table('closed')}

<h2 id="expected">Expected</h2>
<p>Announced or committed, with no application window yet.</p>
{_table('expected')}

<h2 id="running">Running, but not open to new applications</h2>
{_table('running')}

<h2 id="frameworks">Frameworks councils can buy through</h2>
<p>A framework is a pre-procured route to suppliers, so you can call off work without running a full tender. See <a href="delivery-models.html">delivery models compared</a> for how they fit with partnerships and single projects.</p>
{_frameworks()}

<h2 id="ready">How to be ready for the next window</h2>
<ol>
<li><strong>Rank the estate now.</strong> Load every metered building into the <a href="analyser/">analyser</a> and pick the ones you'd put forward. See a <a href="example-council-estate-analysis.html">whole estate worked through</a>.</li>
<li><strong>Get feasibility done before the round.</strong> Short windows reward councils that already have surveys, costs and headroom checks.</li>
<li><strong>Line up match funding.</strong> Most schemes now expect borrowing, savings or partner finance alongside the grant. See <a href="decarbonisation-funding.html">funding routes</a>.</li>
</ol>
{signup('tracker')}
{srcs(SOURCES)}''',
  [('open', 'Open now'), ('closed', 'Closed recently'), ('expected', 'Expected'), ('running', 'Running, but not open'),
   ('frameworks', 'Frameworks'), ('ready', 'Be ready for the next window'), ('signup-tracker', 'Monthly update'), ('sources', 'Sources')],
  [('What decarbonisation funding can councils apply for now?',
    f'As of {long_date(CHECKED)}: in Wales, Wales Funding Programme loans; in Scotland, the Scotland Recycling Fund; across the UK, National Wealth Fund lending; and in England and Wales, Heat Network Efficiency Scheme Round 14 for existing heat networks (expressions of interest by 22 January 2027). The main grant rounds of autumn 2026, including the GBE Partnerships Grant and the Green Heat Network Fund, have closed.'),
   ('When does the next Green Heat Network Fund round open?',
    'No official date had been published when we last checked. Round 12 closed on 25 September 2026, and government has committed £195 million a year for the scheme to 2029/30. The Heat Network Efficiency Scheme, for existing networks, is open now for Round 14.'),
   ('How often is this tracker updated?',
    'Every month. Sign up to the monthly update to get the changes by email.')],
  [('decarbonisation-funding.html', 'Funding routes', 'How grants, borrowing and private finance fit together.'),
   ('scotland-council-decarbonisation.html', 'Scotland', 'LHEES, climate duties and Scottish funding.'),
   ('wales-council-decarbonisation.html', 'Wales', 'The 2030 public sector ambition and Welsh funding.')],
  "What's open, recently closed and expected in council decarbonisation funding and frameworks across England, Scotland and Wales, checked monthly.",
  crumbs=[HOME, TOPIC, ('Funding tracker', 'funding-tracker.html')], section='Guides'))
