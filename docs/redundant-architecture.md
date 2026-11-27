# Redundant Multi-Site Data Center Architecture

## Overview

A redundant dual-site data center network built
using Containerlab, Docker, Linux and FRRouting.

## Architecture

- 12 FRRouting routers
- 18 network links
- 4 border routers
- 4 spine routers
- 4 leaf routers
- 2 independent OSPF domains
- 16 unique OSPF adjacencies
- 2 established inter-site eBGP sessions
- 6 advertised loopback prefixes per site
- ECMP forwarding
- Filtered BGP-to-OSPF redistribution

## Addressing

| Network | Address |
|---|---|
| Primary transit | 10.255.0.0/30 |
| Secondary transit | 10.255.0.4/30 |
| DC1 loopback range | 10.1.255.0/24 |
| DC2 loopback range | 10.2.255.0/24 |
| DC1 autonomous system | 65001 |
| DC2 autonomous system | 65002 |

## Routing Design

Each site operates an independent OSPF area 0.
Both border routers connect to both local spines.
Each leaf connects to both local spines.

Two independent eBGP sessions provide inter-site
connectivity. Filtered redistribution makes
remote loopback routes available through OSPF.

## Validation

- All 12 routers operational.
- All 16 unique OSPF adjacencies established.
- Both inter-site BGP sessions established.
- 35 of 35 baseline ICMP probes delivered.
- 99.5% probe delivery during border isolation.

## Evidence

- [Baseline](validation/redundant-baseline.txt)
- [Failure testing](failure-testing.md)
- [Recovery incident](troubleshooting/container-restart-recovery.md)

## Limitations

This is a virtualized engineering environment.
Individual failures have been tested, but not
every possible simultaneous failure scenario.

Advanced routing policies, automation and
observability remain subsequent milestones.
