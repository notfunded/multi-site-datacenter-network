# DC2 - Redundant Leaf-Spine Fabric

## Objective

Deploy a second independent data center fabric using
OSPF area 0 and equal-cost multipath routing (ECMP).

DC2 establishes the foundation for future inter-site
BGP connectivity with DC1.

## Technology Stack

- Ubuntu Linux
- Docker
- Containerlab
- FRRouting 10.4.1
- OSPFv2
- ECMP

## Architecture

```mermaid
graph TD
    B[Border Router]
    S1[Spine 1]
    S2[Spine 2]
    L1[Leaf 1]
    L2[Leaf 2]

    B --- S1
    B --- S2
    S1 --- L1
    S1 --- L2
    S2 --- L1
    S2 --- L2
```

The fabric consists of five routers and six
point-to-point physical-style virtual links.

Each leaf and the border router connects to both
spines, providing redundant forwarding paths.

## Router Addressing

| Device | Loopback / Router ID |
|---|---|
| Border | 10.2.255.1/32 |
| Spine1 | 10.2.255.2/32 |
| Spine2 | 10.2.255.3/32 |
| Leaf1 | 10.2.255.4/32 |
| Leaf2 | 10.2.255.5/32 |

## Link Addressing

| Link | Subnet | Endpoint A | Endpoint B |
|---|---|---|---|
| Border-Spine1 | 10.2.0.0/30 | 10.2.0.1 | 10.2.0.2 |
| Border-Spine2 | 10.2.0.4/30 | 10.2.0.5 | 10.2.0.6 |
| Spine1-Leaf1 | 10.2.0.8/30 | 10.2.0.9 | 10.2.0.10 |
| Spine1-Leaf2 | 10.2.0.12/30 | 10.2.0.13 | 10.2.0.14 |
| Spine2-Leaf1 | 10.2.0.16/30 | 10.2.0.17 | 10.2.0.18 |
| Spine2-Leaf2 | 10.2.0.20/30 | 10.2.0.21 | 10.2.0.22 |

## Routing Design

OSPF area 0 provides dynamic internal routing.

Loopback interfaces are advertised as /32 prefixes
and configured as passive interfaces.

Redundant paths through both spines enable ECMP
for destinations with equal OSPF costs.

IP addressing is applied through Containerlab
execution commands. FRRouting configuration files
are mounted from the version-controlled repository.

## Deployment

From the repository root, deploy with:

```bash
sudo containerlab deploy -t topologies/dc2.clab.yml
```

## OSPF Validation

| Router | Expected Neighbors | Full Neighbors |
|---|---:|---:|
| Spine1 | 3 | 3 |
| Spine2 | 3 | 3 |
| Leaf1 | 2 | 2 |
| Leaf2 | 2 | 2 |
| Border | 2 | 2 |

Results:

- All five routers operational.
- Six unique OSPF adjacencies established.
- All neighbors in FULL state.
- Adjacency uptime exceeded two hours.
- Zero pending retransmissions at validation time.

Validation command:

```bash
for node in spine1 spine2 leaf1 leaf2 border; do
    sudo docker exec clab-dc2-$node \
        vtysh -c "show ip ospf neighbor"
done
```

## ECMP Validation

Leaf1 learned the Leaf2 loopback through two
equal-cost next hops:

```text
O>* 10.2.255.5/32 [110/20]
    via 10.2.0.9, eth1, weight 1
    via 10.2.0.17, eth2, weight 1
```

Both paths were installed in the forwarding table.

The border router also installed two equal-cost
paths toward both leaf loopbacks.

## Connectivity Test Results

| Source | Destination | Sent | Received | Loss | Average RTT |
|---|---|---:|---:|---:|---:|
| Leaf1 | Leaf2 | 5 | 5 | 0% | 0.753 ms |
| Leaf1 | Border | 5 | 5 | 0% | 0.232 ms |

Leaf1-to-Leaf2 latency:

- Minimum: 0.200 ms
- Average: 0.753 ms
- Maximum: 2.144 ms

Leaf1-to-Border latency:

- Minimum: 0.177 ms
- Average: 0.232 ms
- Maximum: 0.346 ms

These measurements represent a local containerized
lab and are not production network benchmarks.

## Known Issues and Troubleshooting

1. Missing /etc/frr/vtysh.conf warning.
   Operational show commands remain functional.

2. FRRouting configuration processing failure: 11.
   OSPF is operational, but configuration processing
   requires further investigation.

3. Deprecated passive-interface syntax.
   FRRouting recommends interface-level
   "ip ospf passive" configuration.

4. Initial daemon connection failures.
   Startup logs subsequently confirmed that all
   FRRouting daemons reached the UP state.

5. MPLS kernel support unavailable.
   MPLS is not required for the current design.

## Current Limitations

- Single border router per data center.
- Inter-site BGP connectivity not yet implemented.
- DC2 failure convergence not yet measured.
- Configuration warnings remain under investigation.
- Automated validation and monitoring are planned.

## Conclusion

DC2 baseline OSPF adjacency, ECMP route installation,
and loopback connectivity tests passed.

The next milestone is persistent inter-site BGP
connectivity between DC1 and DC2.
