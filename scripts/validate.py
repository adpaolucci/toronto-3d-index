#!/usr/bin/env python3
"""Validate all Toronto 3D Index YAML entries against schema and integrity rules."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema" / "entry.schema.json"
CATEGORIES_PATH = ROOT / "data" / "categories.yaml"
ENTRIES_DIR = ROOT / "data" / "entries"

TRACKING_PARAMS_PREFIX = ("utm_", "fbclid", "gclid", "mc_cid", "mc_eid")


def canonicalize_url(raw: str) -> str:
    """Normalize a URL for duplicate detection (lowercase host, strip www, trailing slash, tracking params)."""
    parsed = urllib.parse.urlsplit(raw.strip())
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = parsed.path.rstrip("/") or "/"
    query_items = [
        (k, v)
        for k, v in urllib.parse.parse_qsl(parsed.query, keep_blank_values=False)
        if not k.lower().startswith(TRACKING_PARAMS_PREFIX)
    ]
    query_items.sort()
    query = urllib.parse.urlencode(query_items)
    return urllib.parse.urlunsplit(("https", host, path, query, ""))


def parse_iso_date(value: str, label: str, path: Path) -> dt.date | None:
    try:
        return dt.date.fromisoformat(value)
    except ValueError:
        print(f"ERROR [{path.relative_to(ROOT)}]: invalid {label} date '{value}'")
        return None


def probe_url(url: str, timeout: float = 10.0) -> tuple[int | None, str]:
    """Perform a polite HTTP check; returns (status_code_or_None, message)."""
    headers = {"User-Agent": "toronto-3d-index-link-checker/1.0 (+https://github.com/adpaolucci/toronto-3d-index)"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, "ok"
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 406):
                continue
            return exc.code, str(exc.reason)
        except Exception as exc:  # noqa: BLE001
            if method == "HEAD":
                continue
            return None, str(exc)
    return None, "unreachable"


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate toronto-3d-index entries.")
    parser.add_argument(
        "--check-urls",
        action="store_true",
        help="Optionally probe primary URLs over HTTP (reports warnings without failing on bot-blocks).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=10.0,
        help="HTTP timeout in seconds when --check-urls is enabled.",
    )
    args = parser.parse_args()

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)

    categories_data = yaml.safe_load(CATEGORIES_PATH.read_text(encoding="utf-8"))
    valid_categories = {cat["id"] for cat in categories_data["categories"]}

    entry_files = sorted(ENTRIES_DIR.rglob("*.yaml"))
    if not entry_files:
        print("ERROR: no entry YAML files found under data/entries/")
        return 1

    today = dt.date.today()
    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: dict[str, Path] = {}
    seen_urls: dict[str, tuple[str, Path]] = {}

    for path in entry_files:
        rel = path.relative_to(ROOT)
        try:
            entry = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"[{rel}] YAML parse error: {exc}")
            continue

        if not isinstance(entry, dict):
            errors.append(f"[{rel}] entry root must be a YAML mapping")
            continue

        for err in sorted(validator.iter_errors(entry), key=lambda e: list(e.path)):
            loc = ".".join(str(p) for p in err.path) or "<root>"
            errors.append(f"[{rel}] schema violation at {loc}: {err.message}")

        entry_id = entry.get("id")
        category = entry.get("category")

        if entry_id and entry_id != path.stem:
            errors.append(f"[{rel}] id '{entry_id}' does not match filename stem '{path.stem}'")

        if category and category not in valid_categories:
            errors.append(f"[{rel}] unknown category '{category}'")

        if category and path.parent.name != category:
            errors.append(
                f"[{rel}] category '{category}' does not match parent directory '{path.parent.name}'"
            )

        if entry_id:
            if entry_id in seen_ids:
                errors.append(
                    f"[{rel}] duplicate id '{entry_id}' (already used in {seen_ids[entry_id].relative_to(ROOT)})"
                )
            else:
                seen_ids[entry_id] = path

        primary_url = entry.get("url")
        if isinstance(primary_url, str) and primary_url:
            canon = canonicalize_url(primary_url)
            if canon in seen_urls:
                prev_id, prev_path = seen_urls[canon]
                errors.append(
                    f"[{rel}] duplicate canonical url '{canon}' (matches '{prev_id}' in {prev_path.relative_to(ROOT)})"
                )
            else:
                seen_urls[canon] = (str(entry_id), path)

            if primary_url.startswith("http://"):
                warnings.append(f"[{rel}] primary url uses http:// rather than https://: {primary_url}")

            if args.check_urls:
                status, reason = probe_url(primary_url, timeout=args.timeout)
                if status is None or status >= 400:
                    warnings.append(f"[{rel}] URL check returned {status or 'ERR'} ({reason}): {primary_url}")

        # Date sanity checks
        last_verified_raw = entry.get("last_verified")
        if isinstance(last_verified_raw, str):
            lv = parse_iso_date(last_verified_raw, "last_verified", path)
            if lv is None:
                errors.append(f"[{rel}] invalid last_verified '{last_verified_raw}'")
            elif lv > today + dt.timedelta(days=1):
                errors.append(f"[{rel}] last_verified '{lv}' is in the future")
            elif (today - lv).days > 365:
                warnings.append(f"[{rel}] last_verified '{lv}' is over 365 days old; consider re-verifying")

        provenance = entry.get("provenance")
        if isinstance(provenance, dict):
            added_raw = provenance.get("added_date")
            if isinstance(added_raw, str):
                ad = parse_iso_date(added_raw, "provenance.added_date", path)
                if ad is None:
                    errors.append(f"[{rel}] invalid provenance.added_date '{added_raw}'")
                elif ad > today + dt.timedelta(days=1):
                    errors.append(f"[{rel}] provenance.added_date '{ad}' is in the future")

        # Check placeholder text
        raw_text = path.read_text(encoding="utf-8")
        for needle in ("TODO", "TBD", "FIXME", "example.com"):
            if needle in raw_text:
                warnings.append(f"[{rel}] contains potential placeholder token '{needle}'")

    # Flag unexpected top-level directories under data/entries/
    for child in sorted(ENTRIES_DIR.iterdir()):
        if child.is_dir() and child.name not in valid_categories:
            errors.append(f"[{child.relative_to(ROOT)}] directory is not a valid category ID")

    for w in warnings:
        print(f"WARN  {w}")

    if errors:
        for e in errors:
            print(f"ERROR {e}")
        print(f"\nValidation FAILED: {len(errors)} error(s), {len(warnings)} warning(s) across {len(entry_files)} entries.")
        return 1

    print(f"Validation PASSED: {len(entry_files)} entries across {len(valid_categories)} categories ({len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
