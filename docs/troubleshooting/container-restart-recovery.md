# Container Restart and Network Recovery

## Incident

During a primary border router shutdown test,
the redundant network maintained cross-site
connectivity with 150 of 150 probes delivered.

## Root Cause

Docker restart did not recreate the
Containerlab-managed data-plane interfaces
or configured routing loopback address.

The restarted router had no OSPF neighbors,
and its BGP session remained in Active state.

## Resolution

Redeployed the persistent topology using
Containerlab to restore all network interfaces
and routing configurations.

## Verified Recovery

- 12 operational routers.
- 16 unique full OSPF adjacencies.
- 2 established inter-site eBGP sessions.
- 6 prefixes advertised and received per peer.
- 10 of 10 recovery probes delivered.
- Zero observed packet loss.
- Average recovery RTT: 0.534 ms.

## Engineering Lessons

Container availability does not guarantee
network service availability.

Recovery validation must include interfaces,
routing adjacencies, prefix exchange, and
end-to-end connectivity.

Subsequent router isolation tests use
administrative interface shutdowns rather
than Docker container restarts.

## Evidence

- [Router failure test](../validation/redundant-router-failures.txt)
- [Recovery validation](../validation/router-recovery.txt)
