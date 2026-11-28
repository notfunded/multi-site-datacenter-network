#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

ROOT="$PWD"

if [[ "$EUID" -ne 0 ]]; then
    echo "Run with sudo."
    exit 1
fi

python3 -m automation.cli health

if ! systemctl is-active --quiet netlab-exporter; then
    systemd-run \
        --unit=netlab-exporter \
        --property="WorkingDirectory=$ROOT" \
        /usr/bin/python3 "$ROOT/monitoring/exporter.py"
fi

docker volume create netlab-prometheus-data
docker volume create netlab-grafana-data

if docker container inspect netlab-prometheus >/dev/null 2>&1; then
    docker start netlab-prometheus
else
    docker run -d \
        --name netlab-prometheus \
        --network host \
        --restart unless-stopped \
        -v "$ROOT/monitoring/prometheus:/etc/prometheus:ro" \
        -v netlab-prometheus-data:/prometheus \
        prom/prometheus:v2.55.1 \
        --config.file=/etc/prometheus/prometheus.yml \
        --storage.tsdb.path=/prometheus \
        --storage.tsdb.retention.time=7d \
        --web.listen-address=127.0.0.1:9090
fi

if docker container inspect netlab-grafana >/dev/null 2>&1; then
    docker start netlab-grafana
else
    docker run -d \
        --name netlab-grafana \
        --network host \
        --restart unless-stopped \
        -e GF_SERVER_HTTP_ADDR=127.0.0.1 \
        -e GF_AUTH_ANONYMOUS_ENABLED=true \
        -e GF_AUTH_ANONYMOUS_ORG_ROLE=Viewer \
        -v "$ROOT/monitoring/grafana/provisioning:/etc/grafana/provisioning:ro" \
        -v "$ROOT/monitoring/grafana/dashboards:/var/lib/grafana/dashboards:ro" \
        -v netlab-grafana-data:/var/lib/grafana \
        grafana/grafana:11.3.0
fi

echo "Monitoring stack started."
echo "Prometheus: http://127.0.0.1:9090"
echo "Grafana: http://127.0.0.1:3000"
