"""Batch 50 scorer (designs/b50_channel_factorial.md; frozen with it). Channel factorial, e1m_ratchet.py, msi, tags
_b50s00..29, 400 generations, k 8, inherited decoders. Cells: frequency (trial, birth) x content (offers, rule).
Runs: <root>/e1m_<arm>_<cell>_b50_<b> for arm in eI, eIc, fF and cell in TO, TR, BO, BR (T = trial, B = birth,
O = offers, R = rule); <root>/e1m_n0_b50_<b> (no mentor; identical in every cell). b = 0..2.
Per tag, generations 266-399: R (mean reward per trial) and DS (decoded sign accuracy over the trials that have a
non-tied score).
Paired bootstrap over tags, B 10000, seed 12345 (one index matrix for every statistic).
  A(cell) = R(eI) - R(eIc); CODE(cell) = A CI lower > 0 AND DS(eI) mean >= 0.60 with CI lower > 0.55 (batches 41/42)
  V-F (validity, per cell) R(fF) - R(n0) CI lower > 0: the channel can carry useful information in this cell. If it
       misses, that cell's CODE test is "uninformative".
  V-K (validity, per cell) DS(eIc) CI within [0.49, 0.51]: the key carries no per-message information.
  P-1 CODE(TO)  (replicates batch 42)       P-2 CODE(TR)       P-3 CODE(BR)       P-4 CODE(BO)
  P-5 frequency main effect: mean over content of [A(T, c) - A(B, c)] > 0 (CI lower > 0)
  P-6 content main effect:   mean over frequency of [A(f, O) - A(f, R)] > 0 (CI lower > 0)
  OUTCOME (from the CODE pattern; an uninformative cell counts as no code):
    "replication failed"            if not CODE(TO)
    "a birth code evolves"          elif CODE(BR) or CODE(BO)
    "repetition suffices"           elif CODE(TR)
    "task-relevant content needed"  otherwise
Reported: the interaction [A(T,O) - A(B,O)] - [A(T,R) - A(B,R)]; eI - n0 and eIc - n0 per cell; DS per arm and cell.
Prints only "written".
  python b50_score.py [--root runs/j2live] [--out runs/b50_score.json]"""
import argparse
import csv
import json
import os

import numpy as np

TAGS = [f"_b50s{i:02d}" for i in range(30)]
CELLS = ["TO", "TR", "BO", "BR"]
ARMS = ["eI", "eIc", "fF"]


def read(root, stem):
    L = {}
    for b in range(3):
        d = os.path.join(root, f"{stem}_b50_{b}")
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
        f = lambda c: float(np.nanmean([float(x[c]) for x in rs[lo:] if x[c] not in ("", "nan")] or [np.nan]))  # noqa: E731
        out[tag] = dict(R=f("R"), DS=f("ds"))
    return out


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.join(here, "runs", "j2live"))
    ap.add_argument("--out", default=os.path.join(here, "runs", "b50_score.json"))
    a = ap.parse_args()
    D = {(arm, c): read(a.root, f"e1m_{arm}_{c}") for arm in ARMS for c in CELLS}
    N0 = read(a.root, "e1m_n0")
    if N0 is None or any(v is None for v in D.values()):
        print("pending"); return
    V = lambda arm, c, col="R": np.array([D[(arm, c)][t][col] for t in TAGS])  # noqa: E731
    n0 = np.array([N0[t]["R"] for t in TAGS])
    idx = np.random.default_rng(12345).integers(0, len(TAGS), (10000, len(TAGS)))

    def st(d):
        bs = d[idx].mean(1)
        return dict(mean=float(d.mean()), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], pos=int((d > 0).sum()))

    A = {c: V("eI", c) - V("eIc", c) for c in CELLS}
    T = {}; Vd = {}
    for c in CELLS:
        vf = st(V("fF", c) - n0); vk = st(V("eIc", c, "DS")); ds = st(V("eI", c, "DS")); ac = st(A[c])
        valid = vf["ci"][0] > 0
        code = ac["ci"][0] > 0 and ds["mean"] >= 0.60 and ds["ci"][0] > 0.55
        T[c] = dict(A=ac, DS_eI=ds, VF_fF_minus_n0=vf, VK_DS_key=vk, valid=bool(valid), code=bool(code and valid))
        Vd[f"V-F.{c}"] = "HIT" if valid else "miss"
        Vd[f"V-K.{c}"] = "HIT" if (0.49 <= vk["ci"][0] and vk["ci"][1] <= 0.51) else "miss"
    for pid, c in (("P-1", "TO"), ("P-2", "TR"), ("P-3", "BR"), ("P-4", "BO")):
        Vd[pid] = ("HIT" if T[c]["code"] else "miss") if T[c]["valid"] else "uninformative"
    fe = st(((A["TO"] - A["BO"]) + (A["TR"] - A["BR"])) / 2)
    ce = st(((A["TO"] - A["TR"]) + (A["BO"] - A["BR"])) / 2)
    T["P-5"] = fe; T["P-6"] = ce
    Vd["P-5"] = "HIT" if fe["ci"][0] > 0 else "miss"
    Vd["P-6"] = "HIT" if ce["ci"][0] > 0 else "miss"
    C = {c: T[c]["code"] for c in CELLS}
    if not C["TO"]:
        oc = "replication failed"
    elif C["BR"] or C["BO"]:
        oc = "a birth code evolves"
    elif C["TR"]:
        oc = "repetition suffices"
    else:
        oc = "task-relevant content needed"
    rep = {"interaction": st((A["TO"] - A["BO"]) - (A["TR"] - A["BR"]))}
    for c in CELLS:
        rep[f"eI-n0 {c}"] = st(V("eI", c) - n0); rep[f"eIc-n0 {c}"] = st(V("eIc", c) - n0)
    cells = {f"{arm}_{c}": dict(R=float(V(arm, c).mean()), DS=float(np.nanmean(V(arm, c, "DS")))) for arm in ARMS for c in CELLS}
    cells["n0"] = dict(R=float(n0.mean()))
    json.dump(dict(verdicts=Vd, OUTCOME=oc, tests=T, reported=rep, cells=cells), open(a.out, "w"), indent=1)
    print("written", a.out)


if __name__ == "__main__":
    main()
