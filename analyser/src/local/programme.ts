/**
 * Estate programme outline: sorts the buildings loaded into the groups a
 * council would use to plan a decarbonisation programme, from the measured
 * half-hourly electricity data only.
 *
 *  - quick wins: energy used when the building should be shut, above the
 *    base load reference, worth at least QUICK_WIN_GBP a year and at least
 *    QUICK_WIN_SHARE of the building's annual energy cost
 *  - solar first: the building would use at least SOLAR_SHARE of a system
 *    sized to generate SOLAR_SIZE_RATIO of its annual use, and that system is
 *    at least SOLAR_MIN_KWP (roof space is not checked)
 *  - heat pump candidates: firm headroom on the agreed supply capacity of at
 *    least max(HP_MIN_KW, HP_SHARE of the highest half hour)
 *  - check capacity first: headroom entered but below that
 *  - capacity not entered: no agreed supply capacity yet, so headroom unknown
 *
 * A building can sit in more than one group. Figures are indicative: they
 * are associated energy costs and estimated solar savings at the rates
 * entered, not guaranteed savings, and heat pump readiness here is
 * electrical only (heat demand needs gas data, which the analyser does not
 * read). Thresholds are deliberately simple so they can be explained in one
 * line on the report.
 */
import type { SiteSummary } from './localClient';
import { solarFit, type SolarFit } from './solarFit';

export const QUICK_WIN_GBP = 1000;
export const QUICK_WIN_SHARE = 0.1;
export const SOLAR_SHARE = 0.9;
/** The solarFit size step that generates 15% of the building's annual use. */
export const SOLAR_SIZE_RATIO = 0.15;
export const SOLAR_MIN_KWP = 20;
export const HP_MIN_KW = 30;
export const HP_SHARE = 0.25;
/** A typical UK yield (kWh per kWp a year) for a first look; the Solar tab uses the postcode. */
export const OUTLINE_YIELD = 905;

export type GroupKey = 'quick' | 'solar' | 'heat' | 'capacity' | 'unknown';

export interface OutlineEntry {
  id: string;
  name: string;
  /** One short figure for the group, already formatted. */
  figure: string;
  /** For sorting within the group: bigger first. */
  value: number;
}

export interface OutlineGroup {
  key: GroupKey;
  title: string;
  rule: string;
  funding: string;
  delivery: string;
  entries: OutlineEntry[];
  /** Sum of the £ figures where the group has them, else null. */
  totalGbp: number | null;
}

export const GROUP_TEXT: Record<GroupKey, Omit<OutlineGroup, 'key' | 'entries' | 'totalGbp'>> = {
  quick: {
    title: 'Quick wins: controls and schedules',
    rule: `Energy used while shut, above the base load reference: £${QUICK_WIN_GBP.toLocaleString('en-GB')} or more a year and at least ${Math.round(QUICK_WIN_SHARE * 100)}% of the building's energy cost.`,
    funding: 'Revenue budget or invest-to-save; often pays back within a year or two.',
    delivery: 'Controls or BMS contractor, or bundled into an energy performance contract.',
  },
  solar: {
    title: 'Solar first',
    rule: `Would use at least ${Math.round(SOLAR_SHARE * 100)}% of a system generating ${Math.round(SOLAR_SIZE_RATIO * 100)}% of its annual use, of ${SOLAR_MIN_KWP} kWp or more. Roof space not checked.`,
    funding: 'Prudential borrowing repaid from savings, a power purchase agreement, or a grant round when open.',
    delivery: 'Framework call-off or PPA; bundle roofs into one procurement.',
  },
  heat: {
    title: 'Heat pump candidates on today\'s supply',
    rule: `Firm headroom of at least ${HP_MIN_KW} kW and a quarter of the highest half hour. Electrical check only.`,
    funding: 'Capital programme, borrowing or grant; strongest when fabric and controls come first.',
    delivery: 'Energy performance contract, framework or long-term partnership.',
  },
  capacity: {
    title: 'Check capacity before electrifying',
    rule: 'Headroom on the agreed supply capacity is below that level.',
    funding: 'Budget for connection upgrades or batteries alongside the heat project.',
    delivery: 'Start the network operator application early; plan as a later phase.',
  },
  unknown: {
    title: 'Capacity not entered yet',
    rule: 'No agreed supply capacity entered, so headroom is unknown.',
    funding: '-',
    delivery: 'Add the agreed capacity (kVA) from the bill or supply contract to place these buildings.',
  },
};

const gbp = (v: number) => `£${Math.round(v).toLocaleString('en-GB')}`;

/** The size generating SOLAR_SIZE_RATIO of annual use, if the building would use at least SOLAR_SHARE of it; else null. */
export function solarReadySize(fit: SolarFit | null): { kwp: number; usedKwh: number } | null {
  if (!fit || !fit.points.length) return null;
  // solarFit's points run 5%, 10%, 15%, 20%, 30%... of annual use; take the 15% step (or the nearest below).
  const target = fit.consumption * SOLAR_SIZE_RATIO;
  const p = [...fit.points].reverse().find((x) => x.generated <= target * 1.05) ?? fit.points[0];
  if (p.selfConsumption < SOLAR_SHARE || p.kwp < SOLAR_MIN_KWP) return null;
  return { kwp: p.kwp, usedKwh: p.used };
}

export function programmeOutline(sites: SiteSummary[], fitFor: (s: SiteSummary) => SolarFit | null = (s) => solarFit(s.frame, OUTLINE_YIELD)): OutlineGroup[] {
  const groups: Record<GroupKey, OutlineEntry[]> = { quick: [], solar: [], heat: [], capacity: [], unknown: [] };
  const money: Record<GroupKey, number | null> = { quick: 0, solar: 0, heat: null, capacity: null, unknown: null };

  for (const s of sites) {
    if (s.settings.role === 'sub') continue;
    const m = s.metrics;
    const name = s.settings.name;

    const excess = m.excess?.annual?.cost ?? null;
    const annualCost = m.annual?.cost ?? 0;
    if (m.hasClosed && excess !== null && excess >= QUICK_WIN_GBP && annualCost > 0 && excess / annualCost >= QUICK_WIN_SHARE) {
      groups.quick.push({ id: s.id, name, figure: `${gbp(excess)} a year while shut`, value: excess });
      money.quick! += excess;
    }

    const fit = fitFor(s);
    const solar = solarReadySize(fit);
    if (solar && fit) {
      // Scale the period's solar use to a year, the same way the site's own figures are annualised.
      const scale = m.annual && fit.consumption > 0 ? m.annual.kwh / fit.consumption : 365 / Math.max(1, fit.days);
      const saving = solar.usedKwh * scale * (m.rate.flatP / 100);
      groups.solar.push({ id: s.id, name, figure: `${solar.kwp} kWp, about ${gbp(saving)} a year`, value: saving });
      money.solar! += saving;
    }

    if (!s.headroom) {
      groups.unknown.push({ id: s.id, name, figure: 'enter agreed kVA', value: m.peak.kw });
    } else {
      const firm = s.headroom.firmHeadroomKw;
      const needed = Math.max(HP_MIN_KW, HP_SHARE * m.peak.kw);
      if (firm >= needed) groups.heat.push({ id: s.id, name, figure: `${Math.round(firm)} kW firm headroom`, value: firm });
      else groups.capacity.push({ id: s.id, name, figure: `${Math.round(firm)} kW firm headroom`, value: -firm });
    }
  }

  return (Object.keys(groups) as GroupKey[]).map((key) => ({
    key, ...GROUP_TEXT[key],
    entries: groups[key].sort((a, b) => b.value - a.value),
    totalGbp: money[key],
  }));
}

export const NEXT_STEP = 'Want help turning this into a programme? Book a free 30-minute estate review: cityenergypartnerships.co.uk/contact';

/** Hidden in customer editions, which consultants hand to their own clients. */
let nextStepShown = true;
export const setNextStepShown = (on: boolean) => { nextStepShown = on; };
export const nextStep = (): string | null => (nextStepShown ? NEXT_STEP : null);
