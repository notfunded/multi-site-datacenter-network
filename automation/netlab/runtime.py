import subprocess
import json
import re
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor


def timestamp():
    return datetime.now(timezone.utc).isoformat()


def run_command(args, timeout=30, check=True):
    return subprocess.run(
        args,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=check
    )


def docker(inventory, node, *args, timeout=30, check=True):
    if node not in inventory["nodes"]:
        raise ValueError(f"Unknown node: {node}")

    container = f"clab-{inventory['lab']}-{node}"

    return run_command(
        ["docker", "exec", container, *args],
        timeout=timeout,
        check=check
    )


def vty(inventory, node, command):
    return docker(
        inventory, node, "vtysh", "-c", command
    ).stdout


def parse_ospf(text):
    return {
        fields[0]
        for line in text.splitlines()
        if len(fields := line.split()) >= 3
        and fields[2].startswith("Full")
    }


def parse_bgp(text):
    peers = {}

    for line in text.splitlines():
        fields = line.split()

        if len(fields) < 11:
            continue

        if not re.fullmatch(r"\d+\.\d+\.\d+\.\d+", fields[0]):
            continue

        peers[fields[0]] = {
            "established": fields[9].isdigit(),
            "received": int(fields[9]) if fields[9].isdigit() else 0,
            "sent": int(fields[10]) if fields[10].isdigit() else 0,
            "in_queue": int(fields[6]),
            "out_queue": int(fields[7])
        }

    return peers


def check_node(inventory, name):
    node = inventory["nodes"][name]

    result = {
        "node": name,
        "healthy": False,
        "errors": [],
        "ospf_full": 0,
        "bgp_established": 0,
        "bgp_expected": len(node["bgp_neighbors"]),
        "ospf_expected": len(node["ospf_neighbors"])
    }

    try:
        config = docker(
            inventory, name, "vtysh", "-C",
            "-f", "/etc/frr/frr.conf",
            check=False
        )

        if config.returncode:
            result["errors"].append("Configuration validation failed")

        ospf = parse_ospf(
            vty(inventory, name, "show ip ospf neighbor")
        )

        result["ospf_full"] = len(ospf)
        expected = set(node["ospf_neighbors"])

        if ospf != expected:
            result["errors"].append(
                f"OSPF missing={sorted(expected-ospf)} "
                f"unexpected={sorted(ospf-expected)}"
            )

        if node["bgp_neighbors"]:
            bgp = parse_bgp(
                vty(inventory, name, "show bgp ipv4 unicast summary")
            )

            result["bgp_peers"] = bgp
            result["bgp_established"] = sum(
                p["established"] for p in bgp.values()
            )

            if set(bgp) != set(node["bgp_neighbors"]):
                result["errors"].append("Unexpected BGP peer inventory")

            for peer, info in node["bgp_neighbors"].items():
                observed = bgp.get(peer, {})

                if not observed.get("established"):
                    result["errors"].append(f"BGP down: {peer}")
                    continue

                expected_count = info["expected_prefixes"]

                if (
                    observed["received"] != expected_count
                    or observed["sent"] != expected_count
                ):
                    result["errors"].append(
                        f"BGP prefix mismatch: {peer}"
                    )

                if observed["in_queue"] or observed["out_queue"]:
                    result["errors"].append(
                        f"BGP nonempty queues: {peer}"
                    )

    except Exception as exc:
        result["errors"].append(str(exc))

    result["healthy"] = not result["errors"]
    return result


def ping(inventory, probe, count=5, interval=0.2):
    result = docker(
        inventory,
        probe["source"],
        "ping", "-c", str(count),
        "-i", str(interval),
        "-I", probe["source_ip"],
        probe["destination"],
        timeout=max(30, count * interval + 20),
        check=False
    )

    match = re.search(
        r"(\d+) packets transmitted, (\d+) packets received, "
        r"([\d.]+)% packet loss",
        result.stdout
    )

    if not match:
        raise RuntimeError(result.stdout + result.stderr)

    sent, received, loss = match.groups()

    return {
        **probe,
        "sent": int(sent),
        "received": int(received),
        "loss_percent": float(loss),
        "healthy": int(sent) == int(received) == count
    }


def health_check(inventory, probes=True):
    with ThreadPoolExecutor(max_workers=4) as executor:
        nodes = list(executor.map(
            lambda name: check_node(inventory, name),
            inventory["nodes"]
        ))

    results = []

    if probes:
        for probe in inventory["probes"]:
            try:
                results.append(ping(inventory, probe))
            except Exception as exc:
                results.append({
                    **probe,
                    "healthy": False,
                    "error": str(exc)
                })

    return {
        "timestamp": timestamp(),
        "healthy": all(
            r["healthy"] for r in nodes + results
        ),
        "nodes": nodes,
        "probes": results
    }
