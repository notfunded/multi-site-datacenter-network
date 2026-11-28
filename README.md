# Multi-Site Data Center Network Lab

## Overview
I am building this hands-on network engineering project focused on
designing, deploying, and automating a redundant
multi-site data center network.

## Planned Features
- BGP and OSPF dynamic routing
- Leaf-spine architecture
- Route filtering and routing policies
- ECMP and network redundancy
- Failure simulation and convergence testing
- Python network automation
- Network monitoring and observability

## Technology Stack
- Ubuntu 24.04 LTS
- Docker
- Containerlab
- FRRouting 10.4.1
- Python
- Wireshark
- Prometheus
- Grafana

## Development Environment
- Apple Silicon Mac (16 GB RAM)
- Multipass virtualization
- 4 vCPUs, 6 GB RAM, 40 GB virtual disk

## Project Roadmap
- [x] Phase 1: Environment setup
- [x] Phase 2: Basic BGP implementation
- [ ] Phase 3: Multi-site network architecture
- [ ] Phase 4: Advanced routing and redundancy
- [ ] Phase 5: Failure and convergence testing
- [ ] Phase 6: Python network automation
- [ ] Phase 7: Monitoring and observability
- [ ] Phase 8: Final documentation

## Status
In active development.

## Implemented Labs

- [Basic eBGP Implementation](docs/bgp-basic.md)
- [DC1 Leaf-Spine Fabric and ECMP Testing](docs/dc1-fabric.md)

## Multi-Site BGP Implementation

The project currently operates a unified 10-router
network spanning two simulated data centers.

- Independent OSPF routing domains
- External BGP between AS 65001 and AS 65002
- ECMP forwarding through redundant spine routers
- Prefix filtering and route maps
- Controlled route redistribution
- 10 remote prefixes exchanged across both sites
- 30/30 successful cross-site ping packets

### Documentation

- [DC1 Fabric](docs/dc1-fabric.md)
- [DC2 Fabric](docs/dc2-fabric.md)
- [Inter-Site BGP Architecture](docs/inter-site-bgp.md)
- [BGP Validation Evidence](docs/validation/inter-site-bgp.txt)
- [FRRouting Troubleshooting](docs/troubleshooting/frr-configuration-warnings.md)
- [Project Changelog](CHANGELOG.md)


## Redundant Multi-Site Architecture

The expanded network contains 12 routers and
18 links across two independent OSPF domains
connected through redundant eBGP transit links.

Border isolation testing achieved 597 of 600
successful ICMP probes (99.5% delivery).

- [Architecture](docs/redundant-architecture.md)
- [Failure testing](docs/failure-testing.md)
- [Troubleshooting](docs/troubleshooting/container-restart-recovery.md)

## BGP Routing Policy and Packet Analysis

- Exact-match BGP prefix filtering
- Inbound and outbound route maps
- BGP community tagging across both sites
- Successful unauthorized route rejection
- TCP port 179 and BGP keepalive analysis
- Zero packet loss during post-test validation

### Documentation

- [Routing policy](docs/routing-policy.md)
- [Packet analysis](docs/packet-analysis.md)

## Independent BGP Traffic Engineering Lab

A three-router FRRouting topology demonstrates
competing BGP paths, local preference, AS-path
prepending, MED, and equal-cost multipath routing.

- [Traffic engineering documentation](docs/bgp-traffic-engineering.md)
- [Topology](topologies/bgp-policy.clab.yml)
- [Validation evidence](docs/validation/)

## Network Automation

The Python automation toolkit provides inventory
validation, FRR configuration generation, operational
health checks, configuration backups and controlled
network failure testing.

- [Automation documentation](docs/network-automation.md)
- [Network inventory](automation/inventory/network.json)
- [Automation source code](automation/)

## Continuous Integration and Observability

The project includes a GitHub Actions CI workflow,
Pytest regression tests, a custom Prometheus exporter,
network alerting rules and a provisioned Grafana
dashboard.

- [Continuous integration](docs/continuous-integration.md)
- [Network observability](docs/observability.md)
- [Automation toolkit](docs/network-automation.md)
