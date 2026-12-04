"""Batch 49 scorer (designs/b49_crossover.md; frozen with it). e1k_ratchet.py, nucbox (amd class), fresh tags
_b49s00..29. Runs: <root>/e1k_<arm>_L<life>_b49_<b>, arms eI eIc eL eLc fL n0, life L in 240 320, b 0..2.
Per tag, generations 266-399: R (mean reward per trial), DL (decoded sign accuracy over the last 10 trials of life).
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
"Overtakes" (registered): R(eL) - R(eI) CI lower > 0 (reward, not accuracy).
  P-6 (gate)    DL(fL) >= 0.60 with CI lower > 0.55 at each L; if it fails at an L, P-1/P-2/P-4 at that L are "uninformative"
  P-1 (primary) the learned decoder overtakes the inherited one at L 320
  P-2           ... at L 240
  P-3           H(320) - H(240) < 0, H = R(eI) - R(eL) (CI upper < 0): the gap keeps shrinking
  P-4           DL(eL) - DL(eI) > 0 at L 320 (CI lower > 0): the accuracy lead (batch 46, L >= 80) persists
  OUTCOME: "learned overtakes" if P-1 or P-2 HIT; "accuracy without reward" if neither overtakes and P-4 HIT;
           "no crossover" otherwise; "uninformative" if the gate fails at both L.
Reported: the accuracy-vs-reward split per L (R(eL)-R(eI) next to DL(eL)-DL(eI)); CODE(eL,eLc) and CODE(eI,eIc)
per L; every arm minus n0. Prints only "written".
  python b49_score.py [--root runs/j2live] [--out runs/b49_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b49s{i:02d}" for i in range(30)]
ARMS = ["eI", "eIc", "eL", "eLc", "fL", "n0"]
LIVES = [240, 320]


def read(root, a, life):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"e1k_{a}_L{life}_b49_{b}")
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
        out[tag] = dict(R=float(np.mean([float(x["R"]) for x in rs[lo:]])), DL=float(np.mean([float(x["dacc_late"]) for x in rs[lo:]])))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b49_score.json"))
    a = ap.parse_args()
    D = {(arm, life): read(a.root, arm, life) for arm in ARMS for life in LIVES}
    if any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, life, c="R": np.array([D[(arm, life)][t][c] for t in TAGS])  # noqa: E731
    idx = np.random.default_rng(12345).integers(0, len(TAGS), (10000, len(TAGS)))

    def st(d):
        bs = d[idx].mean(1)
        return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))

    def code(x, y, life):
        r, dl = st(V(x, life) - V(y, life)), st(V(x, life, "DL"))
        return dict(R=r, DL=dl, hit=bool(r["ci"][0] > 0 and dl["mean"] >= 0.60 and dl["ci"][0] > 0.55))

    gate = {}
    for life in LIVES:
        s = st(V("fL", life, "DL")); gate[life] = dict(DL=s, hit=bool(s["mean"] >= 0.60 and s["ci"][0] > 0.55))
    over = {L: st(V("eL", L) - V("eI", L)) for L in LIVES}
    dacc = {L: st(V("eL", L, "DL") - V("eI", L, "DL")) for L in LIVES}
    Hh = lambda life: V("eI", life) - V("eL", life)  # noqa: E731
    T = {"P-1": over[320], "P-2": over[240], "P-3": st(Hh(320) - Hh(240)), "P-4": dacc[320],
         "P-6": {str(k): v for k, v in gate.items()}}
    U = lambda L, v: v if gate[L]["hit"] else "uninformative"  # noqa: E731
    Vd = {"P-1": U(320, "HIT" if over[320]["ci"][0] > 0 else "miss"),
          "P-2": U(240, "HIT" if over[240]["ci"][0] > 0 else "miss"),
          "P-3": "HIT" if T["P-3"]["ci"][1] < 0 else "miss",
          "P-4": U(320, "HIT" if dacc[320]["ci"][0] > 0 else "miss"),
          "P-6": "HIT" if all(g["hit"] for g in gate.values()) else "miss"}
    if not any(g["hit"] for g in gate.values()):
        oc = "uninformative"
    elif "HIT" in (Vd["P-1"], Vd["P-2"]):
        oc = "learned overtakes"
    elif Vd["P-4"] == "HIT":
        oc = "accuracy without reward"
    else:
        oc = "no crossover"
    rep = {f"split L{L}": dict(R_eL_minus_eI=over[L], DL_eL_minus_eI=dacc[L]) for L in LIVES}
    for L in LIVES:
        rep[f"CODE eL L{L}"] = code("eL", "eLc", L); rep[f"CODE eI L{L}"] = code("eI", "eIc", L)
        for arm in ARMS:
            if arm != "n0":
                rep[f"{arm}-n0 L{L}"] = st(V(arm, L) - V("n0", L))
    cells = {f"{arm}_L{life}": dict(R=float(V(arm, life).mean()), DL=float(V(arm, life, "DL").mean())) for arm in ARMS for life in LIVES}
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
