"""Batch 42 scorer (designs/b42_mentor_decoder.md; frozen with it). Per-trial mentor channel (e1h_ratchet.py).
Runs: <root>/e1h_<arm>_k<k>_b42_<b>, b = 0..2, tags _b42s00..29.
Per tag, over generations 267-399: R (training reward), DL = dacc_late (decoded sign accuracy, trials 31-40),
DA = dacc_all, MACC = mentor sign accuracy, MBEST = mentor best-slot accuracy.
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
CODE(x, y) = R(x) - R(y) CI lower > 0 AND DL(x) mean >= 0.60 with CI lower > 0.55.
  P-0 (gate)  positive control: DL(fL_k8) mean >= 0.60 with CI lower > 0.55. If it fails, P-1 and P-4 are reported as
              "uninformative" and OUTCOME is "uninformative".
  P-1 (primary) CODE(eL_k8, eLc_k8): a within-life learned decoder makes a paying code
  P-2 (primary) CODE(eI_k8, eIc_k8): an inherited decoder makes a paying code in this channel
  P-3 R(eI_k8) - R(eL_k8) > 0 (CI lower > 0): inherited beats learned
  P-4 R(eB_k8) - R(eI_k8) > 0 (CI lower > 0): learning on top of an inherited decoder adds (Baldwin arm)
  P-5 (validity) every key arm at k 8: DL CI within [0.49, 0.51] (the constant key carries no per-trial information)
  P-6 R(fF_k8) - R(eI_k8) > 0: the fixed code with a fixed decoder is above the evolved code
  OUTCOME (P-0 passed): "learned code" if P-1 HIT; "no learned code" if DL(eL_k8) CI upper < 0.60 or the R contrast
  of P-1 has CI upper < 0.02; "indeterminate" otherwise. Prints only "written".
Reported (no verdicts): CODE tests at k 4 and k 16 for I, L, B; every arm minus n0; key arms minus n0; mentor accuracy.
  python b42_score.py [--root runs/j2live] [--out runs/b42_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b42s{i:02d}" for i in range(30)]
CELLS = [(a, 8) for a in ("eI", "eL", "eB", "eIc", "eLc", "eBc", "fL", "fF", "n0")] + \
        [(a, k) for k in (4, 16) for a in ("eI", "eL", "eB", "eIc", "eLc", "eBc")]
COLS = {"R": "R", "DL": "dacc_late", "DA": "dacc_all", "MACC": "macc", "MBEST": "mbest"}


def read(root, a, k):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"e1h_{a}_k{k}_b42_{b}")
        try:
            if "minutes" not in json.load(open(os.path.join(d, "config.json"))):
                return None
        except Exception:
            return None
        for r in csv.DictReader(open(os.path.join(d, "log.csv"))):
            L.setdefault(r["tag"], []).append(r)
    out = {}
    for tag in TAGS:
        rs = L[tag]; lo = 2 * len(rs) // 3
        out[tag] = {c: float(np.nanmean([float(x[col]) for x in rs[lo:]])) for c, col in COLS.items()}
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b42_score.json"))
    a = ap.parse_args()
    D = {f"{arm}_k{k}": read(a.root, arm, k) for arm, k in CELLS}
    if any(v is None for v in D.values()):
        print("pending"); return
    V = lambda c, col="R": np.array([D[c][t][col] for t in TAGS])
    idx = np.random.default_rng(12345).integers(0, len(TAGS), (10000, len(TAGS)))

    def st(d):
        bs = d[idx].mean(1)
        return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                    pos=int((d > 0).sum()))

    def code(x, y):
        r, dl = st(V(x) - V(y)), st(V(x, "DL"))
        return dict(R=r, DL=dl, hit=bool(r["ci"][0] > 0 and dl["mean"] >= 0.60 and dl["ci"][0] > 0.55))

    T = {}
    pc = st(V("fL_k8", "DL"))
    gate = pc["mean"] >= 0.60 and pc["ci"][0] > 0.55
    T["P-0"] = dict(DL=pc, hit=bool(gate))
    T["P-1"] = code("eL_k8", "eLc_k8")
    T["P-2"] = code("eI_k8", "eIc_k8")
    T["P-3"] = dict(R=st(V("eI_k8") - V("eL_k8")))
    T["P-4"] = dict(R=st(V("eB_k8") - V("eI_k8")))
    T["P-5"] = {c: st(V(c, "DL")) for c in ("eIc_k8", "eLc_k8", "eBc_k8")}
    T["P-6"] = dict(R=st(V("fF_k8") - V("eI_k8")))
    Vd = {"P-0": "HIT" if gate else "miss",
          "P-1": ("HIT" if T["P-1"]["hit"] else "miss") if gate else "uninformative",
          "P-2": "HIT" if T["P-2"]["hit"] else "miss",
          "P-3": "HIT" if T["P-3"]["R"]["ci"][0] > 0 else "miss",
          "P-4": ("HIT" if T["P-4"]["R"]["ci"][0] > 0 else "miss") if gate else "uninformative",
          "P-5": "HIT" if all(0.49 <= v["ci"][0] and v["ci"][1] <= 0.51 for v in T["P-5"].values()) else "miss",
          "P-6": "HIT" if T["P-6"]["R"]["ci"][0] > 0 else "miss"}
    if not gate:
        oc = "uninformative"
    elif T["P-1"]["hit"]:
        oc = "learned code"
    elif T["P-1"]["DL"]["ci"][1] < 0.60 or T["P-1"]["R"]["ci"][1] < 0.02:
        oc = "no learned code"
    else:
        oc = "indeterminate"
    rep = {}
    for k in (4, 16):
        for d in ("I", "L", "B"):
            rep[f"CODE e{d}_k{k}"] = code(f"e{d}_k{k}", f"e{d}c_k{k}")
    for c in D:
        if c != "n0_k8":
            rep[f"{c}-n0"] = st(V(c) - V("n0_k8"))
    rep["mentor"] = {c: dict(MACC=float(np.nanmean(V(c, "MACC"))), MBEST=float(np.nanmean(V(c, "MBEST"))))
                     for c in D if c != "n0_k8"}
    cells = {c: {col: float(np.nanmean(V(c, col))) for col in COLS} for c in D}
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
