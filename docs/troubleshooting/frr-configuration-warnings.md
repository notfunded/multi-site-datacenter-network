# FRRouting Configuration Warning Remediation

## Incident Summary

- Date: 2026-11-27
- Platform: FRRouting 10.4.1
- Environment: Ubuntu, Docker, Containerlab
- Scope: 10 routers across DC1 and DC2
- Status: Runtime remediation validated

## Symptoms

FRRouting vtysh commands generated the following warnings:

    Can't open configuration file /etc/frr/vtysh.conf
    Configuration file[/etc/frr/frr.conf] processing failure: 11

Despite these warnings, OSPF adjacencies and network
connectivity remained operational.

## Investigation

The following checks were performed:

- FRRouting version verification
- Configuration directory inspection
- Configuration file permission inspection
- Docker bind mount verification
- Configuration syntax validation
- Running configuration inspection
- OSPF adjacency verification
- Source-specific ICMP connectivity testing

The integrated FRRouting configuration was present
and readable. However, vtysh.conf was missing.

## Root Cause

The absence of vtysh.conf triggered both observed
configuration warnings. Creating the missing file
on DC2 Leaf1 eliminated both warnings.

## Controlled Remediation

The initial remediation was tested on DC2 Leaf1
without restarting the container.

Post-change validation confirmed:

- Both OSPF neighbors remained FULL
- Configuration validation returned exit code 0
- Both configuration warnings disappeared
- Five ICMP packets transmitted and received
- Zero packet loss
- Average round-trip latency of 0.273 ms

## Infrastructure-Wide Remediation

The validated runtime fix was applied to all ten
routers without restarting the containers.

A shared configuration file was introduced:

    configs/common/vtysh.conf

Both Containerlab topology definitions were updated
to bind-mount this file into every router.

This eliminates duplicated configuration files
and prepares the remediation for future deployments.

## Validation Results

| Metric | Result |
| --- | --- |
| Routers validated | 10/10 |
| Unique OSPF adjacencies | 12/12 FULL |
| Configuration validation | All exit codes 0 |
| Configuration warnings | 0 |
| DC1 packet loss | 0% |
| DC2 packet loss | 0% |
| DC1 average RTT | 0.438 ms |
| DC2 average RTT | 0.348 ms |

## Remaining Work

- Verify persistent bind mounts after redeployment.
- Investigate configured versus running hostname differences.
- Standardize OSPF passive-interface configuration syntax.

These changes are intentionally deferred to avoid
introducing unrelated variables during remediation.

## Validation Evidence

See:

    docs/validation/frr-remediation-validation.txt

## Lessons Learned

- Operational routing does not guarantee clean
  configuration processing.
- Exit codes should be evaluated alongside command output.
- Test remediation on a single device before wider rollout.
- Runtime changes must be reflected in deployment definitions.
- Preserve measured validation evidence in version control.
