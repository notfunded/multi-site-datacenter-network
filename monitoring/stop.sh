#!/usr/bin/env bash
set -euo pipefail

if [[ "$EUID" -ne 0 ]]; then
    echo "Run with sudo."
    exit 1
fi

for container in netlab-prometheus netlab-grafana; do
    if docker container inspect "$container" >/dev/null 2>&1; then
        docker stop "$container"
    fi
done

if systemctl is-active --quiet netlab-exporter; then
    systemctl stop netlab-exporter
fi

echo "Monitoring stopped. Persistent data retained."
