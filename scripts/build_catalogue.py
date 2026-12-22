#!/usr/bin/env python3
"""Validate the schema-backed CICAN EARN catalogue and render the public card array."""
from __future__ import annotations

import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "opportunities.json"
SCHEMA = ROOT / "schemas" / "opportunity.schema.json"
INDEX = ROOT / "index.html"
AUDIT = ROOT / "research" / "catalogue-audit.csv"
QUEUE = ROOT / "research" / "stage3-audit-queue.csv"
PARITY = ROOT / "research" / "catalogue-migration-parity.csv"
START = "/* CICAN_OPPORTUNITIES_START */"
END = "/* CICAN_OPPORTUNITIES_END */"
FOCUS = {"IE", "NG", "GB", "US", "IN", "ZA"}


def fail(message: str) -> None:
    raise SystemExit("CATALOGUE BUILD FAILED: " + message)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def valid_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def valid_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def validate_records(records: list[dict], schema: dict) -> None:
    properties = schema["properties"]
    required = schema["required"]
    ids: list[str] = []
    for position, record in enumerate(records, start=1):
        where = f"record {position}"
        if not isinstance(record, dict):
            fail(f"{where} is not an object")
        missing = [key for key in required if key not in record]
        extra = [key for key in record if key not in properties]
        if missing:
            fail(f"{where} missing required fields: {missing}")
        if extra:
            fail(f"{where} has fields absent from schema: {extra}")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]+", str(record["id"])):
            fail(f"{where} has invalid id {record['id']!r}")
        ids.append(record["id"])
        if record["model"] not in properties["model"]["enum"]:
            fail(f"{record['id']}: invalid model")
        if record["status"] not in properties["status"]["enum"]:
            fail(f"{record['id']}: invalid status")
        if record["evidence_confidence"] not in properties["evidence_confidence"]["enum"]:
            fail(f"{record['id']}: invalid evidence_confidence")
        if not record["categories"] or not isinstance(record["categories"], list):
            fail(f"{record['id']}: categories must be a non-empty list")
        if not valid_url(record["official_url"]):
            fail(f"{record['id']}: invalid official_url")
        age = record["age_minimum"]
        if age is not None and (not isinstance(age, int) or age < 0):
            fail(f"{record['id']}: age_minimum must be integer or null")
        if not isinstance(record["country_evidence"], list):
            fail(f"{record['id']}: country_evidence must be a list")
        evidence_countries = {item.get("country") for item in record["country_evidence"]}
        if evidence_countries != FOCUS:
            fail(f"{record['id']}: country evidence must cover exactly the six focus markets")
        for item in record["country_evidence"]:
            if item.get("status") not in properties["country_evidence"]["items"]["properties"]["status"]["enum"]:
                fail(f"{record['id']}: invalid country evidence status")
            if not valid_url(item.get("source_url")) or not valid_date(item.get("checked_at")):
                fail(f"{record['id']}: invalid country evidence source/date")
        if not isinstance(record["sources"], list) or not record["sources"]:
            fail(f"{record['id']}: at least one source is required")
        for source in record["sources"]:
            if not valid_url(source.get("url")) or not valid_date(source.get("checked_at")):
                fail(f"{record['id']}: invalid source URL/date")
            if source.get("source_type") not in properties["sources"]["items"]["properties"]["source_type"]["enum"]:
                fail(f"{record['id']}: invalid source_type")
        if not valid_date(record["last_verified"]) or not valid_date(record["next_review"]):
            fail(f"{record['id']}: last_verified/next_review must be ISO dates")
        if not isinstance(record["payment_methods"], list):
            fail(f"{record['id']}: payment_methods must be a list")
        if not isinstance(record["risk_flags"], list):
            fail(f"{record['id']}: risk_flags must be a list")
        display = record["display"]
        display_schema = properties["display"]
        if not isinstance(display, dict):
            fail(f"{record['id']}: display must be an object")
        display_missing = [key for key in display_schema["required"] if key not in display]
        display_extra = [key for key in display if key not in display_schema["properties"]]
        if display_missing or display_extra:
            fail(f"{record['id']}: display field mismatch; missing={display_missing}, extra={display_extra}")
        if display["status_type"] not in display_schema["properties"]["status_type"]["enum"]:
            fail(f"{record['id']}: invalid display status_type")
        age_by_country = display["age_by_country"]
        if not isinstance(age_by_country, dict) or any(
            country not in FOCUS or not isinstance(minimum, int) or minimum < 0
            for country, minimum in age_by_country.items()
        ):
            fail(f"{record['id']}: invalid country-specific minimum age data")
        if display["country_mode"] not in display_schema["properties"]["country_mode"]["enum"]:
            fail(f"{record['id']}: invalid display country_mode")
        if not valid_url(display["source_url"]):
            fail(f"{record['id']}: invalid display source_url")
        if not isinstance(display["priority"], (int, float)):
            fail(f"{record['id']}: invalid display priority")
    if len(ids) != len(set(ids)):
        fail("duplicate opportunity IDs in structured data")


def validate_parity(records: list[dict]) -> None:
    ids = {record["id"] for record in records}
    audit_rows = read_csv(AUDIT)
    queue_rows = read_csv(QUEUE)
    parity_rows = read_csv(PARITY)
    audit_ids = {row["id"] for row in audit_rows}
    queue_ids = {row["id"] for row in queue_rows}
    parity_ids = {row["id"] for row in parity_rows}
    if ids != audit_ids:
        fail(f"catalogue/audit ID mismatch; data-only={sorted(ids-audit_ids)}, audit-only={sorted(audit_ids-ids)}")
    if ids != queue_ids:
        fail(f"catalogue/Stage 3 queue ID mismatch; data-only={sorted(ids-queue_ids)}, queue-only={sorted(queue_ids-ids)}")
    if ids != parity_ids:
        fail(f"catalogue/parity ID mismatch; data-only={sorted(ids-parity_ids)}, parity-only={sorted(parity_ids-ids)}")
    pending = [row["id"] for row in queue_rows if not row["stage3_status"].startswith("reviewed-")]
    if pending:
        fail(f"Stage 3 audit queue still has unreviewed records: {pending}")
    records_by_id = {record["id"]: record for record in records}
    for row in parity_rows:
        record = records_by_id[row["id"]]
        display = record["display"]
        checks = {
            "name": record["name"],
            "category": display["category"],
            "official_url": record["official_url"],
            "priority": str(display["priority"]),
            "status_type": display["status_type"],
            "reviewed_date": record["last_verified"],
        }
        for field, expected in checks.items():
            if row[field] != expected:
                fail(f"{row['id']}: migration parity mismatch in {field}: {row[field]!r} != {expected!r}")



def validate_filter_regressions(records: list[dict]) -> None:
    by_id = {record["id"]: record for record in records}

    def country_matches(record: dict, country: str) -> bool:
        display = record["display"]
        if country in display["excluded_countries"]:
            return False
        uncertain = {"live_check", "check", "global_signup", "broad_marketplace"}
        return country in display["country_codes"] or display["country_mode"] in uncertain

    def evidence_matches(record: dict, evidence: str, country: str | None = None) -> bool:
        display = record["display"]
        mode = display["country_mode"]
        if evidence == "confirmed":
            return mode == "confirmed" and (
                country in display["country_codes"] if country else bool(display["country_codes"])
            )
        if evidence == "check":
            return mode in {"live_check", "check", "limited"}
        if evidence == "broad":
            return mode in {"broad_marketplace", "global_signup"}
        return True

    def minimum_age(record: dict, country: str | None = None) -> int:
        display = record["display"]
        if country and country in display["age_by_country"]:
            return display["age_by_country"][country]
        if record["age_minimum"] is not None:
            return record["age_minimum"]
        return 16 if display["age"].startswith("16+") else 18

    required = {
        "superprof": by_id.get("superprof"),
        "redclive": by_id.get("redclive"),
        "tiktok-creator-monetisation": by_id.get("tiktok-creator-monetisation"),
        "upwork": by_id.get("upwork"),
        "prolific": by_id.get("prolific"),
    }
    missing = [key for key, value in required.items() if value is None]
    if missing:
        fail(f"filter regression fixtures missing: {missing}")
    superprof = required["superprof"]
    expected_age = {"IE": 18, "NG": 18, "GB": 18, "US": 16, "IN": 13, "ZA": 16}
    for country, expected in expected_age.items():
        if minimum_age(superprof, country) != expected:
            fail(f"Superprof age filter regression for {country}")
    if minimum_age(superprof, "IE") <= 17 or minimum_age(superprof, "US") > 17:
        fail("Superprof 16–17 age filter must differ between Ireland and US")
    if not country_matches(required["redclive"], "IE") or country_matches(required["redclive"], "NG"):
        fail("Ireland-only country filter regression for RED C Live")
    tiktok = required["tiktok-creator-monetisation"]
    if evidence_matches(tiktok, "confirmed", "UK") or not evidence_matches(tiktok, "check", "UK"):
        fail("feature-dependent TikTok evidence filter regression")
    if not evidence_matches(required["upwork"], "broad") or not evidence_matches(required["prolific"], "confirmed", "IE"):
        fail("broad/confirmed evidence filter regression")


def validate_inline_javascript(html: str) -> None:
    node = shutil.which("node")
    if not node:
        print("Node.js not found; skipped inline JavaScript syntax check.")
        return
    blocks = re.findall(r"<script\\b([^>]*)>([\\s\\S]*?)</script>", html, flags=re.IGNORECASE)
    checked = 0
    for attributes, body in blocks:
        if "application/ld+json" in attributes.lower() or not body.strip():
            continue
        with tempfile.TemporaryDirectory() as directory:
            script_path = Path(directory) / "inline-script.js"
            script_path.write_text(body, encoding="utf-8")
            result = subprocess.run([node, "--check", str(script_path)], capture_output=True, text=True)
            if result.returncode:
                fail("inline JavaScript syntax error: " + result.stderr.strip())
            checked += 1
    print(f"Inline JavaScript syntax check passed ({checked} script block(s)).")

def render_cards(records: list[dict]) -> str:
    cards = []
    for record in records:
        display = record["display"]
        card = {
            "id": record["id"],
            "name": record["name"],
            "initials": display["initials"],
            "cat": display["category"],
            "desc": display["description"],
            "pay": display["short_pay"],
            "methods": record["payment_methods"],
            "countries": display["country_codes"],
            "excludedCountries": display["excluded_countries"],
            "countryMode": display["country_mode"],
            "countryNote": record["payment_country_limits"],
            "status": display["status_label"],
            "statusType": display["status_type"],
            "minAge": record["age_minimum"],
            "age": display["age"],
            "ageByCountry": display["age_by_country"],
            "level": display["level"],
            "tags": display["tags"],
            "mobile": display["mobile"],
            "rate": display["rate"],
            "link": record["official_url"],
            "source": display["source_url"],
            "catLabel": display["category_label"],
            "priority": display["priority"],
        }
        cards.append(card)
    rendered = json.dumps(cards, ensure_ascii=False, indent=2)
    return rendered.replace("</", "<\\/")


def main() -> None:
    try:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        records = json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"could not read schema/data: {error}")
    if not isinstance(records, list) or not records:
        fail("data/opportunities.json must contain a non-empty array")
    validate_records(records, schema)
    validate_parity(records)
    validate_filter_regressions(records)

    html = INDEX.read_text(encoding="utf-8")
    has_start = START in html
    has_end = END in html
    if has_start != has_end:
        fail("only one catalogue generation marker is present")
    if has_start:
        start_at = html.index(START) + len(START)
        end_at = html.index(END, start_at)
        if end_at < start_at:
            fail("catalogue generation markers are out of order")
        output = html[:start_at] + "\n" + render_cards(records) + "\n" + html[end_at:]
        validate_inline_javascript(output)
        INDEX.write_text(output, encoding="utf-8")
        generated_ids = re.findall(r'"id":\s*"([^"]+)"', output[start_at:start_at + len(render_cards(records)) + 100])
        if len(generated_ids) != len(records) or len(set(generated_ids)) != len(records):
            fail("generated HTML card IDs do not match structured data")
        print(f"Built {len(records)} catalogue cards; schema, country evidence, sources, audit, queue and parity checks passed.")
    else:
        validate_inline_javascript(html)
        print(f"Validated {len(records)} structured records and migration parity; HTML generation markers not installed yet.")


if __name__ == "__main__":
    main()
