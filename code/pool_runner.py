#!/usr/bin/env python3
"""Generic planet-hunt pool runner.
Usage: pool_runner.py <prefix> <stars_json>
Same vetting/gates as pool2 (loop_pipeline.vet_and_analyse, 10+ sector
stars via retry_pipeline.chunked_vet). Checkpoints after every star,
resume-safe, stops + writes CANDIDATE_FOUND.json on a gate-passing candidate.
State/results/heartbeat: <prefix>_state.json etc.
"""
import json, os, sys, time
import loop_pipeline as lp
import retry_pipeline as rp

BASE = os.path.dirname(os.path.abspath(__file__))
PREFIX = sys.argv[1]
STARS_FILE = os.path.join(BASE, sys.argv[2])
STATE_FILE = os.path.join(BASE, f"{PREFIX}_state.json")
RESULTS_FILE = os.path.join(BASE, f"{PREFIX}_results.json")
HEARTBEAT_FILE = os.path.join(BASE, f"{PREFIX}_heartbeat.log")
CANDIDATE_FILE = os.path.join(BASE, "CANDIDATE_FOUND.json")
WALL_CAP_H = 96


def heartbeat(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(HEARTBEAT_FILE, "a") as f:
        f.write(line + "\n")


def load_json(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default


def save_json(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)


def main():
    stars = json.load(open(STARS_FILE))
    toi = set(json.load(open(os.path.join(BASE, "toi_tids.json"))))
    state = load_json(STATE_FILE, {"next_index": 0, "checked": 0,
                                   "candidates": [], "started_epoch": time.time()})
    results = load_json(RESULTS_FILE, {})
    heartbeat(f"{PREFIX.upper()} START next_index={state['next_index']} plan={len(stars)}")
    while state["next_index"] < len(stars):
        if time.time() - state["started_epoch"] > WALL_CAP_H * 3600:
            heartbeat(f"{PREFIX.upper()} WALL CAP {WALL_CAP_H}h reached, stopping")
            return 0
        name = stars[state["next_index"]]
        key = PREFIX + "_" + name.replace("'", "").replace(" ", "_")
        if key in results and str(results[key].get("status", "")).startswith("ok"):
            print(f"skip {name} — already done", flush=True)
            state["next_index"] += 1
            save_json(STATE_FILE, state)
            continue
        r = lp.vet_and_analyse(name, toi)
        if r.get("status") == "skipped_too_big":
            print(f"  {name} big curve -> chunked path", flush=True)
            r = rp.chunked_vet(name, toi)
        results[key] = r
        save_json(RESULTS_FILE, results)
        state["checked"] += 1
        state["next_index"] += 1
        save_json(STATE_FILE, state)
        heartbeat(f"CHECKPOINT {name} -> {r.get('status')} power={r.get('max_power')} candidate={r.get('is_candidate')} ({state['next_index']}/{len(stars)})")
        if r.get("is_candidate"):
            save_json(CANDIDATE_FILE, r)
            heartbeat(f"CANDIDATE FOUND {name} {r}")
            print(f"\n*** CANDIDATE FOUND: {name} ***\n{json.dumps(r, indent=2)}", flush=True)
            return 0
        time.sleep(20)
    heartbeat(f"{PREFIX.upper()} DONE checked={state['checked']} no candidate")
    print(f"{PREFIX.upper()} DONE — no candidate passed all gates.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
