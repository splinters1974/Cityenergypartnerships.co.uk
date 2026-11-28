/**
 * Estate programme outline: which group each building lands in.
 * Run with: npm test
 */
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { programmeOutline, nextStep, setNextStepShown, QUICK_WIN_GBP } from '../src/local/programme';
import type { SiteSummary } from '../src/local/localClient';
import type { SolarFit } from '../src/local/solarFit';
import { analyse, office, settings } from './helpers';

/** Just enough of a SiteSummary for the outline. */
function summary(id: string, weekendKw: number, headroomKw: number | null, extra: Partial<SiteSummary['settings']> = {}): SiteSummary {
  const frame = office(364, '2024-01-01', weekendKw);
  const st = settings({ name: id, ...extra });
  return {
    id, settings: st, frame, metrics: analyse(frame, st),
    headroom: headroomKw === null ? null : { firmHeadroomKw: headroomKw } as SiteSummary['headroom'],
  } as SiteSummary;
}

/** One point generating 30% of a 10,000 kWh use. */
const fit = (share: number, kwp = 40): SolarFit => ({
  specificYield: 905, consumption: 10000, days: 364,
  points: [{ kwp, generated: 3000, used: 3000 * share, selfConsumption: share, coverage: 0.3 * share }],
});

const group = (gs: ReturnType<typeof programmeOutline>, key: string) => gs.find((g) => g.key === key)!.entries.map((e) => e.name);

test('waste while shut makes a quick win; a lean building does not', () => {
  const gs = programmeOutline([summary('Wasteful', 20, null), summary('Lean', 2, null)], () => null);
  assert.deepEqual(group(gs, 'quick'), ['Wasteful']);
  const total = gs.find((g) => g.key === 'quick')!.totalGbp!;
  assert.ok(total >= QUICK_WIN_GBP);
});

test('solar first needs a high share used on site at a meaningful size', () => {
  const sites = [summary('Uses it all', 2, null), summary('Exports a lot', 2, null), summary('Too small', 2, null)];
  const fits: Record<string, SolarFit> = { 'Uses it all': fit(0.95), 'Exports a lot': fit(0.6), 'Too small': fit(0.99, 10) };
  const gs = programmeOutline(sites, (s) => fits[s.settings.name]);
  assert.deepEqual(group(gs, 'solar'), ['Uses it all']);
});

test('headroom splits heat pump candidates from capacity checks, and missing capacity is listed', () => {
  const gs = programmeOutline([summary('Roomy', 2, 80), summary('Tight', 2, 5), summary('Unknown', 2, null)], () => null);
  assert.deepEqual(group(gs, 'heat'), ['Roomy']);
  assert.deepEqual(group(gs, 'capacity'), ['Tight']);
  assert.deepEqual(group(gs, 'unknown'), ['Unknown']);
});

test('submeters are left out', () => {
  const gs = programmeOutline([summary('Sub', 20, 80, { role: 'sub' } as Partial<SiteSummary['settings']>)], () => null);
  assert.ok(gs.every((g) => g.entries.length === 0));
});

test('the next step can be hidden for customer editions', () => {
  assert.ok(nextStep()?.includes('estate review'));
  setNextStepShown(false);
  assert.equal(nextStep(), null);
  setNextStepShown(true);
});
