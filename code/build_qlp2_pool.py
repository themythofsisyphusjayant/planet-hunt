"""Build qlp1retry failed list + qlp2 pool. 24 Dec 2026, after QLP1 250/250.

QLP2 = next 250 from the same ranked, QLP-verified CVZ reservoir as QLP1
(build_qlp_pool.py): raw TIC chunks cached as qlp_pool_raw_*.csv,
|eclat|>=75, Teff 2600-3900, logg>=4.1, Tmag 11-14.5, rad<=0.7;
exclude tls*-searched + TOI hosts; rank rad/Tmag, verify top 700 QLP
(qlp_verification_cache.json, >=3 sectors, >=2 sectors>=27), re-rank
rad/Tmag/-n_sectors. QLP1 was ranks 1-250 of that list (reproduced
exactly here as a check); QLP2 is the next 250 after removing QLP1
stars and FP/FA TOIs (fresh TAP query). Reservoir after QLP2:
200 verified ranked stars remain before the top-700 verification
window must be extended / lower |eclat| bands used.

Outputs: qlp1retry_failed.json (19 MAST-failed QLP1 tids, pool order),
qlp2_pool.csv, qlp2_known_toi.csv, qlp2_pool_report.json.
Does NOT launch anything (main session launches; worker launches die).
"""
import glob, io, json, os
import pandas as pd
import requests

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
report = {"cuts": {}}

# --- QLP1 retry list: non-ok results, in qlp1 pool order ---
q1 = pd.read_csv("qlp1_pool.csv")
res = json.load(open("qlp1_results.json"))
failed = [int(t) for t in q1.tid
          if res.get(f"TIC{int(t)}", {}).get("status") != "ok"]
json.dump(failed, open("qlp1retry_failed.json", "w"), indent=2)
report["qlp1retry_failed"] = failed
print("qlp1retry failed", len(failed), failed, flush=True)

# --- Reconstruct ranked verified reservoir exactly as build_qlp_pool.py ---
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
pool = pool.sort_values(["rad", "Tmag"], ascending=[True, True]).head(700).copy()
cache = {int(k): v for k, v in
         json.load(open("qlp_verification_cache.json")).items()}
assert all(int(t) in cache for t in pool.tid), "verification cache incomplete"
pool["qlp_sectors"] = pool.tid.map(
    lambda t: ";".join(str(s) for s in sorted(set(cache[int(t)]))))
pool["n_qlp_sectors"] = pool.tid.map(lambda t: len(set(cache[int(t)])))
pool["n_qlp_ge27"] = pool.tid.map(
    lambda t: sum(1 for s in set(cache[int(t)]) if s >= 27))
pool = pool[(pool.n_qlp_sectors >= 3) & (pool.n_qlp_ge27 >= 2)]
pool = pool.sort_values(["rad", "Tmag", "n_qlp_sectors"],
                        ascending=[True, True, False])
report["cuts"]["ranked_verified"] = int(len(pool))
assert pool.head(250).tid.tolist() == q1.tid.tolist(), \
    "QLP1 reproduction mismatch - do not trust QLP2 slice"
print("QLP1 ranks 1-250 reproduced exactly", flush=True)

rest = pool[~pool.tid.isin(set(q1.tid))].copy()
report["cuts"]["after_remove_qlp1"] = int(len(rest))

# --- Fresh TOI TAP: exclude FP/FA, known-TOI masking rows for QLP2 ---
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
sql = ("select tid,toi,tfopwg_disp,pl_orbper,pl_orbpererr1,pl_tranmid,"
       "pl_tranmiderr1,pl_trandurh,pl_trandep,st_tmag from toi "
       "where pl_orbper is not null and pl_tranmid is not null")
r = requests.get(TAP, params={"query": sql, "format": "csv"}, timeout=180)
r.raise_for_status()
toi = pd.read_csv(io.StringIO(r.text))
fp_tids = set(toi[toi.tfopwg_disp.isin(["FP", "FA"])].tid.astype(int))
report["cuts"]["fp_fa_in_rest"] = sorted(
    int(t) for t in rest.tid if int(t) in fp_tids)
rest = rest[~rest.tid.isin(fp_tids)]
q2 = rest.head(250).copy()
assert len(q2) == 250 and not set(q2.tid) & set(q1.tid)
q2.to_csv("qlp2_pool.csv", index=False)
known = toi[toi.tid.isin(set(q2.tid)) &
            ~toi.tfopwg_disp.isin(["FP", "FA"])]
known.to_csv("qlp2_known_toi.csv", index=False)
report["pool_size"] = int(len(q2))
report["pool_tmag_range"] = [float(q2.Tmag.min()), float(q2.Tmag.max())]
report["pool_rad_range"] = [float(q2.rad.min()), float(q2.rad.max())]
report["pool_sectors_median"] = float(q2.n_qlp_sectors.median())
report["pool_faint_13p5_14p5"] = int((q2.Tmag >= 13.5).sum())
report["known_toi_rows_in_pool"] = int(len(known))
report["verified_reservoir_remaining_after_qlp2"] = int(len(rest) - 250)
json.dump(report, open("qlp2_pool_report.json", "w"), indent=2)
print(q2[["tid", "Teff", "Tmag", "rad", "n_qlp_sectors"]].head(5).to_string())
print(json.dumps(report, indent=2))
