# DC1: Leaf-Spine Network

## Architecture

- 1 border router
- 2 spine routers
- 2 leaf routers
- 6 routed point-to-point links
- OSPF Area 0
- Equal-Cost Multipath (ECMP)

## IP Addressing

| Router | Loopback |
|--------|----------|
| Border | 10.1.255.1/32 |
| Spine 1 | 10.1.255.2/32 |
| Spine 2 | 10.1.255.3/32 |
| Leaf 1 | 10.1.255.4/32 |
| Leaf 2 | 10.1.255.5/32 |

## Deployment

    sudo containerlab deploy -t topologies/dc1.clab.yml

## Validation

- All five routers successfully deployed.
- All six OSPF adjacencies established.
- ECMP routes installed in the Linux forwarding table.
- Border-to-leaf connectivity verified.

## Redundancy Testing

The border router's eth1 interface was disabled
to simulate a link failure toward Spine 1.

OSPF removed the failed adjacency and next hop.
Traffic continued through Spine 2.

| Test | Packets Received | Loss | Average RTT |
|------|------------------|------|-------------|
| Baseline | 4/4 | 0% | 0.223 ms |
| Link down | 10/10 | 0% | 0.264 ms |
| Restored | 4/4 | 0% | 0.318 ms |

Both ECMP next hops returned after link restoration.

Exact convergence time was not measured.

## Resource Consumption

- Combined router memory: approximately 125 MiB
- Available VM memory: 5.3 GiB

## Limitations

- Single border router remains a point of failure.
- Inter-site BGP connectivity is not yet implemented.
- End-host networks are not yet implemented.
- FRRouting configuration warnings remain.
