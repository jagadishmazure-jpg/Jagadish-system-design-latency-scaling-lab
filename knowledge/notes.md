# Notes - System Design Part 1 - Latency, Throughput and Scaling (Concert Ticket App)

By Aventure Cloud

- Mean hides the tail; P99 is the latency 1 in 100 buyers exceed.
- If arrivals exceed service rate, queue grows and wait = queue / capacity.
- Little's law: concurrency = arrival rate x time in system.
- Vertical scaling hits a ceiling; horizontal adds instances but needs statelessness/load balancing.
