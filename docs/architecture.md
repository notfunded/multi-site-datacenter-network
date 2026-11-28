# Network Architecture

## Redundant multi-site topology

```mermaid
flowchart TB
    subgraph DC1["DC1 - AS 65001 - OSPF Area 0"]
        B1[Border 1]
        B2[Border 2]
        S1[Spine 1]
        S2[Spine 2]
        L1[Leaf 1]
        L2[Leaf 2]

        B1 --- S1
        B1 --- S2
        B2 --- S1
        B2 --- S2
        S1 --- L1
        S1 --- L2
        S2 --- L1
        S2 --- L2
    end

    subgraph DC2["DC2 - AS 65002 - OSPF Area 0"]
        B3[Border 1]
        B4[Border 2]
        S3[Spine 1]
        S4[Spine 2]
        L3[Leaf 1]
        L4[Leaf 2]

        B3 --- S3
        B3 --- S4
        B4 --- S3
        B4 --- S4
        S3 --- L3
        S3 --- L4
        S4 --- L3
        S4 --- L4
    end

    B1 <-->|eBGP Primary| B3
    B2 <-->|eBGP Secondary| B4
```

## Routing architecture

| Component | Design |
|---|---|
| Internal routing | OSPF Area 0 |
| Inter-site routing | eBGP |
| DC1 autonomous system | 65001 |
| DC2 autonomous system | 65002 |
| Internal addressing | 10.1.0.0/16 and 10.2.0.0/16 |
| Router loopbacks | Site-specific /32 addresses |
| Point-to-point links | /30 |
| Primary transit | 10.255.0.0/30 |
| Secondary transit | 10.255.0.4/30 |
| Route filtering | Exact loopback prefix allowlists |
| Route redistribution | Filtered BGP-to-OSPF |
| Forwarding redundancy | ECMP and dual border paths |

## Automation architecture

```mermaid
flowchart LR
    I[JSON Inventory] --> V[Inventory Validation]
    V --> G[Configuration Generator]
    G --> C[FRR Configurations]
    C --> N[Containerlab Network]
    N --> H[Health Checks]
    N --> B[Configuration Backups]
    N --> F[Failure Testing]
    H --> E[Validation Evidence]
    B --> E
    F --> E
    T[Pytest] --> CI[GitHub Actions]
    V --> T
    G --> T
```

## Observability architecture

```mermaid
flowchart LR
    N[12 FRR Routers] --> P[Python Health Collector]
    P --> E[Custom Metrics Exporter]
    E --> M[Prometheus]
    M --> G[Grafana Dashboard]
    M --> A[Alert Evaluation]
```

## Design rationale

Separate OSPF domains limit internal routing scope.
Dual border routers and independent transit links
provide alternative paths between sites.

Explicit BGP prefix allowlists prevent unintended
route advertisements. Communities identify the
advertising border and support policy experiments.

The separate three-router BGP policy lab isolates
traffic engineering experiments from the primary
redundant network.

This is a reproducible virtual engineering lab,
not a production data center deployment.
