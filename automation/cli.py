import argparse
import json
import sys
from pathlib import Path

from .netlab.inventory import load_inventory
from .netlab.generate import generate_configs
from .netlab.runtime import health_check
from .netlab.backup import backup_configs
from .netlab.failure import failure_test


def main():
    parser = argparse.ArgumentParser(
        description="Multi-site network automation toolkit"
    )

    parser.add_argument("--output", type=Path)

    sub = parser.add_subparsers(
        dest="command", required=True
    )

    sub.add_parser("inventory")
    sub.add_parser("generate")
    sub.add_parser("health")
    sub.add_parser("backup")

    failure = sub.add_parser("failure")
    failure.add_argument("--node", required=True)
    failure.add_argument("--interface", required=True)
    failure.add_argument("--confirm", action="store_true")

    args = parser.parse_args()
    inventory = load_inventory()

    if args.command == "inventory":
        result = {
            "healthy": True,
            "routers": len(inventory["nodes"]),
            "links": len(inventory["links"]),
            "ospf_adjacencies": sum(
                len(n["ospf_neighbors"])
                for n in inventory["nodes"].values()
            ) // 2
        }

    elif args.command == "generate":
        files = generate_configs(inventory)

        result = {
            "healthy": True,
            "generated": len(files),
            "files": [str(p) for p in files]
        }

    elif args.command == "health":
        result = health_check(inventory)

    elif args.command == "backup":
        result = backup_configs(inventory)

    else:
        result = failure_test(
            inventory,
            args.node,
            args.interface,
            args.confirm
        )

    text = json.dumps(result, indent=2)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n")

    print(text)

    return 0 if result.get("healthy", True) else 1


if __name__ == "__main__":
    sys.exit(main())
