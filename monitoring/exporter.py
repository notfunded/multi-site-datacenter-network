"""Prometheus exporter for the multi-site FRR network."""

import json
import subprocess
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

ROOT = Path(__file__).resolve().parents[1]
LOCK = Lock()
CACHE = ""
LAST_COLLECTION = 0
CACHE_SECONDS = 10


def metric(name, value, labels=None):
    suffix = ""
    if labels:
        pairs = []
        for key, value_label in labels.items():
            escaped = str(value_label).replace(
                "\\", "\\\\"
            ).replace('"', '\\"').replace("\n", "\\n")
            pairs.append(f'{key}="{escaped}"')
        suffix = "{" + ",".join(pairs) + "}"
    return f"{name}{suffix} {value}"


def collect():
    started = time.monotonic()

    result = subprocess.run(
        [sys.executable, "-m", "automation.cli", "health"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=25,
    )

    # A degraded network can return a nonzero exit code
    # while still providing valid health JSON.
    data = json.loads(result.stdout)

    lines = [
        "# TYPE netlab_collection_success gauge",
        metric("netlab_collection_success", 1),
        "# TYPE netlab_network_healthy gauge",
        metric("netlab_network_healthy", int(data["healthy"])),
    ]

    nodes = data["nodes"]

    lines.extend([
        metric("netlab_router_count", len(nodes)),
        metric(
            "netlab_healthy_router_count",
            sum(n["healthy"] for n in nodes),
        ),
        metric(
            "netlab_ospf_adjacencies",
            sum(n["ospf_full"] for n in nodes) / 2,
        ),
        metric(
            "netlab_bgp_sessions",
            sum(n["bgp_established"] for n in nodes) / 2,
        ),
    ])

    for node in nodes:
        labels = {"node": node["node"]}
        lines.extend([
            metric("netlab_router_healthy",
                   int(node["healthy"]), labels),
            metric("netlab_ospf_full",
                   node["ospf_full"], labels),
            metric("netlab_ospf_expected",
                   node["ospf_expected"], labels),
            metric("netlab_bgp_established",
                   node["bgp_established"], labels),
            metric("netlab_bgp_expected",
                   node["bgp_expected"], labels),
        ])

        for peer, state in node.get("bgp_peers", {}).items():
            peer_labels = {**labels, "peer": peer}
            lines.extend([
                metric("netlab_bgp_peer_up",
                       int(state["established"]), peer_labels),
                metric("netlab_bgp_prefixes_received",
                       state["received"], peer_labels),
                metric("netlab_bgp_prefixes_sent",
                       state["sent"], peer_labels),
                metric("netlab_bgp_in_queue",
                       state["in_queue"], peer_labels),
                metric("netlab_bgp_out_queue",
                       state["out_queue"], peer_labels),
            ])

    for probe in data["probes"]:
        labels = {
            "source": probe["source"],
            "destination": probe["destination"],
        }
        lines.extend([
            metric("netlab_probe_loss_percent",
                   probe["loss_percent"], labels),
            metric("netlab_probe_healthy",
                   int(probe["healthy"]), labels),
        ])

    lines.append(metric(
        "netlab_collection_duration_seconds",
        round(time.monotonic() - started, 3),
    ))

    return "\n".join(lines) + "\n"


def get_metrics():
    global CACHE, LAST_COLLECTION

    with LOCK:
        if time.monotonic() - LAST_COLLECTION >= CACHE_SECONDS:
            try:
                CACHE = collect()
            except Exception as exc:
                print(f"Collection error: {exc}", flush=True)
                CACHE = "netlab_collection_success 0\n"
            LAST_COLLECTION = time.monotonic()

        return CACHE


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/metrics":
            self.send_error(404)
            return

        body = get_metrics().encode()
        self.send_response(200)
        self.send_header(
            "Content-Type",
            "text/plain; version=0.0.4"
        )
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(
        ("127.0.0.1", 9105), Handler
    )
    print("Network exporter listening on port 9105", flush=True)
    server.serve_forever()
