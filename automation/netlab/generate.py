import ipaddress
from pathlib import Path
from .inventory import ROOT


def render_config(name, node, inventory):
    rid = node["loopback"].split("/")[0]

    lines = [
        "frr defaults traditional",
        f"hostname {name}",
        "!",
        "router ospf",
        f" ospf router-id {rid}"
    ]

    for interface in node["interfaces"].values():
        if interface["protocol"] == "ospf":
            network = ipaddress.ip_interface(
                interface["address"]
            ).network
            lines.append(f" network {network} area 0")

    lines += [
        f" network {node['loopback']} area 0",
        " passive-interface lo",
        "!"
    ]

    if not node["bgp_neighbors"]:
        return "\n".join(lines) + "\n"

    local = sorted(
        n["loopback"]
        for n in inventory["nodes"].values()
        if n["site"] == node["site"]
    )

    remote = sorted(
        n["loopback"]
        for n in inventory["nodes"].values()
        if n["site"] != node["site"]
    )

    for label, prefixes in [
        ("LOCAL-LOOPBACKS", local),
        ("REMOTE-LOOPBACKS", remote)
    ]:
        for i, prefix in enumerate(prefixes, 1):
            lines.append(
                f"ip prefix-list {label} seq {i*10} permit {prefix}"
            )
        lines.append("!")

    community = 200 if node["role"] == "border2" else 100

    lines += [
        "route-map BGP-EXPORT permit 10",
        " match ip address prefix-list LOCAL-LOOPBACKS",
        f" set community {node['asn']}:{community}",
        "!",
        "route-map BGP-IMPORT permit 10",
        " match ip address prefix-list REMOTE-LOOPBACKS",
        "!",
        "route-map BGP-TO-OSPF permit 10",
        " match ip address prefix-list REMOTE-LOOPBACKS",
        "!",
        f"router bgp {node['asn']}",
        f" bgp router-id {rid}"
    ]

    for peer, info in node["bgp_neighbors"].items():
        lines.append(
            f" neighbor {peer} remote-as {info['remote_as']}"
        )

    lines.append(" address-family ipv4 unicast")

    for prefix in local:
        lines.append(f"  network {prefix}")

    for peer in node["bgp_neighbors"]:
        lines += [
            f"  neighbor {peer} activate",
            f"  neighbor {peer} route-map BGP-IMPORT in",
            f"  neighbor {peer} route-map BGP-EXPORT out",
            f"  neighbor {peer} send-community standard",
            f"  neighbor {peer} maximum-prefix 10"
        ]

    lines += [
        " exit-address-family",
        "!",
        "router ospf",
        " redistribute bgp route-map BGP-TO-OSPF",
        "!"
    ]

    return "\n".join(lines) + "\n"


def generate_configs(inventory, output=None):
    output = Path(output or ROOT / "automation/generated")
    output.mkdir(parents=True, exist_ok=True)

    files = []

    for name, node in inventory["nodes"].items():
        folder = output / name
        folder.mkdir(exist_ok=True)
        path = folder / "frr.conf"
        path.write_text(render_config(name, node, inventory))
        files.append(path)

    return files
