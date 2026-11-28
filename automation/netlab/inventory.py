import json
import ipaddress
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "automation/inventory/network.json"


def load_inventory(path=DEFAULT):
    data = json.loads(Path(path).read_text())
    validate_inventory(data)
    return data


def validate_inventory(data):
    nodes = data["nodes"]
    addresses = set()
    endpoints = set()

    if not nodes:
        raise ValueError("Empty inventory")

    for name, node in nodes.items():
        loopback = ipaddress.ip_interface(node["loopback"])

        if loopback.network.prefixlen != 32:
            raise ValueError(f"Invalid loopback: {name}")

        for address in [node["loopback"]] + [
            item["address"]
            for item in node["interfaces"].values()
        ]:
            ip = ipaddress.ip_interface(address).ip

            if ip in addresses:
                raise ValueError(f"Duplicate address: {ip}")

            addresses.add(ip)

    for link in data["links"]:
        a, b = link["a"], link["b"]

        if a == b:
            raise ValueError("Self-connected router")

        interfaces = []

        for side in ("a", "b"):
            name = link[side]
            interface = link[f"{side}_interface"]
            endpoint = (name, interface)

            if endpoint in endpoints:
                raise ValueError(f"Duplicate endpoint: {endpoint}")

            endpoints.add(endpoint)

            info = nodes[name]["interfaces"][interface]

            if info["protocol"] != link["protocol"]:
                raise ValueError("Protocol mismatch")

            interfaces.append(
                ipaddress.ip_interface(info["address"])
            )

        if interfaces[0].network != interfaces[1].network:
            raise ValueError(f"Subnet mismatch: {link}")

        if link["protocol"] == "ospf":
            for local, remote in ((a, b), (b, a)):
                rid = nodes[remote]["loopback"].split("/")[0]

                if rid not in nodes[local]["ospf_neighbors"]:
                    raise ValueError("Missing OSPF neighbor")

        elif link["protocol"] == "bgp":
            for local, remote, address in (
                (a, b, interfaces[1]),
                (b, a, interfaces[0])
            ):
                peer = nodes[local]["bgp_neighbors"][str(address.ip)]

                if peer["remote_as"] != nodes[remote]["asn"]:
                    raise ValueError("BGP ASN mismatch")

        else:
            raise ValueError("Unsupported routing protocol")

    expected = {
        (name, interface)
        for name, node in nodes.items()
        for interface in node["interfaces"]
    }

    if endpoints != expected:
        raise ValueError("Unconnected inventory interfaces")

    return True
