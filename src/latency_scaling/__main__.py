from .core import QueueSim, latency_summary, littles_law, scaling_plan


def main():
    print("latency:",latency_summary([42,45,47,50,52,55,58,60,64,70,85,120,240,480,950]))
    print("queue: 10000 buyers in 1s vs 500 req/s capacity")
    for row in QueueSim(500).run([10000,0,0])[:3]: print(" ",row)
    print("drain time for 10000 at 500/s:",10000/500,"seconds if no new arrivals")
    print("Little's law L=lambda*W:",littles_law(500,2.0),"requests in system")
    print("scaling:",scaling_plan(demand_rps=10000,per_instance_rps=500))
if __name__=="__main__": main()
