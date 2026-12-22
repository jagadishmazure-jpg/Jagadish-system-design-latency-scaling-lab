import pytest
from latency_scaling.core import (
    QueueSim,
    latency_summary,
    littles_law,
    percentile,
    scaling_plan,
    throughput_rps,
)


def test_percentile_p50(): assert percentile([10,20,30,40],50)==20
def test_percentile_p99_tail(): assert percentile(list(range(1,101)),99)==99
def test_percentile_empty_rejected():
    with pytest.raises(ValueError): percentile([],50)
def test_percentile_bad_p_rejected():
    with pytest.raises(ValueError): percentile([1],101)
def test_summary_mean_and_max():
    s=latency_summary([100,200,300]); assert s["mean_ms"]==200 and s["max_ms"]==300
def test_throughput(): assert throughput_rps(10000,20)==500
def test_throughput_bad_seconds():
    with pytest.raises(ValueError): throughput_rps(10,0)
def test_queue_pileup_10000_vs_500():
    rows=QueueSim(500).run([10000,0,0])
    assert rows[0]["queue_after"]==9500 and rows[0]["overloaded"] is True
    assert rows[0]["est_wait_s"]==19.0
def test_queue_drains():
    assert QueueSim(500).run([1000,0,0])[-1]["queue_after"]==0
def test_queue_steady_state():
    assert all(r["queue_after"]==0 for r in QueueSim(500).run([500,500,500]))
def test_littles_law(): assert littles_law(500,2)==1000
def test_horizontal_instances():
    assert scaling_plan(10000,500)["horizontal_instances"]==20
def test_vertical_ceiling():
    plan=scaling_plan(10000,500,vertical_multiplier=4)
    assert plan["vertical_single_box_capacity_rps"]==2000 and plan["vertical_alone_enough"] is False
def test_scaling_bad_input():
    with pytest.raises(ValueError): scaling_plan(100,0)
