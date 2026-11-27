# Inter-Site BGP Packet Analysis

## Objective

Validate control-plane and data-plane traffic
across the primary inter-site transit link.

## Tools

- tcpdump
- Linux network namespaces
- nsenter
- Docker
- FRRouting

## Capture Environment

- Interface: DC1 Border 1 eth3
- Local address: 10.255.0.1
- Remote address: 10.255.0.2
- Capture duration: 75 seconds
- Filter: TCP port 179 or ICMP

## Results

| Metric | Result |
|---|---|
| Total captured packets | 28 |
| ICMP packets | 20 |
| BGP keepalives | 4 |
| TCP acknowledgments | 4 |
| Kernel capture drops | 0 |
| ICMP packet loss | 0% |
| Average transit RTT | 0.206 ms |

## Protocol Observations

BGP keepalive messages were exchanged over
TCP port 179 approximately every 60 seconds.

The BGP keepalive messages were 19 bytes long.

The directly connected eBGP session used
an IP TTL of 1.

ICMP echo requests and replies confirmed
bidirectional transit connectivity.

## Limitations

The capture was collected from an established
BGP session. BGP OPEN and UPDATE messages
were not observed during this capture.

The raw PCAP remains local and is excluded
from version control.

## Evidence

- [Decoded packet capture](validation/bgp-packet-analysis.txt)
- [Routing policy validation](validation/routing-policy-validation.txt)
