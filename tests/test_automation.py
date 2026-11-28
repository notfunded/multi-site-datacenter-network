import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def cli(*args):
    result = subprocess.run(
        [sys.executable, "-m", "automation.cli", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


def test_inventory_health():
    assert cli("inventory")["healthy"] is True


@pytest.mark.parametrize("field,expected", [
    ("routers", 12),
    ("links", 18),
    ("ospf_adjacencies", 16),
])
def test_inventory_dimensions(field, expected):
    assert cli("inventory")[field] == expected


@pytest.fixture(scope="module")
def generated():
    result = cli("generate")
    assert result["healthy"] is True
    return [Path(p) for p in result["files"]]


def test_generated_count(generated):
    assert len(generated) == 12


def test_generated_files_exist(generated):
    assert all(p.is_file() for p in generated)


def test_unique_router_configs(generated):
    assert len({p.parent.name for p in generated}) == 12


def test_all_configs_have_ospf(generated):
    for path in generated:
        assert "router ospf" in path.read_text()


def test_border_bgp_configs(generated):
    borders = [
        p for p in generated
        if "border" in p.parent.name
    ]
    assert len(borders) == 4
    for path in borders:
        config = path.read_text()
        assert "router bgp" in config
        assert "remote-as" in config
        assert "route-map" in config
        assert "maximum-prefix" in config


def test_non_border_configs(generated):
    for path in generated:
        if "border" not in path.parent.name:
            assert "router bgp" not in path.read_text()


def test_deterministic_generation(generated):
    before = {p: p.read_bytes() for p in generated}
    cli("generate")
    after = {p: p.read_bytes() for p in generated}
    assert before == after


def test_saved_final_health():
    path = ROOT / "docs/validation/automation-final-health.json"
    data = json.loads(path.read_text())
    assert data["healthy"] is True
    assert len(data["nodes"]) == 12
    assert all(n["healthy"] for n in data["nodes"])
    assert sum(n["ospf_full"] for n in data["nodes"]) == 32
    assert sum(n["bgp_established"] for n in data["nodes"]) == 4


@pytest.mark.parametrize("scenario", ["leaf", "transit"])
def test_saved_failure_evidence(scenario):
    path = ROOT / (
        f"docs/validation/automation-{scenario}-failure.json"
    )
    data = json.loads(path.read_text())
    assert data["baseline_healthy"] is True
    assert data["healthy"] is True
    assert data["recovery"]["recovered"] is True
    assert sum(p["sent"] for p in data["during_failure"]) == 40
    assert sum(p["received"] for p in data["during_failure"]) == 40


def test_backup_comparison_evidence():
    path = ROOT / "docs/validation/automation-backup-second.json"
    data = json.loads(path.read_text())
    assert data["node_count"] == 12
    assert data["previous_snapshot_available"] is True
    assert data["changed_since_previous"] == []
