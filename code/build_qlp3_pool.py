"""Build qlp2 owed-retry list + qlp3 pool. 27 Dec 2026, after QLP2-retry 128/128.

QLP2 total searched 159/250; 91 MAST-failed stars still owed retry
(qlp2_owed_retry.json, pool order, from qlp2retry_results.json failures).

QLP3 = next 250 from same ranked CVZ M-dwarf reservoir as QLP1/QLP2
(build_qlp_pool.py / build_qlp2_pool.py). Verified reservoir after QLP2
was only 199, so verification window extended top-700 -> top-1000
(rank rad/Tmag; QLP existence via batched MAST Observations,
provenance_name=QLP, >=3 sectors, >=2 sectors>=27; cache updated).
Re-rank rad/Tmag/-n_sectors, assert QLP1+QLP2 reproduced as first
slices, exclude QLP1/QLP2/retry TICs + FP/FA TOIs (fresh TAP query).
Outputs: qlp2_owed_retry.json, qlp3_pool.csv, qlp3_known_toi.csv,
qlp3_pool_report.json. Does NOT launch anything.
"""
import glob, io, json, os, time
import pandas as pd
import requests

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
report = {"cuts": {}}

# --- QLP2 owed retry: qlp2retry failures, in qlp2 pool order ---
q2 = pd.read_csv("qlp2_pool.csv")
res = json.load(open("qlp2retry_results.json"))
owed = [int(t) for t in q2.tid
        if f"TIC{int(t)}" in res
        and res[f"TIC{int(t)}"].get("status") != "ok"]
json.dump(owed, open("qlp2_owed_retry.json", "w"), indent=2)
report["qlp2_owed_retry"] = owed
print("qlp2 owed retry", len(owed), flush=True)

# --- Reconstruct ranked reservoir, verification extended to top 1000 ---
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
print("verification todo", len(todo), flush=True)
if todo:
    from astroquery.mast import Observations
    for i in range(0, len(todo), 200):
        chunk = todo[i:i+200]
        for attempt in range(3):
            try:
                r = Observations.query_criteria(
                    obs_collection="HLSP", provenance_name="QLP",
                    target_name=[str(t) for t in chunk])
                break
            except Exception as e:
                print("QLP query retry", i, type(e).__name__, e, flush=True)
                time.sleep(15)
        else:
            raise RuntimeError(f"QLP verification failed at chunk {i}")
        for t in chunk:
            cache.setdefault(t, [])
        for row in r:
            cache.setdefault(int(row["target_name"]), []).append(
                int(row["sequence_number"]))
        print(f"QLP verified {min(i+200, len(todo))}/{len(todo)}", flush=True)
        json.dump({str(k): sorted(set(v)) for k, v in cache.items()},
                  open("qlp_verification_cache.json", "w"))
        time.sleep(1)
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
assert pool.head(250).tid.tolist() == q1.tid.tolist(), \
    "QLP1 reproduction mismatch - do not trust QLP3 slice"
print("QLP1 ranks 1-250 reproduced exactly", flush=True)

# --- Fresh TOI TAP: exclude FP/FA, known-TOI masking rows ---
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
sql = ("select tid,toi,tfopwg_disp,pl_orbper,pl_orbpererr1,pl_tranmid,"
       "pl_tranmiderr1,pl_trandurh,pl_trandep,st_tmag from toi "
       "where pl_orbper is not null and pl_tranmid is not null")
r = requests.get(TAP, params={"query": sql, "format": "csv"}, timeout=180)
r.raise_for_status()
toi = pd.read_csv(io.StringIO(r.text))
fp_tids = set(toi[toi.tfopwg_disp.isin(["FP", "FA"])].tid.astype(int))

rest = pool[~pool.tid.isin(set(q1.tid))].copy()
report["cuts"]["fp_fa_in_rest"] = sorted(
    int(t) for t in rest.tid if int(t) in fp_tids)
rest = rest[~rest.tid.isin(fp_tids)]
assert rest.head(250).tid.tolist() == q2.tid.tolist(), \
    "QLP2 reproduction mismatch - do not trust QLP3 slice"
print("QLP2 next-250 reproduced exactly", flush=True)

retry_tids = set()
for f in ["qlp1retry_failed.json", "qlp2retry_failed.json"]:
    if os.path.exists(f):
        retry_tids |= set(json.load(open(f)))
prev = set(q1.tid) | set(q2.tid) | retry_tids
rest3 = rest[~rest.tid.isin(prev)].copy()
report["cuts"]["verified_remaining_before_qlp3"] = int(len(rest3))
q3 = rest3.head(250).copy()
assert len(q3) == 250, f"only {len(q3)} verified remaining"
assert not set(q3.tid) & prev
q3.to_csv("qlp3_pool.csv", index=False)
known = toi[toi.tid.isin(set(q3.tid)) &
            ~toi.tfopwg_disp.isin(["FP", "FA"])]
known.to_csv("qlp3_known_toi.csv", index=False)
report["pool_size"] = int(len(q3))
report["pool_tmag_range"] = [float(q3.Tmag.min()), float(q3.Tmag.max())]
report["pool_rad_range"] = [float(q3.rad.min()), float(q3.rad.max())]
report["pool_sectors_median"] = float(q3.n_qlp_sectors.median())
report["pool_sectors_range"] = [int(q3.n_qlp_sectors.min()),
                                int(q3.n_qlp_sectors.max())]
report["pool_faint_13p5_14p5"] = int((q3.Tmag >= 13.5).sum())
report["known_toi_rows_in_pool"] = int(len(known))
report["first_tic"] = int(q3.tid.iloc[0])
report["last_tic"] = int(q3.tid.iloc[-1])
report["verified_reservoir_remaining_after_qlp3"] = int(len(rest3) - 250)
json.dump(report, open("qlp3_pool_report.json", "w"), indent=2)
print(q3[["tid", "Teff", "Tmag", "rad", "n_qlp_sectors"]].head(5).to_string())
print(q3[["tid", "Teff", "Tmag", "rad", "n_qlp_sectors"]].tail(5).to_string())
print(json.dumps({k: v for k, v in report.items()
                  if k != "qlp2_owed_retry"}, indent=2))
