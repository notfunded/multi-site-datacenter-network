# BGP Traffic Engineering Lab

## Architecture

An independent three-router topology demonstrates
BGP path selection without modifying the primary
12-router multi-site data center network.

- Edge router: AS 65010
- Provider A: AS 65020
- Provider B: AS 65020
- Shared destination: 203.0.113.10/32
- Routing platform: FRRouting 10.4.1
- Deployment platform: Containerlab

## Addressing

| Link | Edge | Provider |
|---|---|---|
| Provider A | 172.31.1.1/30 | 172.31.1.2/30 |
| Provider B | 172.31.2.1/30 | 172.31.2.2/30 |

## Verified Traffic Engineering Results

| Experiment | Observed result |
|---|---|
| Baseline | Two equal-cost BGP next hops |
| Local preference | Provider B selected at 200 |
| AS-path prepend | Provider A selected |
| MED | Provider B selected at 50 versus 200 |
| Policy restoration | Both ECMP next hops restored |

All 25 connectivity probes across the five
traffic engineering snapshots succeeded.

The primary data center network subsequently
passed 10 additional cross-site connectivity
probes and retained both inter-site BGP sessions.

## Additional Verified Experiments

| Experiment | Observed result |
|---|---|
| Community routing | Community 65020:200 triggered local preference 250 |
| Inbound filtering | Unauthorized 203.0.113.99/32 rejected |
| Maximum-prefix | Cease notification and Idle (PfxCt) state |
| Backup connectivity | 10/10 successful probes |
| Summarization | Two /32 prefixes replaced by one /31 |
| Aggregate connectivity | 10/10 successful probes |
| Policy restoration | Both BGP sessions and ECMP restored |

## Final Network Health

- 12/12 primary router configurations validated.
- 16 unique OSPF adjacencies restored.
- Both inter-site BGP sessions established.
- 20/20 bidirectional cross-site probes succeeded.
- Both policy-lab BGP sessions established.

## Design Considerations

Both providers use the same autonomous system
to support normal MED comparison behavior.

Temporary routing policies are applied to the
running configuration and removed after testing.

The isolated policy topology is separate from
the primary data center routing architecture.

Route aggregation reduces advertised prefix
counts but can introduce blackholing if component
reachability is not maintained.

## Reproduction

From the repository root:

    sudo containerlab deploy -t topologies/bgp-policy.clab.yml

Inspect the BGP table:

    sudo docker exec clab-bgp-policy-edge vtysh -c "show bgp ipv4 unicast"

## Validation Evidence

- [Baseline](validation/bgp-policy-baseline.txt)
- [Traffic engineering](validation/bgp-traffic-engineering.txt)
- [Community routing](validation/community-routing.txt)
- [Security tests](validation/bgp-security-tests.txt)
- [Summarization](validation/bgp-summarization.txt)
- [Spine failures](validation/spine-failure-tests.txt)
- [Final network validation](validation/final-network-validation.txt)
