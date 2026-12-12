"""Verify the offline snapshot shipped with this repository."""

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


ROOT = Path(__file__).resolve().parent


def verify_checksums():
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        path = ROOT / name
        if not path.resolve().is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Invalid checksum path: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch: {name}")


def read_table(resource):
    with (ROOT / resource["path"]).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = [column["name"] for column in resource["schema"]["fields"]]
        if reader.fieldnames != fields:
            raise ValueError(f"Unexpected header: {resource['name']}")
        rows = list(reader)
    if not rows or any(None in row or None in row.values() for row in rows):
        raise ValueError(f"Missing, extra or empty records: {resource['name']}")
    return rows


def verify_storefronts(rows):
    keys = set()
    for row in rows:
        key = tuple(row[name] for name in ("checked_at_utc", "storefront", "app_store_id"))
        if key in keys:
            raise ValueError("Duplicate Apple Lookup observation")
        keys.add(key)
        source = urlsplit(row["source_url"])
        query = parse_qs(source.query)
        if (
            source.scheme != "https"
            or source.hostname != "itunes.apple.com"
            or source.path != "/lookup"
            or query.get("id") != [row["app_store_id"]]
            or query.get("country") != [row["storefront"].lower()]
            or row["http_status"] != "200"
            or row["lookup_status"] not in {"id_returned", "id_not_returned"}
            or bool(row["version"]) != (row["lookup_status"] == "id_returned")
        ):
            raise ValueError(f"Inconsistent Apple Lookup observation: {key}")


def verify_ai_limits(rows):
    payload = json.loads((ROOT / "data/ai-resets/ai-resets.json").read_bytes())
    fields = list(rows[0])
    expected = Counter(
        tuple(row[field] for field in fields)
        for row in rows
    )
    actual = Counter(
        tuple(service if field == "service" else event.get(field) or "" for field in fields)
        for service, data in payload["services"].items()
        for event in data["events"]
    )
    if expected != actual:
        raise ValueError("AI limits CSV and JSON differ")


def main():
    verify_checksums()
    package = json.loads((ROOT / "datapackage.json").read_bytes())
    resources = {resource["name"]: resource for resource in package["resources"]}
    storefronts = read_table(resources["ios-storefronts"])
    ai_limits = read_table(resources["ai-limits"])
    verify_storefronts(storefronts)
    verify_ai_limits(ai_limits)
    print(f"Verified: {len(storefronts)} Apple Lookup observations, {len(ai_limits)} AI limit records.")


if __name__ == "__main__":
    main()

