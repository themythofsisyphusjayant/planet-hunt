import json, os
here = os.path.dirname(os.path.abspath(__file__))
v2 = json.load(open(os.path.join(here, 'v44_data.json')))
cells = []
def code(src): cells.append({"cell_type":"code","execution_count":None,"metadata":{},"outputs":[],"source":src})
def md(src): cells.append({"cell_type":"markdown","metadata":{},"source":src})

md("# Kepler + K2 Planet Hunt v7\nv2 lesson: power>1000 gates are far too loose at Kepler baselines (135/507 searched flagged, mostly variables/binaries). v3 adds in-kernel vetting: split-half period coherence + folded-profile dip width (transit = narrow box, variable = broad wave). Re-vets v2's 135 candidates first, then fresh targets (v2-checked excluded).")

code("""import subprocess, sys
subprocess.run([sys.executable,'-m','pip','install','-q','lightkurve','astroquery'], check=False)
import os, json, time, random, warnings
warnings.filterwarnings('ignore')
import numpy as np
import lightkurve as lk
print('lightkurve', lk.__version__)
START = time.time()
TIME_BUDGET_S = 11*3600
RESULTS = []
print('v3 fresh results')""")

code("import json as _json\nV2 = _json.loads(" + repr(json.dumps(v2)) + ")\nprint('v2 checked K/E', len(V2['checked_k']), len(V2['checked_e']), 'cands', len(V2['cands']))")

code("""# --- Target selection: fresh Kepler + K2, v2-checked excluded ---
import urllib.request, urllib.parse, io, csv
def tap(q):
    url = 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=' + urllib.parse.quote(q) + '&format=csv'
    with urllib.request.urlopen(url, timeout=300) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode())))
kepler_targets = []
try:
    rows = tap("select kepid,teff,logg,kepmag from keplerstellar where teff between 5000 and 6500 and logg>4.0 and kepmag between 10 and 13.5")
    koi = set(r['kepid'] for r in tap("select distinct kepid from cumulative"))
    done = set(V2['checked_k'])
    kepler_targets = [r['kepid'] for r in rows if r['kepid'] not in koi and r['kepid'] not in done]
    print('kepler pool fresh', len(kepler_targets))
except Exception as e:
    print('KEPLER TARGET QUERY FAILED', repr(e))
random.Random(126).shuffle(kepler_targets)
kepler_targets = kepler_targets[:400]
k2_targets = []
try:
    rows = tap("select epic_number from k2targets where k2_teff between 5000 and 6500 and k2_logg>4.0 and k2_kepmag between 10 and 13.5 and k2_lcflag=1")
    known = set(str(r['epic_hostname']).replace('EPIC','').strip() for r in tap("select distinct epic_hostname from k2pandc"))
    done = set(V2['checked_e'])
    k2_targets = [r['epic_number'] for r in rows if str(r['epic_number']).strip() not in known and str(r['epic_number']).strip() not in done]
    print('k2 pool fresh', len(k2_targets))
except Exception as e:
    print('K2 TARGET QUERY FAILED', repr(e))
random.Random(127).shuffle(k2_targets)
k2_targets = k2_targets[:400]
print('queued kepler', len(kepler_targets), 'k2', len(k2_targets))""")

code("""# --- Vet: split-half coherence + folded dip width ---
def vet(lcs, lc, period, t0):
    v = {}
    try:
        folded = lc.fold(period=period, epoch_time=t0)
        ph = folded.phase.value; fl = folded.flux.value
        bins = np.linspace(-0.5, 0.5, 101)
        idx = np.digitize(ph, bins)
        prof = np.array([np.median(fl[idx==i]) if np.any(idx==i) else np.nan for i in range(1,101)])
        base = np.nanmedian(prof); depth = base - np.nanmin(prof)
        v['profile_depth'] = float(depth)
        below = prof < (base - 0.5*depth)
        v['dip_width_frac'] = float(np.nanmean(below))
        v['shape_ok'] = bool(depth > 0.0003 and v['dip_width_frac'] < 0.15)
    except Exception as e:
        v['shape_ok'] = False; v['vet_error'] = repr(e)[:200]
    try:
        half = len(lcs)//2
        periods = []
        for part in (lcs[:half], lcs[half:]):
            sub = part.stitch().remove_nans().flatten(window_length=1001).remove_outliers(sigma=6)
            if len(sub) > 120000: sub = sub.bin(time_bin_size=30/1440)
            pg = sub.to_periodogram(method='bls', period=np.geomspace(1,120,6000),
                                    duration=[0.04,0.08,0.15,0.25], frequency_factor=2000)
            periods.append(float(pg.period[int(np.argmax(pg.power.value))].value))
        v['half_periods'] = periods
        v['coherent'] = bool(all(abs(p-period)/period < 0.02 or abs(p-period/2)/(period/2) < 0.02 or abs(p-2*period)/(2*period) < 0.02 for p in periods))
    except Exception as e:
        v['coherent'] = False; v['vet_error2'] = repr(e)[:200]
    v['vet_pass'] = bool(v.get('shape_ok') and v.get('coherent'))
    return v

def hunt(name, mission, author, fixed_period=None):
    out = {'target': name, 'mission': mission, 'status': 'failed'}
    try:
        sr = lk.search_lightcurve(name, mission=mission, author=author)
        if len(sr) == 0:
            out['status'] = 'no_data'; return out
        out['n_quarters'] = int(len(sr))
        if len(sr) < 2:
            out['status'] = 'single_quarter_skip'; return out
        lcs = sr.download_all()
        lc = lcs.stitch().remove_nans().flatten(window_length=1001).remove_outliers(sigma=6)
        if len(lc) > 120000:
            lc = lc.bin(time_bin_size=30/1440)
        out['n_points'] = int(len(lc))
        pg = lc.to_periodogram(method='bls', period=np.geomspace(1, 120, 12000),
                               duration=[0.04,0.08,0.15,0.25], frequency_factor=2000)
        i = int(np.argmax(pg.power.value))
        period = float(pg.period[i].value); power = float(pg.power[i].value)
        dur_h = float(pg.duration[i].value)*24; t0 = pg.transit_time[i]
        if fixed_period:
            j = int(np.argmin(np.abs(pg.period.value - fixed_period)))
            period = float(fixed_period); power = float(pg.power[j].value)
            dur_h = float(pg.duration[j].value)*24; t0 = pg.transit_time[j]
        folded = lc.fold(period=period, epoch_time=t0)
        depth = float(np.median(folded.flux.value) - np.percentile(folded.flux.value, 5))
        out.update(best_period_d=period, max_power=power, duration_h=dur_h, approx_depth=depth)
        gates = {'power_gt_1000': power>1000,
                 'depth_0p0005_to_0p02': 0.0005<=depth<=0.02,
                 'duration_1_to_15h': 1<=dur_h<=15,
                 'multi_quarter': out['n_quarters']>=2,
                 'not_14d_systematic': not (13.5<=period<=15.0)}
        out['gates'] = gates
        out['gate_candidate'] = all(gates.values())
        out['is_candidate'] = False
        if out['gate_candidate']:
            out['vet'] = vet(lcs, lc, period, t0)
            out['is_candidate'] = bool(out['vet'].get('vet_pass'))
        out['status'] = 'ok'
    except Exception as e:
        out['error'] = repr(e)[:300]
    return out

def save():
    json.dump(RESULTS, open('/kaggle/working/results.json','w'), indent=1)

def run_one(name, mission, author, label, fixed_period=None):
    t0 = time.time()
    r = hunt(name, mission, author, fixed_period)
    RESULTS.append(r); save()
    tag = 'VETTED CANDIDATE FOUND' if r.get('is_candidate') else ('gate-cand rejected-by-vet' if r.get('gate_candidate') else 'checked')
    print(f"{tag} {label} {name} status={r['status']} period={r.get('best_period_d')} "
          f"power={r.get('max_power')} depth={r.get('approx_depth')} vet={r.get('vet')} {time.time()-t0:.0f}s", flush=True)""")

code("""# 1) Re-vet v2 candidates at their v2 periods
for idx, (mission, name, period) in enumerate(V2['cands']):
    if time.time()-START > TIME_BUDGET_S: break
    author = 'Kepler' if mission=='Kepler' else 'K2'
    run_one(name, mission, author, f'REVET {idx+1}/{len(V2["cands"])}', fixed_period=period)
# 2) Fresh targets
for idx, tid in enumerate(kepler_targets):
    if time.time()-START > TIME_BUDGET_S: break
    run_one('KIC '+str(tid), 'Kepler', 'Kepler', f'KEPLER {idx+1}/400')
for idx, tid in enumerate(k2_targets):
    if time.time()-START > TIME_BUDGET_S: break
    run_one('EPIC '+str(tid), 'K2', 'K2', f'K2 {idx+1}/400')
cands = [r for r in RESULTS if r.get('is_candidate')]
print('DONE total', len(RESULTS), 'vetted candidates', len(cands))
for c in cands: print('VETTED CANDIDATE', json.dumps(c))""")

nb = {"cells": cells, "metadata": {"kernelspec": {"display_name":"Python 3","language":"python","name":"python3"},
      "language_info": {"name":"python","version":"3.12"}}, "nbformat":4, "nbformat_minor":5}
json.dump(nb, open(os.path.join(here,'kepler_k2_planet_hunt.ipynb'),'w'), indent=1)
meta = {"code_file":"kepler_k2_planet_hunt.ipynb","competition_sources":[],"dataset_sources":[],
        "enable_gpu":"false","enable_internet":"true","enable_tpu":"false",
        "id":"arshhdubeyy/kepler-k2-planet-hunt","is_private":"true","kernel_sources":[],
        "kernel_type":"notebook","language":"python","machine_shape":"","model_sources":[],
        "title":"Kepler K2 Planet Hunt"}
json.dump(meta, open(os.path.join(here,'kernel-metadata.json'),'w'), indent=1)
print('built v4', len(cells), 'cells')
