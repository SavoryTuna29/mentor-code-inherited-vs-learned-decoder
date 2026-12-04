"""Batch 46 scorer (designs/b46_life_length.md; frozen with it). e1k_ratchet.py (= e1h + --life), nucbox (amd class),
fresh tags _b46s00..29. Runs: <root>/e1k_<arm>_L<life>_b46_<b>, arms eI eIc eL eLc fL n0, life L in 40 80 160, b 0..2.
Per tag, generations 266-399: R, DL (dacc_late: decoded sign accuracy over the last 10 trials of life).
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
CODE(x, y, L) = R(x) - R(y) CI lower > 0 AND DL(x) mean >= 0.60 with CI lower > 0.55 (as batch 42).
  P-1 (primary) CODE(eL, eLc, 40): batch 42's "learned code" on fresh seeds and the amd class
  P-2           CODE(eI, eIc, 40)
  P-3 (primary) G(160) - G(40) > 0, G = R(eL) - R(eLc): the learned code pays more in a longer life (CI lower > 0)
  P-4           H(160) - H(40) < 0, H = R(eI) - R(eL): the inherited advantage shrinks (CI upper < 0)
  P-5           CODE(eL, eLc, 160)
  P-6 (gate)    DL(fL) >= 0.60 with CI lower > 0.55 at every L; if it fails at an L, P-1/P-5 at that L read "uninformative"
Reported: CODE(eL, eLc, 80); CODE(eI, eIc, 80/160); every arm minus n0 per L; DL and R cells. Prints only "written".
  python b46_score.py [--root runs/j2live] [--out runs/b46_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b46s{i:02d}" for i in range(30)]
ARMS = ["eI", "eIc", "eL", "eLc", "fL", "n0"]
LIVES = [40, 80, 160]


def read(root, a, life):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"e1k_{a}_L{life}_b46_{b}")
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
    ap.add_argument("--out", default=os.path.join(here, "runs", "b46_score.json"))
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
    G = lambda life: V("eL", life) - V("eLc", life)  # noqa: E731
    Hh = lambda life: V("eI", life) - V("eL", life)  # noqa: E731
    T = {"P-1": code("eL", "eLc", 40), "P-2": code("eI", "eIc", 40), "P-3": st(G(160) - G(40)), "P-4": st(Hh(160) - Hh(40)),
         "P-5": code("eL", "eLc", 160), "P-6": {str(k): v for k, v in gate.items()}}
    Vd = {"P-1": ("HIT" if T["P-1"]["hit"] else "miss") if gate[40]["hit"] else "uninformative",
          "P-2": "HIT" if T["P-2"]["hit"] else "miss",
          "P-3": "HIT" if T["P-3"]["ci"][0] > 0 else "miss",
          "P-4": "HIT" if T["P-4"]["ci"][1] < 0 else "miss",
          "P-5": ("HIT" if T["P-5"]["hit"] else "miss") if gate[160]["hit"] else "uninformative",
          "P-6": "HIT" if all(g["hit"] for g in gate.values()) else "miss"}
    rep = {"CODE eL L80": code("eL", "eLc", 80), "CODE eI L80": code("eI", "eIc", 80), "CODE eI L160": code("eI", "eIc", 160)}
    for life in LIVES:
        for arm in ARMS:
            if arm != "n0":
                rep[f"{arm}-n0 L{life}"] = st(V(arm, life) - V("n0", life))
    cells = {f"{arm}_L{life}": dict(R=float(V(arm, life).mean()), DL=float(V(arm, life, "DL").mean())) for arm in ARMS for life in LIVES}
    json.dump(dict(verdicts=Vd, tests=T, reported=rep, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
