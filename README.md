# System Design Part 1 - Latency, Throughput and Scaling (Concert Ticket App)

By Aventure Cloud

Latency percentiles (P50/P95/P99), throughput, queue pile-up when 10,000 buyers arrive against 500 req/s capacity, and vertical vs horizontal scaling arithmetic for NorthHarvest Tickets.

Fictional data only: NorthHarvest Tickets, seat B12, example domains/IPs.
Offline, standard-library-only Python. No API keys, no cloud resources,
nothing deployed. This is a teaching simulation, not production code.

Companion: System Design Part 2 covers related building blocks from a
general platform angle; this lab stays specific to the concert ticket app.

## Run

```bash
PYTHONPATH=src python3 -m latency_scaling   # demo
python3 eval_gate.py              # eval gate (bypass + reject cases)
python3 -m pytest -q              # 14 tests
```

## Demo output (real run)

```text
latency: {'count': 15, 'mean_ms': 161.2, 'p50_ms': 60, 'p95_ms': 950, 'p99_ms': 950, 'max_ms': 950}
queue: 10000 buyers in 1s vs 500 req/s capacity
  {'t': 0, 'arrivals': 10000, 'served': 500, 'queue_after': 9500.0, 'est_wait_s': 19.0, 'overloaded': True}
  {'t': 1, 'arrivals': 0, 'served': 500, 'queue_after': 9000.0, 'est_wait_s': 18.0, 'overloaded': False}
  {'t': 2, 'arrivals': 0, 'served': 500, 'queue_after': 8500.0, 'est_wait_s': 17.0, 'overloaded': False}
drain time for 10000 at 500/s: 20.0 seconds if no new arrivals
Little's law L=lambda*W: 1000.0 requests in system
scaling: {'demand_rps': 10000, 'horizontal_instances': 20, 'horizontal_capacity_rps': 10000, 'vertical_single_box_capacity_rps': 2000, 'vertical_alone_enough': False, 'note': 'vertical has a ceiling and one failure domain; horizontal adds boxes'}
```

## Eval gate output (real run)

```text
PASS overload flagged: 10000 arrivals vs 500/s piles up, not silently dropped
PASS vertical-only plan rejected as insufficient at this demand
PASS empty-sample percentile rejected (no fake P99)
EVAL GATE: PASS
```

## Key ideas

- Mean hides the tail; P99 is the latency 1 in 100 buyers exceed.
- If arrivals exceed service rate, queue grows and wait = queue / capacity.
- Little's law: concurrency = arrival rate x time in system.
- Vertical scaling hits a ceiling; horizontal adds instances but needs statelessness/load balancing.

## Honest limits

- Simulation only: in-memory state, no network, no database, no deployment.
- Numbers come from the deterministic demo/tests above, not benchmarks.
- 14 self-written regression tests covering the behaviours in
  `tests/test_core.py` and the reject cases in `eval_gate.py`.

## Layout

- `src/latency_scaling/core.py` - implementation
- `src/latency_scaling/__main__.py` - demo (`python -m latency_scaling`)
- `tests/test_core.py` - pytest suite
- `eval_gate.py` - gate script, exits non-zero on any failed check
- `knowledge/notes.md` - study notes
