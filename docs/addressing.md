# Network Addressing Reference

Generated from the network inventory.

## Router loopbacks

| Router | Site | Loopback |
|---|---|---|
| dc1-border | 1 | 10.1.255.1/32 |
| dc1-border2 | 1 | 10.1.255.6/32 |
| dc1-leaf1 | 1 | 10.1.255.4/32 |
| dc1-leaf2 | 1 | 10.1.255.5/32 |
| dc1-spine1 | 1 | 10.1.255.2/32 |
| dc1-spine2 | 1 | 10.1.255.3/32 |
| dc2-border | 2 | 10.2.255.1/32 |
| dc2-border2 | 2 | 10.2.255.6/32 |
| dc2-leaf1 | 2 | 10.2.255.4/32 |
| dc2-leaf2 | 2 | 10.2.255.5/32 |
| dc2-spine1 | 2 | 10.2.255.2/32 |
| dc2-spine2 | 2 | 10.2.255.3/32 |

## Interface addressing

| Router | Interface | Address | Protocol |
|---|---|---|---|
| dc1-border | eth1 | 10.1.0.1/30 | ospf |
| dc1-border | eth2 | 10.1.0.5/30 | ospf |
| dc1-border | eth3 | 10.255.0.1/30 | bgp |
| dc1-border2 | eth1 | 10.1.0.25/30 | ospf |
| dc1-border2 | eth2 | 10.1.0.29/30 | ospf |
| dc1-border2 | eth3 | 10.255.0.5/30 | bgp |
| dc1-leaf1 | eth1 | 10.1.0.10/30 | ospf |
| dc1-leaf1 | eth2 | 10.1.0.18/30 | ospf |
| dc1-leaf2 | eth1 | 10.1.0.14/30 | ospf |
| dc1-leaf2 | eth2 | 10.1.0.22/30 | ospf |
| dc1-spine1 | eth1 | 10.1.0.2/30 | ospf |
| dc1-spine1 | eth2 | 10.1.0.9/30 | ospf |
| dc1-spine1 | eth3 | 10.1.0.13/30 | ospf |
| dc1-spine1 | eth4 | 10.1.0.26/30 | ospf |
| dc1-spine2 | eth1 | 10.1.0.6/30 | ospf |
| dc1-spine2 | eth2 | 10.1.0.17/30 | ospf |
| dc1-spine2 | eth3 | 10.1.0.21/30 | ospf |
| dc1-spine2 | eth4 | 10.1.0.30/30 | ospf |
| dc2-border | eth1 | 10.2.0.1/30 | ospf |
| dc2-border | eth2 | 10.2.0.5/30 | ospf |
| dc2-border | eth3 | 10.255.0.2/30 | bgp |
| dc2-border2 | eth1 | 10.2.0.25/30 | ospf |
| dc2-border2 | eth2 | 10.2.0.29/30 | ospf |
| dc2-border2 | eth3 | 10.255.0.6/30 | bgp |
| dc2-leaf1 | eth1 | 10.2.0.10/30 | ospf |
| dc2-leaf1 | eth2 | 10.2.0.18/30 | ospf |
| dc2-leaf2 | eth1 | 10.2.0.14/30 | ospf |
| dc2-leaf2 | eth2 | 10.2.0.22/30 | ospf |
| dc2-spine1 | eth1 | 10.2.0.2/30 | ospf |
| dc2-spine1 | eth2 | 10.2.0.9/30 | ospf |
| dc2-spine1 | eth3 | 10.2.0.13/30 | ospf |
| dc2-spine1 | eth4 | 10.2.0.26/30 | ospf |
| dc2-spine2 | eth1 | 10.2.0.6/30 | ospf |
| dc2-spine2 | eth2 | 10.2.0.17/30 | ospf |
| dc2-spine2 | eth3 | 10.2.0.21/30 | ospf |
| dc2-spine2 | eth4 | 10.2.0.30/30 | ospf |

## Physical topology

| Endpoint A | Endpoint B | Protocol |
|---|---|---|
| dc1-border:eth1 | dc1-spine1:eth1 | ospf |
| dc1-border:eth2 | dc1-spine2:eth1 | ospf |
| dc1-spine1:eth2 | dc1-leaf1:eth1 | ospf |
| dc1-spine1:eth3 | dc1-leaf2:eth1 | ospf |
| dc1-spine2:eth2 | dc1-leaf1:eth2 | ospf |
| dc1-spine2:eth3 | dc1-leaf2:eth2 | ospf |
| dc1-border2:eth1 | dc1-spine1:eth4 | ospf |
| dc1-border2:eth2 | dc1-spine2:eth4 | ospf |
| dc2-border:eth1 | dc2-spine1:eth1 | ospf |
| dc2-border:eth2 | dc2-spine2:eth1 | ospf |
| dc2-spine1:eth2 | dc2-leaf1:eth1 | ospf |
| dc2-spine1:eth3 | dc2-leaf2:eth1 | ospf |
| dc2-spine2:eth2 | dc2-leaf1:eth2 | ospf |
| dc2-spine2:eth3 | dc2-leaf2:eth2 | ospf |
| dc2-border2:eth1 | dc2-spine1:eth4 | ospf |
| dc2-border2:eth2 | dc2-spine2:eth4 | ospf |
| dc1-border:eth3 | dc2-border:eth3 | bgp |
| dc1-border2:eth3 | dc2-border2:eth3 | bgp |
