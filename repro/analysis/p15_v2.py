"""Paper 15 version 2: post hoc numbers added after the version 2 red-team pass (not pre-registered; batch 50 runs).
Paired bootstrap over the 30 tags, B 10000, seed 12345.
  ds_blocks.<cell>.<block>     mean DS(eI) over generation blocks 266_299, 300_349, 350_399
  tr_seeds_at_or_above_060     count of seeds with DS(eI, TR) >= 0.60 (generations 266-399)
  ds_gap_share.<cell>          (DS(eI) - 0.5) / (DS(fF) - 0.5): share of the fixed reference's accuracy margin
  freq_halves.offers / .rule   A(T, c) - A(B, c), A = R(eI) - R(eIc)
  key_TR_minus_BR              R(eIc, TR) - R(eIc, BR)
  interaction_vs_n0            [(eI - n0)(TO) - (eI - n0)(BO)] - [(eI - n0)(TR) - (eI - n0)(BR)]
  dnorm.<arm>_<cell>           mean |D| at the end of life (generations 266-399)
  python analysis/p15_v2.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
idx = np.random.default_rng(12345).integers(0, 30, (10000, 30))
CELLS = ["TO", "TR", "BO", "BR"]


def per_tag(stem, col, lo=266, hi=399):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_b50_{b}", "log.csv"))):
            if lo <= int(r["gen"]) <= hi and r[col] not in ("", "nan"):
                by.setdefault(r["tag"], []).append(float(r[col]))
    return np.array([np.mean(by[t]) for t in sorted(by)])


def st(d):
    bs = d[idx].mean(1)
    return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))


R = {(a, c): per_tag(f"e1m_{a}_{c}", "R") for a in ("eI", "eIc") for c in CELLS}
n0 = per_tag("e1m_n0", "R")
A = {c: R[("eI", c)] - R[("eIc", c)] for c in CELLS}
out = {"ds_blocks": {c: {k: float(per_tag(f"e1m_eI_{c}", "ds", lo, hi).mean()) for k, (lo, hi) in
                         {"266_299": (266, 299), "300_349": (300, 349), "350_399": (350, 399)}.items()} for c in CELLS}}
out["ds_blocks"]["TR"]["350_399_ci"] = st(per_tag("e1m_eI_TR", "ds", 350, 399) - 0.0)["ci"]
out["tr_seeds_at_or_above_060"] = int((per_tag("e1m_eI_TR", "ds") >= 0.60).sum())
out["ds_gap_share"] = {c: float((per_tag(f"e1m_eI_{c}", "ds").mean() - 0.5) / (per_tag(f"e1m_fF_{c}", "ds").mean() - 0.5)) for c in CELLS}
out["freq_halves"] = {"offers": st(A["TO"] - A["BO"]), "rule": st(A["TR"] - A["BR"])}
out["key_TR_minus_BR"] = st(R[("eIc", "TR")] - R[("eIc", "BR")])
e = {c: R[("eI", c)] - n0 for c in CELLS}
out["interaction_vs_n0"] = st((e["TO"] - e["BO"]) - (e["TR"] - e["BR"]))
out["dnorm"] = {f"{a}_{c}": float(per_tag(f"e1m_{a}_{c}", "dnorm").mean()) for a in ("eI", "eIc") for c in CELLS}
json.dump(out, open(os.path.join(H, "runs", "p15_v2.json"), "w"), indent=1)
