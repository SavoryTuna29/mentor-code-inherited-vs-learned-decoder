"""Paper 15: post hoc numbers added after red-team review 1 (not pre-registered; batches 42 and 46 runs).
Generations 266-399; paired bootstrap over the 30 tags, B 10000, seed 12345 (one index matrix per batch).
  b42.P1_margin            DL(eL) - 0.60 (mean, CI) and the count of seeds with DL >= 0.60
  b42.dnorm.<arm>          mean |D| at the end of life
  b46.decomp.*             changes of (arm - n0) in R between life lengths: eI, eL, eLc for L40->L160 and L80->L160
  b46.R_eI_minus_eL.<L>    paired reward difference eI - eL per life length
  b46.DL_eL_minus_eI.<L>   paired late-life accuracy difference
  b46.DA_eL_minus_eI.<L>   paired whole-life accuracy difference (dacc_all)
  b46.mentor.<L>           mean MACC / MBEST of the mentor (eL arm) per life length
  b46.dnorm.<arm>.<L>      mean |D| at the end of life
  python analysis/p15_rt1.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")


def per_tag(stem, col):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"{stem}_{b}", "log.csv"))):
            by.setdefault(r["tag"], []).append(r)
    tags = sorted(by)
    out = []
    for t in tags:
        rs = by[t]; lo = 2 * len(rs) // 3
        v = [float(x[col]) for x in rs[lo:] if x[col] not in ("", "nan")]
        out.append(np.mean(v) if v else np.nan)
    return np.array(out)


idx = np.random.default_rng(12345).integers(0, 30, (10000, 30))


def st(d):
    bs = np.nanmean(d[idx], 1)
    return dict(mean=float(np.nanmean(d)), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))


out = {"b42": {}, "b46": {}}
dl = per_tag("e1h_eL_k8_b42", "dacc_late")
out["b42"]["P1_margin"] = dict(st(dl - 0.60), n_at_or_above=int((dl >= 0.60).sum()))
out["b42"]["dnorm"] = {a: float(np.mean(per_tag(f"e1h_{a}_k8_b42", "dnorm"))) for a in ("eI", "eL", "eIc", "eLc")}
V = lambda a, L, c="R": per_tag(f"e1k_{a}_L{L}_b46", c)  # noqa: E731
n0 = {L: V("n0", L) for L in (40, 80, 160)}
rel = lambda a, L: V(a, L) - n0[L]  # noqa: E731
out["b46"]["decomp"] = {f"{a}_L40_to_L160": st(rel(a, 160) - rel(a, 40)) for a in ("eI", "eL", "eLc")}
out["b46"]["decomp"].update({f"{a}_L80_to_L160": st(rel(a, 160) - rel(a, 80)) for a in ("eI", "eL")})
for L in (40, 80, 160):
    out["b46"].setdefault("R_eI_minus_eL", {})[str(L)] = st(V("eI", L) - V("eL", L))
    out["b46"].setdefault("DL_eL_minus_eI", {})[str(L)] = st(V("eL", L, "dacc_late") - V("eI", L, "dacc_late"))
    out["b46"].setdefault("DA_eL_minus_eI", {})[str(L)] = st(V("eL", L, "dacc_all") - V("eI", L, "dacc_all"))
    out["b46"].setdefault("mentor", {})[str(L)] = dict(MACC=float(np.mean(V("eL", L, "macc"))), MBEST=float(np.mean(V("eL", L, "mbest"))))
    for a in ("eI", "eL"):
        out["b46"].setdefault("dnorm", {}).setdefault(a, {})[str(L)] = float(np.mean(V(a, L, "dnorm")))
json.dump(out, open(os.path.join(H, "runs", "p15_rt1.json"), "w"), indent=1)
