"""Build qlp4 pool. 29 Dec 2026, after QLP3-retry2 finished 23/23.

QLP4 = remaining 249 verified stars from the same ranked CVZ M-dwarf
reservoir as QLP1/QLP2/QLP3 (verification window top-1000, cache in
qlp_verification_cache.json), with TIC 350095895 first: it failed in
QLP3, QLP3-retry and QLP3-retry2 (MAST errors, never truly searched),
so it is owed another attempt. That makes 250 targets. The 249 new
stars have zero overlap with QLP1/QLP2/QLP3 pools and their retries;
350095895 is the sole deliberate overlap (failed-star retry).
Re-rank rad/Tmag/-n_sectors, assert QLP1+QLP2+QLP3 reproduced as
consecutive slices, exclude FP/FA TOIs (fresh TAP query).
Outputs: qlp4_pool.csv, qlp4_known_toi.csv, qlp4_pool_report.json.
Does NOT launch anything.
"""
import glob, io, json, os, time
import pandas as pd
import requests

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
report = {"cuts": {}}
RETRY_FIRST = 350095895

# --- Reconstruct ranked reservoir (top-1000, all already verified) ---
frames = [pd.read_csv(f"qlp_pool_raw_{n}.csv") for n in
          ["north_bright", "north_faint", "south_bright", "south_faint"]]
pool = pd.concat(frames).drop_duplicates("ID").rename(columns={"ID": "tid"})
report["cuts"]["tic_cvz_criteria"] = int(len(pool))
searched = set()
for f in glob.glob("tls*_results.json"):
    for k in json.load(open(f)):
        searched.add(int(str(k).replace("TIC", "")))
toi_hosts = set()
for f in glob.glob("toi_hosts*.csv"):
    toi_hosts |= set(pd.read_csv(f)["tid"].astype(int))
pool["tid"] = pool["tid"].astype(int)
pool = pool[~pool.tid.isin(searched | toi_hosts)]
report["cuts"]["after_exclude_searched_toi"] = int(len(pool))
pool = pool.sort_values(["rad", "Tmag"], ascending=[True, True]).head(1000).copy()
cache = {int(k): v for k, v in
         json.load(open("qlp_verification_cache.json")).items()}
todo = [int(t) for t in pool.tid if int(t) not in cache]
assert not todo, f"{len(todo)} reservoir stars lack QLP verification"
pool["qlp_sectors"] = pool.tid.map(
    lambda t: ";".join(str(s) for s in sorted(set(cache[int(t)]))))
pool["n_qlp_sectors"] = pool.tid.map(lambda t: len(set(cache[int(t)])))
pool["n_qlp_ge27"] = pool.tid.map(
    lambda t: sum(1 for s in set(cache[int(t)]) if s >= 27))
report["cuts"]["ranked_candidates_verified"] = int(len(pool))
report["cuts"]["qlp_ge3_and_ge27x2"] = int(
    ((pool.n_qlp_sectors >= 3) & (pool.n_qlp_ge27 >= 2)).sum())
pool = pool[(pool.n_qlp_sectors >= 3) & (pool.n_qlp_ge27 >= 2)]
pool = pool.sort_values(["rad", "Tmag", "n_qlp_sectors"],
                        ascending=[True, True, False])
report["cuts"]["ranked_verified"] = int(len(pool))

q1 = pd.read_csv("qlp1_pool.csv")
q2 = pd.read_csv("qlp2_pool.csv")
q3 = pd.read_csv("qlp3_pool.csv")
assert pool.head(250).tid.tolist() == q1.tid.tolist(), \
    "QLP1 reproduction mismatch - do not trust QLP4 slice"
print("QLP1 ranks 1-250 reproduced exactly", flush=True)

# --- Fresh TOI TAP: exclude FP/FA, known-TOI masking rows ---
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
sql = ("select tid,toi,tfopwg_disp,pl_orbper,pl_orbpererr1,pl_tranmid,"
       "pl_tranmiderr1,pl_trandurh,pl_trandep,st_tmag from toi "
       "where pl_orbper is not null and pl_tranmid is not null")
for attempt in range(6):
    try:
        r = requests.get(TAP, params={"query": sql, "format": "csv"},
                         timeout=180)
        r.raise_for_status()
        break
    except Exception as e:
        print("TAP retry", attempt, type(e).__name__, flush=True)
        if attempt == 5:
            raise
        time.sleep(20)
toi = pd.read_csv(io.StringIO(r.text))
fp_tids = set(toi[toi.tfopwg_disp.isin(["FP", "FA"])].tid.astype(int))

rest = pool[~pool.tid.isin(set(q1.tid))].copy()
report["cuts"]["fp_fa_in_rest"] = sorted(
    int(t) for t in rest.tid if int(t) in fp_tids)
rest = rest[~rest.tid.isin(fp_tids)]
assert rest.head(250).tid.tolist() == q2.tid.tolist(), \
    "QLP2 reproduction mismatch - do not trust QLP4 slice"
print("QLP2 next-250 reproduced exactly", flush=True)

retry_tids = set()
for f in ["qlp1retry_failed.json", "qlp2retry_failed.json"]:
    if os.path.exists(f):
        retry_tids |= set(json.load(open(f)))
prev = set(q1.tid) | set(q2.tid) | retry_tids
rest3 = rest[~rest.tid.isin(prev)].copy()
assert rest3.head(250).tid.tolist() == q3.tid.tolist(), \
    "QLP3 reproduction mismatch - do not trust QLP4 slice"
print("QLP3 next-250 reproduced exactly", flush=True)

for f in ["qlp3retry_failed.json", "qlp3retry2_failed.json"]:
    if os.path.exists(f):
        retry_tids |= set(json.load(open(f)))
prev_all = prev | set(q3.tid) | retry_tids
rest4 = rest3[~rest3.tid.isin(prev_all)].copy()
report["cuts"]["verified_remaining_before_qlp4"] = int(len(rest4))
assert len(rest4) == 249, f"expected 249 reservoir stars, got {len(rest4)}"
assert not set(rest4.tid) & prev_all

# --- Prepend owed retry TIC 350095895 (row verbatim from QLP3 pool) ---
retry_row = q3[q3.tid == RETRY_FIRST]
assert len(retry_row) == 1 and RETRY_FIRST not in set(rest4.tid)
q4 = pd.concat([retry_row, rest4], ignore_index=True)
assert len(q4) == 250 and q4.tid.is_unique
overlap = sorted(set(q4.tid) & prev_all)
assert overlap == [RETRY_FIRST], f"unexpected overlap {overlap}"
q4.to_csv("qlp4_pool.csv", index=False)
known = toi[toi.tid.isin(set(q4.tid)) &
            ~toi.tfopwg_disp.isin(["FP", "FA"])]
known.to_csv("qlp4_known_toi.csv", index=False)

new = q4.iloc[1:]
report["pool_size"] = int(len(q4))
report["new_stars"] = int(len(new))
report["retry_first_tic"] = RETRY_FIRST
report["overlap_with_previous_pools"] = overlap
report["pool_tmag_range"] = [float(q4.Tmag.min()), float(q4.Tmag.max())]
report["pool_rad_range"] = [float(q4.rad.min()), float(q4.rad.max())]
report["new_tmag_range"] = [float(new.Tmag.min()), float(new.Tmag.max())]
report["new_rad_range"] = [float(new.rad.min()), float(new.rad.max())]
report["pool_sectors_median"] = float(q4.n_qlp_sectors.median())
report["pool_sectors_range"] = [int(q4.n_qlp_sectors.min()),
                                int(q4.n_qlp_sectors.max())]
report["pool_faint_13p5_14p5"] = int((q4.Tmag >= 13.5).sum())
report["known_toi_rows_in_pool"] = int(len(known))
report["first_tic"] = int(q4.tid.iloc[0])
report["second_tic"] = int(q4.tid.iloc[1])
report["last_tic"] = int(q4.tid.iloc[-1])
report["verified_reservoir_remaining_after_qlp4"] = int(len(rest4) - 249)
json.dump(report, open("qlp4_pool_report.json", "w"), indent=2)
print(q4[["tid", "Teff", "Tmag", "rad", "n_qlp_sectors"]].head(5).to_string())
print(q4[["tid", "Teff", "Tmag", "rad", "n_qlp_sectors"]].tail(5).to_string())
print(json.dumps(report, indent=2))
