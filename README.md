# Multi-Site Data Center Network

![Network CI](https://github.com/notfunded/multi-site-datacenter-network/actions/workflows/network-ci.yml/badge.svg)

A reproducible network engineering lab implementing
redundant multi-site data center routing, BGP traffic
engineering, Python automation, continuous integration
and network observability.

Built using Containerlab, FRRouting, Linux, Python,
Docker, Pytest, GitHub Actions, Prometheus and Grafana.

## Project at a glance

| Metric | Result |
|---|---|
| Data center sites | 2 |
| Routers in primary network | 12 |
| Network links | 18 |
| OSPF adjacencies | 16 |
| Inter-site eBGP sessions | 2 |
| Additional BGP policy routers | 3 |
| Automated regression tests | 15 |
| Grafana dashboard panels | 12 |
| Prometheus alert rules | 6 |

## Architecture

```mermaid
flowchart LR
    subgraph DC1["DC1 - AS65001"]
        L1[2 Leaf Routers]
        S1[2 Spine Routers]
        B1[Border 1]
        B2[Border 2]
        L1 <-->|ECMP| S1
        S1 --- B1
        S1 --- B2
    end

    subgraph DC2["DC2 - AS65002"]
        L2[2 Leaf Routers]
        S2[2 Spine Routers]
        B3[Border 1]
        B4[Border 2]
        L2 <-->|ECMP| S2
        S2 --- B3
        S2 --- B4
    end

    B1 <-->|Primary eBGP| B3
    B2 <-->|Secondary eBGP| B4
```

See [full architecture](docs/architecture.md)
and [addressing reference](docs/addressing.md).

## Engineering capabilities

### Routing and traffic engineering

- Redundant leaf-spine network architecture
- Independent OSPF routing domains
- Inter-site eBGP and filtered redistribution
- Equal-cost multipath forwarding
- BGP prefix lists and route maps
- Local preference, AS-path prepending and MED
- BGP communities and community-based routing
- Route summarization
- Maximum-prefix enforcement
- Unauthorized route rejection

### Network automation

- Structured JSON network inventory
- Deterministic FRR configuration generation
- Automated routing protocol health checks
- Configuration backups and SHA-256 comparison
- Controlled failure injection and recovery verification
- Structured JSON validation reports

### CI and observability

- Pytest regression suite
- GitHub Actions continuous integration
- Custom Python Prometheus metrics exporter
- Provisioned 12-panel Grafana dashboard
- Six Prometheus alert rules
- Live monitoring failure and recovery validation

## Verified engineering results

| Experiment | Observed result |
|---|---|
| Baseline network health | 12/12 healthy routers |
| Automated leaf failure | 40/40 probes delivered |
| Automated transit failure | 40/40 probes delivered |
| Border isolation experiments | 597/600 probes delivered |
| Link failure experiments | 298/300 probes delivered |
| Unauthorized route advertisement | Rejected |
| Maximum-prefix violation | Session protection triggered |
| Configuration generation | 12/12 configurations validated |
| Local regression suite | 15/15 passed |
| Monitoring failure experiment | 5 firing alert instances |
| Monitoring recovery | All alerts cleared |

Results are specific to the documented lab experiments.
Sampled packet delivery is not a production availability
guarantee or an exact measurement of convergence time.

## Quick start

Requirements:

- Linux host or virtual machine
- Docker
- Containerlab
- Python 3.12
- Git
- Sufficient privileges to deploy virtual networking

Clone the repository:

    git clone https://github.com/notfunded/multi-site-datacenter-network.git
    cd multi-site-datacenter-network

Deploy the primary network:

    sudo containerlab deploy -t topologies/multi-site-redundant.clab.yml

Allow routing protocols to establish, then validate:

    python3 -m automation.cli inventory
    sudo python3 -m automation.cli health

Generate configurations:

    python3 -m automation.cli generate

Run regression tests:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements-dev.txt
    .venv/bin/python -m pytest tests -v

Start monitoring:

    sudo bash monitoring/start.sh

Monitoring services are bound to the Linux host
loopback interface.

Stop monitoring:

    sudo bash monitoring/stop.sh

Destroy the network when no longer needed:

    sudo containerlab destroy -t topologies/multi-site-redundant.clab.yml --cleanup

## Documentation

| Document | Description |
|---|---|
| [Architecture](docs/architecture.md) | Network and system diagrams |
| [Addressing](docs/addressing.md) | Router and interface inventory |
| [Redundant architecture](docs/redundant-architecture.md) | Design and implementation |
| [Inter-site BGP](docs/inter-site-bgp.md) | Routing and redistribution |
| [Routing policy](docs/routing-policy.md) | Filtering and route security |
| [BGP traffic engineering](docs/bgp-traffic-engineering.md) | Advanced policy experiments |
| [Packet analysis](docs/packet-analysis.md) | Protocol capture analysis |
| [Failure testing](docs/failure-testing.md) | Resiliency experiments |
| [Spine failure analysis](docs/spine-failure-analysis.md) | Observed restoration behavior |
| [Automation](docs/network-automation.md) | Python toolkit |
| [Continuous integration](docs/continuous-integration.md) | Automated validation |
| [Observability](docs/observability.md) | Metrics, dashboards and alerts |
| [Validation evidence](docs/validation/) | Recorded test outputs |
| [Troubleshooting](docs/troubleshooting/) | Diagnosed operational issues |
| [Project history](docs/project-history.md) | Earlier implementation stages |
| [Changelog](CHANGELOG.md) | Development history |

## Repository structure

    automation/    Python toolkit and network inventory
    configs/       FRRouting configurations
    topologies/    Containerlab topology definitions
    monitoring/    Exporter, Prometheus and Grafana
    tests/         Automated regression tests
    docs/          Architecture and engineering evidence
    .github/       Continuous integration workflow

## Known limitations

- Virtual lab rather than production infrastructure.
- Container restart recovery can require topology redeployment.
- A spine restoration experiment exhibited transient packet loss.
- Recovery polling does not measure exact forwarding convergence.
- Hosted CI performs offline validation, not live network deployment.
- Generated configurations are syntax-validated but not
  automatically applied to the running network.
- Alertmanager notification delivery is not configured.
- The monitoring stack uses privileged local Docker access.

These limitations are documented to distinguish
verified behavior from assumptions.
