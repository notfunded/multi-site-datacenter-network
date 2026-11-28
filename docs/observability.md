# Network Observability

## Architecture

The monitoring stack collects operational data
from the redundant multi-site FRRouting network.

    FRRouting containers
           |
    Python automation toolkit
           |
    Custom Prometheus exporter
           |
        Prometheus
           |
         Grafana

## Components

| Component | Responsibility |
|---|---|
| Python exporter | Collect and expose routing metrics |
| Prometheus | Scrape, store and evaluate metrics |
| Grafana | Visualize network health and routing state |
| Alerting rules | Detect operational degradation |

## Metrics

- Overall network health
- Individual router health
- Expected and established OSPF neighbors
- Established BGP sessions
- Received and advertised BGP prefixes
- BGP input and output queues
- Cross-site packet loss
- Metrics collection duration
- Collection availability

## Monitoring configuration

Prometheus scrapes the exporter every 30 seconds
and evaluates alerting rules every 15 seconds.

The exporter caches results for 10 seconds.

Prometheus retains time-series data for seven days.

Grafana provisions its datasource and dashboard
from version-controlled configuration files.

## Local endpoints

| Service | Endpoint |
|---|---|
| Exporter | http://127.0.0.1:9105/metrics |
| Prometheus | http://127.0.0.1:9090 |
| Grafana | http://127.0.0.1:3000 |

Services bind to the Ubuntu VM loopback interface.

## Failure detection experiment

A controlled leaf uplink failure is used to
validate degraded network metrics, alert evaluation,
redundant forwarding and recovery.

See validation/monitoring-failure-test.txt
for the collected operational evidence.

## Limitations

This is an isolated engineering lab.

The exporter uses privileged local Docker access
to collect router state.

Grafana anonymous viewer access is enabled for
local demonstration purposes.

The monitoring exporter runs as a transient
systemd service and must be restarted after
a VM reboot.

Alert rules are evaluated by Prometheus.
External notification delivery through
Alertmanager is not configured.

Polling intervals limit the precision of
failure detection measurements.

The monitoring stack does not provide
production-grade authentication or high availability.

## Verified monitoring results

| Validation | Result |
|---|---|
| Prometheus target | Up |
| Alert rules loaded | 6 |
| Grafana dashboard panels | 12 |
| Baseline healthy routers | 12/12 |
| Baseline OSPF adjacencies | 16 |
| OSPF adjacencies during failure | 15 |
| Firing alert instances during failure | 5 |
| Connectivity during failure | 10/10 probes |
| Recovered OSPF adjacencies | 16 |
| Post-recovery alerts | 0 |
| Final network health | Healthy |

The controlled failure triggered NetworkDegraded,
RouterUnhealthy and OSPFAdjacencyLost alerts.

All firing alerts cleared after interface restoration.
The sampled cross-site traffic experienced no packet loss.
