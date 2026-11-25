# Phase 2: Basic eBGP Implementation

## Objective

Deploy a reproducible two-router network using
Containerlab and FRRouting, establish external BGP
peering, and validate dynamic routing and recovery.

## Network Architecture

| Device | ASN | Interface | Loopback |
|--------|-----|-----------|----------|
| R1 | 65001 | 10.0.0.1/30 | 192.168.1.1/32 |
| R2 | 65002 | 10.0.0.2/30 | 192.168.2.1/32 |

## Deployment

From the repository root:

    sudo containerlab deploy -t topologies/bgp-basic.clab.yml

Router configurations and interface addressing
are automatically applied during deployment.

## Validation Results

- Successfully established eBGP adjacency.
- Exchanged loopback prefixes between autonomous systems.
- Verified bidirectional end-to-end connectivity.
- Verified BGP AS paths and next-hop selection.
- Captured 40 packets with zero kernel capture drops.
- Observed BGP KEEPALIVE messages over TCP port 179.

## Failure and Recovery Testing

Administratively disabled R1's eth1 interface.

Observed:
- BGP transitioned to Active.
- Remote BGP route was removed.
- End-to-end connectivity experienced 100% packet loss.

After restoring the interface:
- BGP automatically reestablished.
- Remote route was reinstalled.
- Connectivity returned with 0% packet loss.
- Average post-recovery latency was 0.279 ms.

Exact convergence time was not measured.

## Troubleshooting

### Missing network interfaces

Restarting FRR was followed by the disappearance
of Containerlab-managed eth1 interfaces.

Resolved by rebuilding the topology with automated
interface addressing and persistent configuration.

### BGP startup configuration

Separate bgpd.conf files did not successfully
initialize the BGP instances during deployment.

Resolved by using integrated frr.conf configuration
files mounted through Containerlab.

## Current Limitations

- Single network path with no redundant failover.
- Explicit eBGP routing policies are not yet implemented.
- Non-blocking FRR configuration warnings remain.
- Exact convergence time has not been measured.

These limitations will be addressed in later phases.
