"""Build qlp1 pool: CVZ faint M dwarfs with verified QLP light curves.
22 Dec 2026, per QLP_TRANSITION_PLAN.md. First pool = ecliptic-pole
(|eclat|>=75, CVZ long baselines) subset of plan criteria:
Teff 2600-3900, logg>=4.1, Tmag 11-14.5, rad<=0.7.
Excludes every TIC searched in tls* pools + all TOI hosts.
QLP existence verified per target via batched MAST Observations query
(provenance_name=QLP); require >=3 QLP sectors, >=2 with sector>=27.
Rank: smallest radius, brightest Tmag, most QLP sectors. Cap 250
(validate timing ~8-10 min/star at 12-sector cap -> ~1.5 days).
Outputs: qlp1_pool.csv, qlp1_known_toi.csv, qlp1_pool_report.json
"""
import glob, io, json, os, time
import numpy as np
import pandas as pd
import requests
from astroquery.mast import Catalogs, Observations

BASE = os.path.dirname(os.path.abspath(__file__))
COLS = ["ID","ra","dec","eclat","Teff","Tmag","rad","logg","mass","disposition","contratio"]
report = {"chunks": {}, "cuts": {}}

def tic_chunk(name, eclat, tmag):
    path = os.path.join(BASE, f"qlp_pool_raw_{name}.csv")
    if os.path.exists(path):
        df = pd.read_csv(path); print(name, "cached", len(df), flush=True)
        report["chunks"][name] = {"n": int(len(df)), "cached": True}
        return df
    t0 = time.time()
    r = Catalogs.query_criteria(catalog="Tic", Teff=[2600,3900], Tmag=tmag,
                                rad=[0.1,0.7], logg=[4.1,5.5], eclat=eclat)
    df = r[COLS].to_pandas()
    df.to_csv(path, index=False)
    print(name, len(df), round(time.time()-t0,1), "s", flush=True)
    report["chunks"][name] = {"n": int(len(df)), "secs": round(time.time()-t0,1)}
    return df

frames = []
for pole, eclat in [("north",[75,90]), ("south",[-90,-75])]:
    for band, tmag in [("bright",[11,13.5]), ("faint",[13.5,14.5])]:
        frames.append(tic_chunk(f"{pole}_{band}", eclat, tmag))
pool = pd.concat(frames).drop_duplicates("ID").rename(columns={"ID":"tid"})
report["cuts"]["tic_cvz_criteria"] = int(len(pool))
print("TIC CVZ criteria total", len(pool), flush=True)
print("disposition counts:", pool["disposition"].value_counts(dropna=False).head(10).to_dict(), flush=True)

# Exclude everything already searched + all TOI hosts
searched = set()
for f in glob.glob(os.path.join(BASE, "tls*_results.json")):
    try:
        for k in json.load(open(f)):
            searched.add(int(str(k).replace("TIC","")))
    except Exception as e:
        print("skip", f, e, flush=True)
toi_hosts = set()
for f in glob.glob(os.path.join(BASE, "toi_hosts*.csv")):
    toi_hosts |= set(pd.read_csv(f)["tid"].astype(int))
report["cuts"]["searched_tics"] = len(searched)
report["cuts"]["toi_hosts"] = len(toi_hosts)
pool["tid"] = pool["tid"].astype(int)
pool = pool[~pool["tid"].isin(searched | toi_hosts)]
report["cuts"]["after_exclude_searched_toi"] = int(len(pool))
print("after exclude searched/TOI", len(pool), flush=True)

# Rank first (rad, Tmag), then batched QLP verification of top 700.
# Full-reservoir verification on first build (22 Dec) found QLP >=3 sectors
# and >=2 sectors>=27 for all 18047 pre-exclusion stars.
pool = pool.sort_values(["rad","Tmag"], ascending=[True,True]).head(700).copy()
tids = [int(t) for t in pool["tid"]]
cache_path = os.path.join(BASE, "qlp_verification_cache.json")
qlp = {int(k): v for k, v in json.load(open(cache_path)).items()} if os.path.exists(cache_path) else {}
todo = [t for t in tids if t not in qlp]
for i in range(0, len(todo), 200):
    chunk = todo[i:i+200]
    for attempt in range(3):
        try:
            r = Observations.query_criteria(obs_collection="HLSP",
                    provenance_name="QLP",
                    target_name=[str(t) for t in chunk])
            break
        except Exception as e:
            print("QLP query retry", i, type(e).__name__, e, flush=True)
            time.sleep(10)
    else:
        raise RuntimeError(f"QLP verification failed at chunk {i}")
    for t in chunk: qlp.setdefault(t, [])
    for row in r:
        qlp.setdefault(int(row["target_name"]), []).append(int(row["sequence_number"]))
    print(f"QLP verified {min(i+200,len(todo))}/{len(todo)}", flush=True)
    time.sleep(1)
json.dump({str(k): sorted(set(v)) for k, v in qlp.items()}, open(cache_path,"w"))

pool["qlp_sectors"] = pool["tid"].map(lambda t: ";".join(str(s) for s in sorted(set(qlp.get(int(t),[])))))
pool["n_qlp_sectors"] = pool["tid"].map(lambda t: len(set(qlp.get(int(t),[]))))
pool["n_qlp_ge27"] = pool["tid"].map(lambda t: sum(1 for s in set(qlp.get(int(t),[])) if s>=27))
report["cuts"]["ranked_candidates_verified"] = int(len(pool))
report["cuts"]["with_any_qlp"] = int((pool.n_qlp_sectors>0).sum())
report["cuts"]["qlp_ge3_sectors"] = int((pool.n_qlp_sectors>=3).sum())
report["cuts"]["qlp_ge3_and_ge27x2"] = int(((pool.n_qlp_sectors>=3)&(pool.n_qlp_ge27>=2)).sum())
pool = pool[(pool.n_qlp_sectors>=3) & (pool.n_qlp_ge27>=2)].copy()
print("QLP-verified ranked pool", len(pool), flush=True)

pool = pool.sort_values(["rad","Tmag","n_qlp_sectors"],
                        ascending=[True,True,False])
report["pool_size"] = int(len(pool))
report["pool_tmag_range"] = [float(pool.Tmag.min()), float(pool.Tmag.max())]
report["pool_rad_range"] = [float(pool.rad.min()), float(pool.rad.max())]
report["pool_sectors_median"] = float(pool.n_qlp_sectors.median())
report["pool_faint_13p5_14p5"] = int((pool.Tmag>=13.5).sum())
print(pool[["tid","Teff","Tmag","rad","n_qlp_sectors"]].head(10).to_string(), flush=True)

# Known-TOI cross-match for masking (expected ~empty: TOI hosts excluded)
TAP = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
sql = ("select tid,toi,tfopwg_disp,pl_orbper,pl_orbpererr1,pl_tranmid,"
       "pl_tranmiderr1,pl_trandurh,pl_trandep,st_tmag from toi "
       "where pl_orbper is not null and pl_tranmid is not null")
r = requests.get(TAP, params={"query":sql,"format":"csv"}, timeout=180)
r.raise_for_status()
toi = pd.read_csv(io.StringIO(r.text))
fp_tids = set(toi[toi.tfopwg_disp.isin(["FP","FA"])].tid.astype(int))
report["cuts"]["fp_fa_toi_excluded_from_ranked"] = int(pool["tid"].isin(fp_tids).sum())
pool = pool[~pool["tid"].isin(fp_tids)].head(250)  # ~8-10 min/star measured in validate -> 1-2 days
pool.to_csv(os.path.join(BASE,"qlp1_pool.csv"), index=False)
report["pool_size"] = int(len(pool))
report["pool_tmag_range"] = [float(pool.Tmag.min()), float(pool.Tmag.max())]
report["pool_rad_range"] = [float(pool.rad.min()), float(pool.rad.max())]
report["pool_sectors_median"] = float(pool.n_qlp_sectors.median())
report["pool_faint_13p5_14p5"] = int((pool.Tmag>=13.5).sum())
known = toi[toi.tid.isin(set(pool["tid"])) &
            ~toi.tfopwg_disp.isin(["FP","FA"])]
known.to_csv(os.path.join(BASE,"qlp1_known_toi.csv"), index=False)
report["known_toi_rows_in_pool"] = int(len(known))
print("known TOI rows in pool", len(known), flush=True)

json.dump(report, open(os.path.join(BASE,"qlp1_pool_report.json"),"w"), indent=2)
print(json.dumps(report, indent=2), flush=True)
