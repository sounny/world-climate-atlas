#!/usr/bin/env python3
"""
run_world_batch.py - Resume-safe parallel batch driver for all 252 land
countries and territories (excludes XCA Caspian Sea; merges ESH into MAR).

Usage:
  python scripts/run_world_batch.py --codes MAR,VAT,FRA,FJI,ATA --workers 3
  python scripts/run_world_batch.py --workers 4 --skip-existing
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

REPO_ROOT = SCRIPT_DIR.parent
LC_COUNTRIES_FILE = Path(r"G:\My Drive\Muse Shadow\workspace\landcover-maps\countries_full.txt")
OUT_FULL_DIR = REPO_ROOT / "outputs_full"
EXCLUDE_CODES = {"XCA"}  # Caspian Sea water body


def load_all_codes() -> list[str]:
    codes = []
    for line in LC_COUNTRIES_FILE.read_text(encoding="utf-8").splitlines():
        c = line.strip().upper()
        if not c or c.startswith("#") or c in EXCLUDE_CODES:
            continue
        codes.append(c)
    return codes


def _worker(args: tuple[str, bool]) -> dict:
    iso3, skip_existing = args
    try:
        import build_country as bc
        return bc.process_country(iso3, skip_existing=skip_existing)
    except Exception as exc:
        return {
            "iso3": iso3,
            "status": "error",
            "error": f"{type(exc).__name__}: {exc}",
            "traceback": traceback.format_exc()[-1000:],
        }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--codes", type=str, default="", help="Comma-separated ISO3 subset")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--skip-existing", action="store_true")
    args = ap.parse_args()

    if args.codes:
        codes = [c.strip().upper() for c in args.codes.split(",") if c.strip()]
    else:
        codes = load_all_codes()
    if args.limit > 0:
        codes = codes[: args.limit]

    OUT_FULL_DIR.mkdir(parents=True, exist_ok=True)
    log_path = OUT_FULL_DIR / "_batch_log.jsonl"
    fail_path = OUT_FULL_DIR / "_failures.json"

    print(f"[BATCH] Starting {len(codes)} countries with {args.workers} workers (skip_existing={args.skip_existing})", flush=True)
    t0 = time.time()
    ok = skipped = no_chelsa = err = 0
    failures = []

    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = {pool.submit(_worker, (c, args.skip_existing)): c for c in codes}
        done_n = 0
        for fut in as_completed(futs):
            done_n += 1
            res = fut.result()
            st = res.get("status")
            if st == "ok":
                ok += 1
            elif st == "skipped":
                skipped += 1
            elif st == "no_chelsa":
                no_chelsa += 1
            else:
                err += 1
                failures.append(res)

            elapsed = time.time() - t0
            rate = done_n / max(elapsed, 0.1)
            eta_s = (len(codes) - done_n) / max(rate, 1e-6)
            extra = ""
            if st == "ok":
                extra = f" | {res['name']} [{res['tier']}] {res['bio1_mean']}C {res['bio12_mean']}mm cities={res['cities']}"
            elif st == "error":
                extra = f" | ERR: {res.get('error', '')[:120]}"
            print(f"[{done_n:3d}/{len(codes)}] {res['iso3']:4s} {st:9s}{extra} (elapsed {elapsed:.0f}s, ETA {eta_s:.0f}s)", flush=True)

            with log_path.open("a", encoding="utf-8") as lf:
                lf.write(json.dumps(res) + "\n")

    fail_path.write_text(json.dumps(failures, indent=2), encoding="utf-8")
    total_s = time.time() - t0
    print(f"[DONE] ok={ok}, skipped={skipped}, no_chelsa={no_chelsa}, err={err} in {total_s:.1f}s", flush=True)
    if failures:
        print(f"[WARN] Failures saved to {fail_path}", flush=True)


if __name__ == "__main__":
    main()
