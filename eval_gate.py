import pathlib
import sys

sys.path.insert(0,str(pathlib.Path(__file__).parent/"src"))
from latency_scaling.core import QueueSim, percentile, scaling_plan

rows=QueueSim(500).run([10000])
assert rows[0]["overloaded"] and rows[0]["queue_after"]==9500
print("PASS overload flagged: 10000 arrivals vs 500/s piles up, not silently dropped")
plan=scaling_plan(10000,500)
assert plan["vertical_alone_enough"] is False and plan["horizontal_instances"]==20
print("PASS vertical-only plan rejected as insufficient at this demand")
try:
    percentile([],99); raise SystemExit("FAIL empty percentile accepted")
except ValueError: print("PASS empty-sample percentile rejected (no fake P99)")
print("EVAL GATE: PASS")
