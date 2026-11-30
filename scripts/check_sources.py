
import json
import sys
import urllib.request
from pathlib import Path

root = Path(__file__).resolve().parent.parent
config_path = root / "configuration.json"

config = json.loads(
    config_path.read_text(encoding="utf-8")
)

sources = config.get("sources", [])
failed = []

if not sources:
    sys.exit("No blocklist sources configured.")

for source in sources:
    name = source.get("name", "Unknown")
    location = source["source"]

    try:
        if location.startswith(("https://", "http://")):
            request = urllib.request.Request(
                location,
                headers={
                    "User-Agent": "Westridaz-DNS-List"
                }
            )

            with urllib.request.urlopen(
                request, timeout=30
            ) as response:
                if not response.read(1):
                    raise ValueError("Empty remote source")

                print(f"OK: {name} ({response.status})")

        else:
            path = root / location

            if not path.is_file():
                raise FileNotFoundError(location)

            if path.stat().st_size == 0:
                raise ValueError("Empty local source")

            print(f"OK: {name} (local file)")

    except Exception as error:
        print(f"::error::{name}: {error}")
        failed.append(name)

if failed:
    print(f"Failed sources: {len(failed)}")
    sys.exit(1)

print(f"All {len(sources)} sources are accessible.")
