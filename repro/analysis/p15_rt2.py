"""Paper 15: post hoc numbers added after red-team review 2 (not pre-registered; batch 49 runs).
Paired bootstrap over the 30 tags, B 10000, seed 12345.
  blocks.L240.<block>        R(eL) - R(eI) and eI - n0 by generation block (100_199, 200_265, 266_332, 333_399)
  slope_eI_n0.L240           OLS slope of (eI - n0) per 100 generations within generations 266-399, with CI
  window.L240.<from>         R(eL) - R(eI) over generations <from>..399 (200, 250, 266, 300, 350)
  blocks.L320.<block>        R(eL) - R(eI) by block at L 320
  delta_L240_to_L320.<arm>   change of (arm - n0) from L 240 to L 320 (eI, eL)
  mentor.<L>                 mean MACC / MBEST of the mentor (eL arm)
  python analysis/p15_rt2.py"""
import csv
import json
import os

import numpy as np

H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = os.path.join(H, "runs", "j2live")
idx = np.random.default_rng(12345).integers(0, 30, (10000, 30))


def rows(arm, L):
    by = {}
    for b in range(3):
        for r in csv.DictReader(open(os.path.join(J, f"e1k_{arm}_L{L}_b49_{b}", "log.csv"))):
            by.setdefault(r["tag"], []).append(r)
    return [by[t] for t in sorted(by)]


def win(arm, L, lo, hi, col="R"):
    return np.array([np.mean([float(x[col]) for x in rs if lo <= int(x["gen"]) <= hi]) for rs in rows(arm, L)])


def st(d):
    bs = d[idx].mean(1)
    return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))


BL = {"100_199": (100, 199), "200_265": (200, 265), "266_332": (266, 332), "333_399": (333, 399)}
out = {"blocks": {"L240": {}, "L320": {}}, "window": {"L240": {}}, "delta_L240_to_L320": {}, "mentor": {}}
for k, (lo, hi) in BL.items():
    out["blocks"]["L240"][k] = dict(eL_minus_eI=st(win("eL", 240, lo, hi) - win("eI", 240, lo, hi)),
                                    eI_minus_n0=st(win("eI", 240, lo, hi) - win("n0", 240, lo, hi)))
    out["blocks"]["L320"][k] = dict(eL_minus_eI=st(win("eL", 320, lo, hi) - win("eI", 320, lo, hi)))
for lo in (200, 250, 266, 300, 350):
    out["window"]["L240"][str(lo)] = st(win("eL", 240, lo, 399) - win("eI", 240, lo, 399))
# within-window slope of eI - n0 at L 240 (per 100 generations)
gens = np.arange(266, 400)
def series(arm, L):
    return np.array([[float(x["R"]) for x in rs if 266 <= int(x["gen"]) <= 399] for rs in rows(arm, L)])
d = series("eI", 240) - series("n0", 240)
xc = gens - gens.mean()
f = lambda D: float((D.mean(0) * xc).sum() / (xc ** 2).sum() * 100)  # noqa: E731
bs = np.array([f(d[i]) for i in idx])
out["slope_eI_n0"] = {"L240": dict(slope=f(d), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])}
for arm in ("eI", "eL"):
    a240 = win(arm, 240, 266, 399) - win("n0", 240, 266, 399)
    a320 = win(arm, 320, 266, 399) - win("n0", 320, 266, 399)
    out["delta_L240_to_L320"][arm] = st(a320 - a240)
for L in (240, 320):
    out["mentor"][str(L)] = dict(MACC=float(np.mean(win("eL", L, 266, 399, "macc"))), MBEST=float(np.mean(win("eL", L, 266, 399, "mbest"))))
json.dump(out, open(os.path.join(H, "runs", "p15_rt2.json"), "w"), indent=1)
