# Network Resiliency and Failure Testing

## Objective

Evaluate network availability and routing recovery
during controlled infrastructure failures.

## Methodology

- Establish baseline connectivity.
- Generate continuous ICMP probes.
- Introduce a controlled failure.
- Observe forwarding and routing behavior.
- Restore the affected infrastructure.
- Validate routing and connectivity recovery.

## Link Failure Results

| Scenario | Sent | Received | Loss |
|---|---:|---:|---:|
| Primary transit | 100 | 100 | 0% |
| Secondary transit | 100 | 98 | 2% |
| Leaf uplink | 100 | 100 | 0% |
| Total | 300 | 298 | 0.67% |

## Border Router Isolation Results

Each border router was independently isolated
by disabling all three data-plane interfaces.

Probes were transmitted at 200 ms intervals.

| Router | Sent | Received | Loss | Avg RTT |
|---|---:|---:|---:|---:|
| DC1 Border 1 | 150 | 150 | 0% | 0.299 ms |
| DC1 Border 2 | 150 | 148 | 1.33% | 0.341 ms |
| DC2 Border 1 | 150 | 150 | 0% | 0.292 ms |
| DC2 Border 2 | 150 | 149 | 0.67% | 0.333 ms |
| Total | 600 | 597 | 0.50% | N/A |

## Container Shutdown Test

The primary border container was stopped.
All 150 ICMP probes were successfully delivered.

Docker restart did not restore Containerlab
data-plane interfaces. Full topology redeployment
successfully restored network functionality.

## Recovery

All four border isolation scenarios recovered.
All 40 post-recovery probes were delivered.

OSPF adjacencies and BGP sessions were restored.

## Interpretation

The results demonstrate redundant forwarding
and recovery during individual failures.

Probe delivery percentages are laboratory
measurements, not production availability SLAs.

Exact routing convergence time was not measured.

## Raw Evidence

- [Link failures](validation/redundant-link-failures.txt)
- [Router shutdown](validation/redundant-router-failures.txt)
- [Recovery](validation/router-recovery.txt)
- [Border isolation](validation/border-isolation-tests.txt)
