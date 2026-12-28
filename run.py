"""Run one job folder, or every job: python run.py [jobs/...]"""
import json, sys
from pathlib import Path

SOURCE = [
    {"id": 1, "date": "2026-01-01", "amount": "10", "region": "N", "op": "U"},
    {"id": 1, "date": "2026-01-02", "amount": "15", "region": "N", "op": "U"},
    {"id": 2, "date": "2026-01-02", "amount": "bad", "region": "S", "op": "D"},
    {"id": 3, "date": "2026-01-03", "amount": "30", "region": "S", "op": "I"},
]
TARGET = [
    {"id": 1, "date": "2025-12-31", "amount": "5", "region": "N", "current": True},
    {"id": 2, "date": "2025-12-31", "amount": "20", "region": "S", "current": True},
]
REGIONS = {"N": "North", "S": "South"}


def valid(row):
    return row["amount"].isdigit()


def latest(rows):
    return {r["id"]: r for r in sorted(rows, key=lambda r: r["date"])}


def run(pattern):
    good = [r for r in SOURCE if valid(r)]
    old = {r["id"]: r for r in TARGET}
    if pattern == "full_load":
        return good
    if pattern == "incremental":
        mark = max(r["date"] for r in TARGET)
        return TARGET + [r for r in good if r["date"] > mark]
    if pattern == "scd1":
        return list({**old, **latest(good)}.values())
    if pattern == "scd2":
        new = latest(good)
        history = [{**r, "current": r["id"] not in new} for r in TARGET]
        return history + [{**r, "current": True} for r in new.values()]
    if pattern == "cdc":
        for r in SOURCE:
            if r["op"] == "D":
                old.pop(r["id"], None)
            elif valid(r):
                old[r["id"]] = r
        return list(old.values())
    if pattern == "dedupe":
        return list(latest(good).values())
    if pattern == "aggregate":
        totals = {}
        for r in good:
            totals[r["id"]] = totals.get(r["id"], 0) + int(r["amount"])
        return [{"id": k, "total": v} for k, v in totals.items()]
    if pattern == "lookup":
        return [{**r, "region_name": REGIONS.get(r["region"], "Unknown")} for r in good]
    if pattern == "reject":
        return {"loaded": good, "rejected": [r for r in SOURCE if not valid(r)]}
    if pattern == "reconcile":
        loaded = list(good)
        return {"rows_match": len(SOURCE) == len(loaded), "rejected": len(SOURCE) - len(loaded),
                "loaded_total": sum(int(r["amount"]) for r in loaded)}
    raise ValueError(f"Unknown pattern: {pattern}")


if __name__ == "__main__":
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "jobs")
    files = sorted(root.rglob("job.json"))
    for f in files:
        job = json.loads(f.read_text())
        result = run(job["pattern"])
        if len(files) == 1:
            print(json.dumps(result, indent=2))
    print(f"{len(files)} job(s) succeeded")
