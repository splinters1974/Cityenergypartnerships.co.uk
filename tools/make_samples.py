"""
Makes the made-up sample files in site/samples/. Seeded, so the files (and
the figures quoted from them in the worked examples) are reproducible.

    python3 tools/make_samples.py
"""
import datetime as dt
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'site' / 'samples'
BH = {'2024-05-06', '2024-05-27', '2024-08-26', '2024-12-25', '2024-12-26', '2025-01-01'}


def days(start, n):
    d = dt.date.fromisoformat(start)
    return [d + dt.timedelta(k) for k in range(n)]


def season(d):  # winter higher
    return 1 + 0.18 * math.cos((d.timetuple().tm_yday - 15) / 365 * 2 * math.pi)


def write(name, rows):
    with open(OUT / f'{name}.csv', 'w') as f:
        f.write('Date,' + ','.join(f'HH{i:02d}' for i in range(1, 49)) + '\n')
        for d, v in rows:
            f.write(d.isoformat() + ',' + ','.join(f'{x:.2f}' for x in v) + '\n')


def profile(d, base, peak, start, end, open_day, r):
    v = []
    for s in range(48):
        h = s / 2
        kw = (peak if open_day and start <= h < end else base) * season(d)
        if open_day and (start - 1 <= h < start or end <= h < end + 1):
            kw = (base + peak) / 2 * season(d)
        v.append(max(0, kw * (1 + r.gauss(0, 0.06))) * 0.5)
    return v


def office():
    """A small office, mostly weekdays 07:30-18:30, in about half the Saturdays."""
    r = random.Random(7)
    write('example-office', [(d, profile(d, 3.2, 18, 7.5, 18.5, d.weekday() < 5 or (d.weekday() == 5 and r.random() < .5), r))
                             for d in days('2024-04-01', 365)])


def school():
    """A primary school, 08:00-16:30 in term. Heating plant left on through
    October half term; the hall let on Tuesday and Thursday evenings in term."""
    r = random.Random(11)
    holidays = [('2024-04-01', '2024-04-12'), ('2024-05-27', '2024-05-31'), ('2024-07-22', '2024-09-03'),
                ('2024-10-28', '2024-11-01'), ('2024-12-23', '2025-01-03'), ('2025-02-17', '2025-02-21')]
    half_term = ('2024-10-28', '2024-11-01')

    def within(d, a, b):
        return a <= d.isoformat() <= b

    rows = []
    for d in days('2024-04-01', 365):
        holiday = any(within(d, a, b) for a, b in holidays) or d.isoformat() in BH
        term_day = d.weekday() < 5 and not holiday
        v = profile(d, 2.4, 21, 8, 16.5, term_day, r)
        if within(d, *half_term) and d.weekday() < 5:
            # Plant ran to the term-time schedule with nobody in.
            v = [x + (8 * season(d) * 0.5 if 7 <= s / 2 < 17 else 0) for s, x in enumerate(v)]
        if term_day and d.weekday() in (1, 3):
            # Evening hall let 18:00-21:00: the whole ground floor lit and heated.
            v = [x + (6 * season(d) * 0.5 if 18 <= s / 2 < 21 else 0) for s, x in enumerate(v)]
        rows.append((d, v))
    write('example-school', rows)


def leisure():
    """A made-up council leisure centre: a 25 m pool and learner pool, sports hall, gym and cafe.

    Pool filtration, circulation and the pool hall air handling run around the clock, so
    the base load is high. Open 06:00-22:30 on weekdays and 07:00-20:00 at weekends and on
    bank holidays, busiest on weekday evenings. Gym cooling adds load on summer afternoons,
    with a hot spell in mid-July. From 2 September the pool hall air handling unit stops
    dropping to its night setback after a controls change, and the pool covers stop going
    on at night (the story the worked example finds)."""
    r = random.Random(29)
    fault_from = dt.date(2024, 9, 2)
    rows = []
    for d in days('2024-04-01', 365):
        doy = d.timetuple().tm_yday
        winter = 1 + 0.07 * math.cos((doy - 15) / 365 * 2 * math.pi)
        weekday = d.weekday() < 5 and d.isoformat() not in BH
        start, end = (6, 22.5) if weekday else (7, 20)
        hot = 1.0 if dt.date(2024, 7, 15) <= d <= dt.date(2024, 7, 19) else 0.0
        summer = max(0.0, math.cos((doy - 200) / 365 * 2 * math.pi)) ** 3
        v = []
        for s in range(48):
            h = s / 2
            kw = 58 * winter
            is_open = start <= h < end
            if is_open:
                kw += 46 if weekday else 38
                if weekday and 16.5 <= h < 21:
                    kw += 20
                if 11.5 <= h < 14:
                    kw += 7
            elif start - 1 <= h < start:
                kw += 20
            if 12 <= h < 19:
                kw += 9 * summer + 14 * hot
            if d >= fault_from and not is_open:
                kw += 17
            kw *= 1 + r.gauss(0, 0.035)
            v.append(max(0, kw) * 0.5)
        rows.append((d, v))
    write('example-leisure-centre', rows)


def estate():
    """A made-up council estate, "Northbridge Council": twelve buildings for the sample
    estate in the analyser and its worked example. Each has a story the programme
    outline should pick up: weekend waste in the civic centre and town hall, a school
    whose servers and kitchen run all holiday, a pool and a depot that would use all
    their solar, buildings with and without headroom for heat pumps. Agreed supply
    capacities, building types and display names are in estate/estate.json."""
    import json
    out = OUT / 'estate'
    out.mkdir(exist_ok=True)
    term_off = [('2024-04-01', '2024-04-12'), ('2024-05-27', '2024-05-31'), ('2024-07-22', '2024-09-03'),
                ('2024-10-28', '2024-11-01'), ('2024-12-23', '2025-01-03'), ('2025-02-17', '2025-02-21')]

    bh = BH | {'2024-04-01'}  # Easter Monday falls on the estate's first day

    def term(d):
        return d.weekday() < 5 and d.isoformat() not in bh and not any(a <= d.isoformat() <= b for a, b in term_off)

    def gen(seed, fn):
        r = random.Random(seed)
        return [(d, [max(0, fn(d, s / 2, r) * season(d) * (1 + r.gauss(0, 0.05))) * 0.5 for s in range(48)])
                for d in days('2024-04-01', 365)]

    wk = lambda d: d.weekday() < 5 and d.isoformat() not in bh
    B = [
        # file, display name, type, capacity kVA, profile
        ('civic-centre', 'Northbridge Civic Centre', 'office', 400,
         lambda d, h, r: 45 + (120 if wk(d) and 7 <= h < 19 else 0) + (60 if d.weekday() == 5 and 6 <= h < 18 else 0)),
        ('town-hall', 'Northbridge Town Hall', 'office', 150,
         lambda d, h, r: 14 + (42 if wk(d) and 8 <= h < 18 else 18 if not wk(d) and 7 <= h < 22 else 0)),
        ('customer-service-centre', 'Customer Service Centre', 'office', 120,
         lambda d, h, r: 6 + (26 if wk(d) and 8 <= h < 17.5 else 0)),
        ('leisure-centre', 'Northbridge Leisure Centre', 'leisure', 500,
         lambda d, h, r: 95 + ((70 if wk(d) else 55) if (6 if wk(d) else 7) <= h < (22.5 if wk(d) else 20) else 0)
         + (25 if wk(d) and 16.5 <= h < 21 else 0)),
        ('riverside-pool', 'Riverside Pool and Gym', 'leisure', 200,
         lambda d, h, r: 52 + ((48 if wk(d) else 40) if (6.5 if wk(d) else 8) <= h < (21.5 if wk(d) else 18) else 0)),
        ('market-street-library', 'Market Street Library', 'clinic', 60,
         lambda d, h, r: 3 + (13 if (wk(d) and 9 <= h < 18) or (d.weekday() == 5 and 9 <= h < 13) else 0)),
        ('hillside-library', 'Hillside Library', 'clinic', 40,
         lambda d, h, r: 1.6 + (8 if wk(d) and 9.5 <= h < 17 else 0) + (4 if not wk(d) and 0 <= h < 24 else 0)),
        ('oakfield-primary', 'Oakfield Primary School', 'school', 150,
         lambda d, h, r: 4 + (36 if term(d) and 8 <= h < 16.5 else 0) + (10 if term(d) and d.weekday() in (1, 3) and 18 <= h < 21 else 0)),
        ('brookside-primary', 'Brookside Primary School', 'school', 100,
         lambda d, h, r: 9 + (30 if term(d) and 8 <= h < 16.5 else 0) + (9 if not term(d) and 7 <= h < 18 else 0)),
        ('depot', 'Northbridge Depot', 'industrial', 250,
         lambda d, h, r: 22 + (78 if wk(d) and 6 <= h < 18 else 14 if d.weekday() == 5 and 6 <= h < 13 else 0)),
        ('westgate-community-centre', 'Westgate Community Centre', 'clinic', 60,
         lambda d, h, r: 2.5 + (11 if wk(d) and 9 <= h < 21.5 else 0) + (14 if not wk(d) and 0 <= h < 24 else 0)),
        ('greenway-care-home', 'Greenway Care Home', 'health', 120,
         lambda d, h, r: 34 + (18 if 7 <= h < 21 else 0) + (10 if 11.5 <= h < 13.5 or 16.5 <= h < 18 else 0)),
    ]
    manifest = []
    for i, (f, name, typ, kva, fn) in enumerate(B):
        rows = gen(101 + i, fn)
        with open(out / f'{f}.csv', 'w') as fh:
            fh.write('Date,' + ','.join(f'HH{i:02d}' for i in range(1, 49)) + '\n')
            for d, v in rows:
                fh.write(d.isoformat() + ',' + ','.join(f'{x:.2f}' for x in v) + '\n')
        manifest.append({'file': f'{f}.csv', 'name': name, 'type': typ, 'capacityKva': kva})
    (out / 'estate.json').write_text(json.dumps({'estate': 'Northbridge Council (made-up)', 'buildings': manifest}, indent=1) + '\n')


if __name__ == '__main__':
    office()
    leisure()
    estate()
    print('wrote', ', '.join(p.name for p in sorted(OUT.glob('*.csv'))))
