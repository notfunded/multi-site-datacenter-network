# Network Automation Toolkit

## Overview

A Python-based automation toolkit for the
12-router redundant multi-site data center network.

The toolkit uses a structured JSON inventory
as its source of truth and executes operational
commands against Containerlab FRRouting containers.

## Architecture

| Module | Responsibility |
|---|---|
| inventory.py | Inventory loading and validation |
| generate.py | Deterministic FRR configuration generation |
| runtime.py | Command execution and network health checks |
| backup.py | Configuration backups and SHA-256 comparison |
| failure.py | Controlled failure injection and recovery |
| cli.py | Unified command-line interface |

## Requirements

- Python 3.10 or newer
- Docker
- Containerlab
- Running redundant multi-site topology
- Authorized access to the Docker daemon

The core toolkit uses only Python standard-library modules.

## Usage

Validate the inventory:

    python3 -m automation.cli inventory

Generate configurations:

    python3 -m automation.cli generate

Check network health:

    sudo python3 -m automation.cli health

Back up running configurations:

    sudo python3 -m automation.cli backup

Execute a controlled lab failure:

    sudo python3 -m automation.cli failure \
        --node dc1-leaf1 --interface eth1 --confirm

## Safety

Failure testing requires explicit confirmation,
a known inventory interface, and a healthy baseline.

Interface restoration is attempted through a finally block.
Abrupt process termination or host failure may still
require manual recovery.

Generated configurations are written to a separate
directory and never automatically deployed.

## Validation

The toolkit checks expected OSPF neighbor identities,
BGP peer establishment, received and advertised prefix
counts, queue depths and cross-site ICMP connectivity.

Configuration backups are hashed using SHA-256.
Subsequent snapshots report configuration changes.

## Operational Troubleshooting

During initial automation validation, the health
checker detected a missing OSPF adjacency between
DC1 leaf1 and DC1 spine1.

Cross-site connectivity and both inter-site BGP
sessions remained operational despite degraded
fabric redundancy.

Both interfaces were observed to be up.
Following interface-up commands and a recovery
waiting period, all expected adjacencies returned.

The precise root cause was not established.

This demonstrates why routing adjacency validation
is necessary in addition to connectivity testing.

## Limitations

- Designed specifically for this Containerlab environment.
- Docker execution is not equivalent to remote production
  device management through SSH or network APIs.
- Backup comparison detects textual configuration changes.
- Recovery polling measures observed health restoration,
  not exact routing protocol convergence.
- Generated configuration syntax validation does not
  establish semantic equivalence or deployment success.
- Runtime command parsing is specific to the tested FRR output.

## Evidence

See the automation-related JSON and text reports
under docs/validation/.

## Verified automation results

| Validation | Result |
|---|---|
| Inventory | 12 routers, 18 links |
| Generated configurations | 12/12 |
| FRR configuration syntax | 12/12 passed |
| OSPF adjacencies | 16/16 |
| Established eBGP sessions | 2/2 |
| Configuration backups | 12/12 |
| Backup comparison | No changes detected |
| Leaf uplink failure | 40/40 probes received |
| Transit failure | 40/40 probes received |
| Leaf full-health recovery | 47.11 seconds |
| Transit full-health recovery | 9.69 seconds |
| Final network health | 12/12 healthy |

Recovery durations represent automated full-health
verification, not exact forwarding convergence times.

## Operational troubleshooting

An interrupted failure test can temporarily leave
the network in a degraded state. Restore the affected
interface and verify all routing adjacencies before
starting another experiment.

Reports written by privileged processes may require
ownership correction before being overwritten by an
unprivileged user.

Both issues were encountered and resolved during
automation validation.
