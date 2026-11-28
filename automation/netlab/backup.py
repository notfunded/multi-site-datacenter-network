import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from .runtime import vty
from .inventory import ROOT


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def normalize_config(text):
    return "\n".join(
        line.rstrip()
        for line in text.splitlines()
        if line.strip()
        and not line.startswith("Building configuration")
        and not line.startswith("Current configuration")
    ) + "\n"


def backup_configs(inventory, directory=None):
    base = Path(directory or ROOT / "automation/backups")
    base.mkdir(parents=True, exist_ok=True)

    previous = sorted(base.glob("*/manifest.json"))

    old = (
        json.loads(previous[-1].read_text())["hashes"]
        if previous else {}
    )

    stamp = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%S%fZ"
    )

    output = base / stamp
    output.mkdir()

    hashes = {}
    changed = []

    for node in inventory["nodes"]:
        config = normalize_config(
            vty(inventory, node, "show running-config")
        )

        if "hostname" not in config:
            raise RuntimeError(f"Invalid backup: {node}")

        (output / f"{node}.conf").write_text(config)

        hashes[node] = digest(config)

        if node in old and old[node] != hashes[node]:
            changed.append(node)

    manifest = {
        "timestamp": stamp,
        "node_count": len(hashes),
        "hashes": hashes,
        "changed_since_previous": changed,
        "previous_snapshot_available": bool(old)
    }

    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n"
    )

    return manifest
