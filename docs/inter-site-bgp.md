# Multi-Site Data Center Interconnection

## Objective

Interconnect two independent leaf-spine data center
fabrics using external BGP while maintaining separate
internal OSPF routing domains.

## Architecture

- 10 FRRouting routers
- 2 autonomous systems
- 4 spine routers
- 4 leaf routers
- 2 border routers
- 12 internal fabric links
- 1 inter-site transit link

```mermaid
graph TD
    subgraph DC1["DC1 - AS 65001"]
        L11[Leaf1] --- S11[Spine1]
        L11 --- S12[Spine2]
        L12[Leaf2] --- S11
        L12 --- S12
        S11 --- B1[Border]
        S12 --- B1
    end

    subgraph DC2["DC2 - AS 65002"]
        L21[Leaf1] --- S21[Spine1]
        L21 --- S22[Spine2]
        L22[Leaf2] --- S21
        L22 --- S22
        S21 --- B2[Border]
        S22 --- B2
    end

    B1 ---|eBGP 10.255.0.0/30| B2
```

## Addressing

| Parameter | DC1 | DC2 |
|---|---|---|
| Autonomous system | 65001 | 65002 |
| Site address space | 10.1.0.0/16 | 10.2.0.0/16 |
| Loopback range | 10.1.255.0/24 | 10.2.255.0/24 |
| Border router ID | 10.1.255.1 | 10.2.255.1 |
| Transit interface | eth3 | eth3 |
| Transit address | 10.255.0.1/30 | 10.255.0.2/30 |
| Internal routing | OSPF Area 0 | OSPF Area 0 |

## Routing Design

Each site maintains an independent OSPF routing domain.

Border routers establish an eBGP session across the
dedicated inter-site transit link.

Each border originates five local router loopback
prefixes using BGP network statements.

Prefix lists and route maps control inbound and outbound
route advertisements. Remote BGP prefixes are selectively
redistributed into the local OSPF domain.

Internal routers maintain equal-cost paths through
both spine routers toward the border.

## Deployment

From the repository root:

```bash
sudo containerlab deploy -t topologies/multi-site.clab.yml
```

Allow the routing protocols to converge before validation.

## Validation Results

Validation performed on November 27, 2026.

| Metric | Result |
|---|---|
| Running routers | 10/10 |
| BGP session | Established |
| DC1 advertised prefixes | 5 |
| DC2 advertised prefixes | 5 |
| DC1 received prefixes | 5 |
| DC2 received prefixes | 5 |
| Remote routes installed per border | 5 |
| ECMP next hops on inspected leaves | 2 |
| Successful cross-site ping packets | 30/30 |
| Observed packet loss | 0% |

## Connectivity Measurements

| Source | Destination | Packets | Average RTT | Loss |
|---|---|---|---|---|
| DC1 Leaf1 | DC2 Leaf1 | 10 | 0.526 ms | 0% |
| DC2 Leaf1 | DC1 Leaf1 | 10 | 0.414 ms | 0% |
| DC1 Leaf2 | DC2 Leaf2 | 10 | 0.353 ms | 0% |

These measurements represent a local containerized
simulation and not geographic WAN latency.

## Validation Commands

```bash
sudo docker exec clab-multi-site-dc1-border \
    vtysh -c "show bgp ipv4 unicast summary"

sudo docker exec clab-multi-site-dc1-border \
    vtysh -c "show ip route bgp"

sudo docker exec clab-multi-site-dc1-leaf1 \
    vtysh -c "show ip route ospf"

sudo docker exec clab-multi-site-dc1-leaf1 \
    ping -c 10 -I 10.1.255.4 10.2.255.4
```

## Known Limitations

- One border router per data center.
- One inter-site transit link.
- Inter-site failover has not yet been implemented.
- Prefix filters permit /32 routes within the designated
  loopback ranges rather than an exact five-prefix allowlist.
- Unauthorized route injection tests remain pending.
- Automated validation and monitoring remain pending.

## Raw Validation Evidence

See [Inter-Site BGP Validation](validation/inter-site-bgp.txt).

## Conclusion

The unified topology successfully exchanges routes between
two autonomous systems and provides verified cross-site
connectivity through independent OSPF fabrics.

The next milestone introduces redundant border routers
and redundant inter-site connectivity.
