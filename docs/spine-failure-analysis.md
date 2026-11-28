# Spine Isolation and Restoration

| Router | Sent | Received | Packet loss |
|---|---:|---:|---:|
| dc1-spine1 | 150 | 96 | 36% |
| dc1-spine2 | 150 | 150 | 0% |
| dc2-spine1 | 150 | 150 | 0% |
| dc2-spine2 | 150 | 92 | 38% |

Combined probe delivery: 488/600 (81.33%).

DC1 spine1 experienced significant packet loss after
interface restoration began. This is consistent with
a possible transient forwarding issue, but the root
cause was not independently established.

All four spine routers subsequently recovered their
OSPF adjacencies. Final bidirectional connectivity passed.

Probe delivery is not an exact convergence-time measurement.

[Raw evidence](validation/spine-failure-tests.txt)
