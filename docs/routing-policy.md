# Inter-Site BGP Routing Policy

## Objective

Restrict inter-site route exchange to authorized
network prefixes and identify routes using BGP
communities.

## Implemented Policies

- Exact-match prefix allowlists
- Inbound and outbound route maps
- Implicit denial of unauthorized prefixes
- BGP community tagging
- Filtered BGP-to-OSPF redistribution
- Maximum-prefix protection

## Community Assignments

| Router | Community |
|---|---|
| DC1 Border 1 | 65001:100 |
| DC1 Border 2 | 65001:200 |
| DC2 Border 1 | 65002:100 |
| DC2 Border 2 | 65002:200 |

## Unauthorized Prefix Test

The prefix 10.1.255.99/32 was temporarily
originated on DC1 Border 1.

The prefix was present in the local BGP table
but was not advertised to the remote peer.

| Validation | Result |
|---|---|
| Local prefix origination | Passed |
| Outbound route rejection | Passed |
| Remote prefix absence | Passed |
| Authorized prefixes retained | 6/6 |
| Temporary prefix removal | Passed |
| Post-test connectivity | 10/10 |
| Packet loss | 0% |
| Average RTT | 0.516 ms |

## Limitations

This test independently validates outbound
filtering. Inbound filtering and maximum-prefix
enforcement require separate controlled tests.

Community propagation has been validated,
but community-based path selection has not.

## Evidence

- [Policy validation](validation/routing-policy-validation.txt)
- [Prefix rejection test](validation/prefix-rejection-test.txt)
- [Packet analysis](packet-analysis.md)
