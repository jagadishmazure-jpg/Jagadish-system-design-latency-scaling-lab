"""Latency / throughput / queueing / scaling arithmetic (deterministic sim)."""
import math
from dataclasses import dataclass


def percentile(values,p):
    if not values: raise ValueError("no samples")
    if not 0<=p<=100: raise ValueError("p must be 0..100")
    s=sorted(values); rank=math.ceil(p/100*len(s))
    return s[max(0,min(rank-1,len(s)-1))]
def latency_summary(values):
    if not values: raise ValueError("no samples")
    return {"count":len(values),"mean_ms":round(sum(values)/len(values),2),
            "p50_ms":percentile(values,50),"p95_ms":percentile(values,95),
            "p99_ms":percentile(values,99),"max_ms":max(values)}
def throughput_rps(requests,seconds):
    if seconds<=0: raise ValueError("seconds must be positive")
    return requests/seconds
@dataclass
class QueueSim:
    capacity_per_sec: float
    def run(self,arrival_rates):
        queue,rows=0.0,[]
        for t,arrivals in enumerate(arrival_rates):
            queue+=arrivals; served=min(queue,self.capacity_per_sec); queue-=served
            wait=queue/self.capacity_per_sec if self.capacity_per_sec else float("inf")
            rows.append({"t":t,"arrivals":arrivals,"served":served,"queue_after":queue,
                         "est_wait_s":round(wait,2),"overloaded":arrivals>self.capacity_per_sec})
        return rows
def littles_law(arrival_rate,time_in_system_s):
    if arrival_rate<0 or time_in_system_s<0: raise ValueError("negative input")
    return arrival_rate*time_in_system_s
def scaling_plan(demand_rps,per_instance_rps,vertical_multiplier=4):
    if per_instance_rps<=0 or demand_rps<0: raise ValueError("bad capacity inputs")
    instances=math.ceil(demand_rps/per_instance_rps) if demand_rps else 0
    vertical=per_instance_rps*vertical_multiplier
    return {"demand_rps":demand_rps,"horizontal_instances":instances,
            "horizontal_capacity_rps":instances*per_instance_rps,
            "vertical_single_box_capacity_rps":vertical,
            "vertical_alone_enough":vertical>=demand_rps,
            "note":"vertical has a ceiling and one failure domain; horizontal adds boxes"}
