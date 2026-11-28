import { useMemo } from 'react';
import type { SiteSummary } from '../local/localClient';
import { programmeOutline } from '../local/programme';

const gbp = (v: number) => `£${Math.round(v).toLocaleString('en-GB')}`;

/**
 * The estate programme outline on screen: the same groups as the PDF, with a
 * link to each building and the next step. Not shown in customer editions.
 */
export default function ProgrammeOutline({ sites, openSite }: { sites: SiteSummary[]; openSite: (id: string) => void }) {
  const groups = useMemo(() => programmeOutline(sites), [sites]);
  return (
    <section className="bg-white rounded-xl border border-slate-300 px-6 py-5 space-y-4" aria-labelledby="programme-h">
      <div>
        <h2 id="programme-h" className="text-lg font-bold text-slate-900">Programme outline</h2>
        <p className="text-sm text-slate-600">Your buildings grouped the way a decarbonisation programme is usually planned. A building can appear in more than one group. It's also in the portfolio PDF.</p>
      </div>
      <div className="grid gap-3 md:grid-cols-2">
        {groups.filter((g) => g.key !== 'unknown' || g.entries.length).map((g) => (
          <div key={g.key} className="rounded-lg border border-slate-200 px-4 py-3">
            <div className="flex items-baseline justify-between gap-3">
              <h3 className="text-sm font-bold text-slate-800">{g.title}</h3>
              <span className="text-xs font-semibold text-slate-500 whitespace-nowrap">
                {g.entries.length} building{g.entries.length === 1 ? '' : 's'}{g.totalGbp !== null && g.entries.length ? ` · ${gbp(g.totalGbp)} a year` : ''}
              </span>
            </div>
            <p className="text-xs text-slate-500 mt-0.5">{g.rule}</p>
            {g.entries.length ? (
              <ul className="mt-2 space-y-0.5">
                {g.entries.slice(0, 8).map((e) => (
                  <li key={e.id} className="text-sm flex justify-between gap-3">
                    <button onClick={() => openSite(e.id)} className="text-left text-[var(--brand)] hover:underline">{e.name}</button>
                    <span className="text-slate-600 text-right">{e.figure}</span>
                  </li>
                ))}
                {g.entries.length > 8 && <li className="text-xs text-slate-500">and {g.entries.length - 8} more in the PDF</li>}
              </ul>
            ) : <p className="text-sm text-slate-500 mt-2">None in this estate.</p>}
            {g.key !== 'unknown' && <p className="text-xs text-slate-500 mt-2"><strong>Funding:</strong> {g.funding} <strong>Delivery:</strong> {g.delivery}</p>}
          </div>
        ))}
      </div>
      <p className="text-xs text-slate-500">Indicative only: associated energy costs and estimated solar savings at the rates entered, not guaranteed savings. Heat pump readiness is an electrical check against agreed supply capacity; heat demand needs gas data.</p>
      <div className="rounded-lg bg-[var(--brand-tint)] px-4 py-3 flex flex-wrap items-center gap-3">
        <p className="flex-1 min-w-56 text-sm text-slate-800"><strong>Want help turning this into a programme?</strong> Book a free 30-minute estate review with our team.</p>
        <a href="../contact.html" target="_top" className="text-sm font-semibold rounded-lg px-4 py-2 bg-[var(--brand)] hover:bg-[var(--brand-dark)] text-white">Book an estate review</a>
      </div>
    </section>
  );
}
