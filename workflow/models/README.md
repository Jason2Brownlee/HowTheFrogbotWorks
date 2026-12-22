# Reproducing a computation

[Research record](../research/README.md) · [Recorded runs](results/) · [Source](src/)

One study is recorded. [Run r01](results/r01/) models the yaw half of the Frogbot's emulated mouse and times how a turn settles at five skills ([protocol](protocol.md), claim C143, Chapter 6 §6.5). It needs only the Python standard library and runs in a few seconds. `make compare` recomputes it and checks it byte for byte. Add another run only when a calculation can settle a named uncertainty.

## Interface for the implementing chat

1. Write the bounded study in `protocol.md`. Include the question, predicted outcome, comparator, assumptions, access, exact checks, metrics including failures, stopping rule, precision and interpretation. Separate a literal reproduction from an independent test of the assumptions.
2. Give `config.json` a new immutable run ID, a seed and all parameters. For example, `{"run_id":"r01","seed":2411,"trials":2000,"generated":[]}`. Pin third-party dependencies if used. Use independent local random streams derived from seed and trial index, deterministic order and stable serialization. Record generator, environment, thread settings and data version. Keep clocks and system measurements out of byte-stable output.
3. Implement `src/run.py CONFIG OUTPUT_DIRECTORY`. Read that JSON file and write `raw.jsonl` (one observation or exact control per line) and one canonical `summary.json` there. Keep the measurement, units, denominators and uncertainty identifiable. Add independent `src/test_*.py` unittest controls with known answers, boundary cases and adversarial inputs. Never use the production function as its own oracle.
4. If needed, implement `src/figures.py SUMMARY_JSON OUTPUT_DIRECTORY`. Set `generated` to the precise SVG filenames this generator owns. The runner accepts only that exact set. Mark editorial artwork separately in the visual inventory. Preserve names and provenance.
5. Use the commands below. For inherently variable measurements such as timings, predeclare a tolerance and a separate statistical comparison procedure before execution. Add a make target for that procedure. Retain exact input and output checks. Do not silently change a strict check after seeing a discrepancy.

| Command | Effect |
|---|---|
| `make test-model` | Run deterministic controls. |
| `make reproduce` | Run controls and recompute in `build/reproduction/` at any time. |
| `make record` | Recompute and save a new run with source, configuration, environment, raw data and summary in `results/<run_id>/`. Refuse to replace a run. |
| `make compare` | Recompute, compare source, configuration and all data bytes with the recorded run. Environment details are retained separately. |
| `make figures` | Regenerate declared plots from the recorded summary only. |

The archived source for a run is part of its evidence. If code evolves, give it a new ID. To revisit a historical run, use its committed tree or a disposable copy with the archived source and configuration restored. Capture every external input or supply a versioned retrieval target with verification. Neither a book build nor a research review runs an experiment implicitly.
