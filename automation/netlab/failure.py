import time

from .runtime import docker, health_check, ping, timestamp


def wait_for_health(inventory, timeout=120):
    started = time.monotonic()

    while True:
        result = health_check(inventory)

        if result["healthy"]:
            return {
                "recovered": True,
                "elapsed_seconds": round(
                    time.monotonic() - started, 3
                ),
                "health": result
            }

        if time.monotonic() - started >= timeout:
            return {
                "recovered": False,
                "elapsed_seconds": round(
                    time.monotonic() - started, 3
                ),
                "health": result
            }

        time.sleep(5)


def failure_test(inventory, node, interface, confirmed=False):
    if not confirmed:
        raise ValueError("Explicit failure-test confirmation required")

    if node not in inventory["nodes"]:
        raise ValueError("Unknown router")

    if interface not in inventory["nodes"][node]["interfaces"]:
        raise ValueError("Interface not in lab inventory")

    baseline = health_check(inventory)

    if not baseline["healthy"]:
        raise RuntimeError("Unhealthy baseline; refusing failure test")

    report = {
        "timestamp": timestamp(),
        "node": node,
        "interface": interface,
        "baseline_healthy": True,
        "during_failure": []
    }

    try:
        docker(
            inventory, node,
            "ip", "link", "set", interface, "down"
        )

        time.sleep(5)

        for probe in inventory["probes"]:
            report["during_failure"].append(
                ping(inventory, probe, count=20)
            )

    finally:
        docker(
            inventory, node,
            "ip", "link", "set", interface, "up"
        )

    report["recovery"] = wait_for_health(inventory)

    report["healthy"] = (
        report["recovery"]["recovered"]
        and all(
            p["healthy"]
            for p in report["during_failure"]
        )
    )

    return report
