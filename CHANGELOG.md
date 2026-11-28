# Project Changelog

## Milestone 4 - DC2 Fabric

- Deployed a second five-router data center fabric.
- Validated six unique OSPF adjacencies.
- Verified ECMP route installation.
- Recorded successful loopback connectivity tests.
- Documented topology and IP addressing.
- Recorded outstanding FRRouting warnings.

## Milestone 3 - DC1 Fabric

- Implemented redundant leaf-spine architecture.
- Configured OSPF area 0.
- Validated ECMP and failover.
- Documented DC1 architecture.

## Milestone 2 - Basic BGP

- Implemented persistent two-router eBGP topology.
- Validated route exchange and failure recovery.
- Documented BGP implementation.

## Milestone 1 - Development Environment

- Established Linux networking lab.
- Initialized Git repository.
- Created project directory structure.
- Documented development environment.

## FRRouting Configuration Remediation - 2026-11-27

### Added
- Shared FRRouting vtysh configuration.
- Technical troubleshooting and remediation report.
- Infrastructure-wide validation evidence.

### Changed
- Updated DC1 and DC2 Containerlab bind mounts.

### Fixed
- Missing vtysh.conf warnings.
- Associated FRRouting configuration processing warnings.

### Validated
- 10 routers with successful configuration validation.
- 12 unique OSPF adjacencies in FULL state.
- Zero packet loss in both intra-site connectivity tests.

### Pending
- Persistent remediation verification after redeployment.

## Milestone 5 - Inter-Site BGP - 2026-11-27

### Added

- Unified 10-router multi-site Containerlab topology.
- Dedicated inter-site transit network.
- Independent BGP autonomous systems 65001 and 65002.
- Persistent BGP configurations and daemon settings.
- Inbound and outbound BGP routing policies.
- Controlled BGP-to-OSPF route redistribution.
- Multi-site architecture documentation.
- Raw routing and connectivity validation evidence.

### Validated

- Established inter-site eBGP session.
- Five prefixes advertised and received per border.
- Remote BGP routes installed in both routing tables.
- Remote prefixes propagated into both OSPF domains.
- Equal-cost internal forwarding paths.
- 30 successful cross-site ICMP packets with zero loss.

### Remaining

- Border router redundancy.
- Inter-site link redundancy.
- Advanced routing policy and failure testing.
- Network automation and observability.

## Redundant Multi-Site Architecture

- Expanded topology to 12 routers and 18 links.
- Added redundant border routers and transit links.
- Validated OSPF, eBGP and ECMP forwarding.
- Executed link and router failure tests.
- Achieved 99.5% probe delivery during border isolation.
- Documented container restart recovery behavior.
- Preserved raw validation evidence.

## BGP Routing Policy Milestone

- Implemented exact prefix allowlists.
- Configured BGP community tagging.
- Validated community propagation.
- Successfully rejected an unauthorized prefix.
- Captured and analyzed BGP and ICMP traffic.
- Documented policy behavior and test evidence.

## Advanced BGP Traffic Engineering

- Added an independent three-router BGP policy topology.
- Validated local preference, AS-path prepending and MED.
- Verified community-driven path selection and BGP ECMP.
- Tested independent inbound prefix filtering.
- Verified maximum-prefix session protection.
- Demonstrated route aggregation and component reachability.
- Completed four spine isolation and restoration experiments.
- Documented observed restoration-related packet loss.
- Verified final OSPF, BGP and cross-site connectivity.

## Network Automation Toolkit

- Introduced a structured 12-router network inventory.
- Implemented inventory and addressing validation.
- Added deterministic FRR configuration generation.
- Added parallel network health checks.
- Implemented configuration backups and SHA-256 comparison.
- Added controlled interface failure and recovery testing.
- Created a unified Python command-line interface.
- Detected degraded OSPF redundancy during live validation.

## CI/CD and observability

- Added automated Pytest regression coverage.
- Added GitHub Actions continuous integration.
- Implemented a custom network metrics exporter.
- Added Prometheus collection and alerting rules.
- Added a reproducible 12-panel Grafana dashboard.
- Added monitoring and CI documentation.

## Portfolio completion

- Added complete network architecture diagrams.
- Added inventory-derived addressing documentation.
- Added reproducible monitoring startup and shutdown scripts.
- Consolidated engineering results in the project README.
- Preserved previous implementation documentation.
- Completed final integration validation.
- Documented known limitations and operational tradeoffs.
