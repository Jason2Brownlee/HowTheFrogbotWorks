#!/usr/bin/env python3
"""Usage: run.py CONFIG OUTPUT_DIRECTORY. Writes raw.jsonl and summary.json (see protocol.md)."""
import json
import pathlib
import random
import statistics
import sys

import turn

MEASURES = ('first_10', 'stays_10', 'stays_5', 'overshoot', 'released')


def spread(values):
    known = sorted(v for v in values if v is not None)
    out = {'failures': len(values) - len(known)}
    if known:
        out.update(median=round(statistics.median(known), 4), least=known[0], most=known[-1])
    return out


def main():
    config = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    cells, lines = [], []
    for target in config['turns_deg']:
        for dt in config['frame_times_s']:
            for skill in config['skills']:
                rows = []
                for i in range(config['trials']):
                    rng = random.Random(f"{config['seed']}:{target}:{dt:.6f}:{skill}:{i}")
                    path, released = turn.trial(skill, target, dt, config['seconds'], rng)
                    row = {'first_10': turn.first_within(path, 10), 'stays_10': turn.stays_within(path, 10),
                           'stays_5': turn.stays_within(path, 5), 'overshoot': turn.overshoot(path),
                           'released': released}
                    row = {k: None if v is None else round(v, 4) for k, v in row.items()}
                    rows.append(row)
                    lines.append(json.dumps({'turn': target, 'dt': round(dt, 6), 'skill': skill, 'trial': i, **row},
                                            sort_keys=True))
                cells.append({'turn': target, 'dt': round(dt, 6), 'skill': skill,
                              **{m: spread([r[m] for r in rows]) for m in MEASURES}})
    (out / 'raw.jsonl').write_text('\n'.join(lines) + '\n')
    summary = {'run_id': config['run_id'], 'trials_per_cell': config['trials'],
               'units': {'times': 's', 'overshoot': 'degrees'}, 'cells': cells}
    (out / 'summary.json').write_text(json.dumps(summary, indent=1, sort_keys=True) + '\n')


if __name__ == '__main__':
    main()
