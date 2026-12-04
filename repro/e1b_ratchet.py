"""E1b: bandwidth-limited cultural ratchet, rebuilt after the E1 red team (designs/b2_batch2.md section 2;
fleet/c2/out/20261130-115916_alife_e1_redteam.md). numpy, CPU, 1 thread.

What changed from e1_ratchet.py (E1), point by point against the red team:
  A (requirement leak, rule bits capped at F, decoder = truth): the world has continuous rule magnitudes, and the rule
    code is a BIT-PLANE code over F features x Q planes (plane 0 = signs, planes 1..Q-1 = magnitude bits of |w_hat|
    as equal-probability bins of the half-normal prior). Every extra rule bit up to F*Q = 64 adds information; nothing
    decodes to the truth by convention (a sign-only feature decodes to the prior median magnitude).
  E1 (p neutral): memo entries are residuals of the sender's item-value estimate RELATIVE TO THE DECODED RULE the
    receiver will hold, so more rule bits shrink what the memo has to carry, and p trades rule against memo for every
    k <= 64 (at k = 128 the rule is full for p >= 0.5; disclosed).
  C (content-free control = misinformation): ctrl "foreign" = the focal children receive real messages, in the same
    code and at the same capacity, from a donor population that evolves in parallel in an INDEPENDENT world (own w,
    own maps, normal culture). Same statistics, no information about the focal world.
  E2 (ceiling beaten): the transfer test and the ceiling share common random numbers (one generator per transfer map,
    re-seeded identically for every evaluation and for the ceiling), and the ceiling is the BEST of a trust grid
    with the true w as the message (the true rule at moderate trust can beat it at 1e4).

World. M items with F binary features x in {-1,+1}^F. Hidden rule w = sign * magnitude, signs uniform, |w_f| iid
half-normal(1). Item payoff v_i = w.x_i / sqrt(F) + eps_i, eps_i ~ N(0, SIG_EPS) (map-specific, does not transfer).
Life, selection, genes (p, lt) and readouts as in E1.
  python e1b_ratchet.py --arm k16 --tags _b2e00,_b2e01 --outdir runs/j2live/e1b_k16_b2e0
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import csv  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import time  # noqa: E402
import zlib  # noqa: E402

import numpy as np  # noqa: E402
from statistics import NormalDist  # noqa: E402

F, M, S, L, N = 16, 64, 8, 40, 100
Q = 4                               # planes per feature: 1 sign + 3 magnitude bits (8 equal-probability bins)
SIG_EPS, SIG_OBS = 0.5, 1.0
EXPL, KAPPA, DELTA, C_MSG = 0.1, 1.0, 0.5, 2.0
LAM0 = 1.0
TOUR, P0, LT0, SD_P, SD_LT = 3, 0.5, math.log(10.0), 0.05, 0.1
R_T, TEVAL = 3, 25
IDX_BITS = int(math.log2(M)) + 1
TC_TRUST = (math.log(3.0), math.log(10.0), math.log(30.0), math.log(100.0), math.log(1e4))
NB = 2 ** (Q - 1)                   # magnitude bins
_ND = NormalDist()
# |w| ~ half-normal(1): bin edges at equal probability; bin b covers quantiles [b/NB, (b+1)/NB]
EDGES = np.array([_ND.inv_cdf(0.5 + 0.5 * q / NB) if q < NB else math.inf for q in range(NB + 1)])
EDGES[0] = 0.0


def hn_median(q0, q1):
    """Median of |w| ~ half-normal(1) restricted to the quantile range [q0, q1] of |w|."""
    return _ND.inv_cdf(0.5 + 0.5 * (q0 + q1) / 2)


# decoded magnitude for a known bit prefix: level[j][b] = median of the bins sharing the top j bits b
LEVEL = [np.array([hn_median(b / 2 ** j, (b + 1) / 2 ** j) for b in range(2 ** j)]) for j in range(Q)]


def mag_bin(a):
    """|w_hat| -> bin index 0..NB-1 (equal-probability bins of the half-normal prior)."""
    return np.clip(np.searchsorted(EDGES, a, side="right") - 1, 0, NB - 1)


def new_world(rng):
    return rng.choice((-1.0, 1.0), size=F) * np.abs(rng.normal(0, 1, F))


def new_map(rng, w):
    X = rng.choice((-1.0, 1.0), size=(M, F))
    v = X @ w / math.sqrt(F) + rng.normal(0, SIG_EPS, M)
    return X, v


def empty_msg(n):
    return dict(mr=np.zeros((n, F)), mm=np.zeros((n, F)), ki=np.zeros((n, M)), kc=np.zeros((n, M)))


def decode(msg, lt):
    lam = np.exp(lt)[:, None]
    prec = np.where(msg["mm"] > 0, lam, LAM0)
    return prec, prec * msg["mr"], msg["ki"].copy(), msg["kc"].copy()


def live(rng, X, v, msg, lt, curve=None):
    n = lt.shape[0]
    prec, b, ms, mc = decode(msg, lt)
    P = np.zeros((n, F, F))
    P[:, np.arange(F), np.arange(F)] = prec
    s2 = SIG_OBS ** 2 + SIG_EPS ** 2
    R = np.zeros(n); R5 = np.zeros(n); O = np.zeros(n)
    ar = np.arange(n)
    for t in range(L):
        wh = np.linalg.solve(P, b[:, :, None])[:, :, 0]
        off = rng.integers(0, M, size=(n, S))
        val = (X[off] @ wh[:, :, None])[:, :, 0] / math.sqrt(F) + np.take_along_axis(ms / (mc + KAPPA), off, 1)
        ch = val.argmax(1)
        ex = rng.random(n) < EXPL
        ch = np.where(ex, rng.integers(0, S, n), ch)
        it = off[ar, ch]
        r = v[it] + rng.normal(0, SIG_OBS, n)
        O += v[off].max(1)
        R += r
        if t < 5:
            R5 += r
        if curve is not None:
            curve[t] += r.mean()
        x = X[it] / math.sqrt(F)
        P += x[:, :, None] * x[:, None, :] / s2
        b += x * r[:, None] / s2
        res = r - (x * wh).sum(1)
        ms[ar, it] += res
        mc[ar, it] += 1.0
    wh = np.linalg.solve(P, b[:, :, None])[:, :, 0]
    return R / L, R5 / 5, O / L, wh, ms, mc


def rule_code(wh, br):
    """Bit-plane rule code. br (n,) rule bits. Bit order: plane 0 (signs) for features 0..F-1, then plane 1 (magnitude
    MSB) for features 0..F-1, ... Returns decoded prior mean mr (n, F) and covered mask mm (n, F)."""
    n = wh.shape[0]
    br = np.minimum(br, F * Q)
    nplanes = np.zeros((n, F), int)  # planes known per feature
    for pl in range(Q):
        nplanes += (np.arange(F)[None, :] + pl * F) < br[:, None]
    sg = np.where(wh >= 0, 1.0, -1.0)
    mb = mag_bin(np.abs(wh))  # full 3-bit bin
    mag = np.zeros((n, F))
    for j in range(Q):  # j magnitude bits known (j = nplanes - 1)
        sel = nplanes == j + 1
        if sel.any():
            pref = mb >> (Q - 1 - j)
            mag[sel] = LEVEL[j][pref[sel]]
    mm = (nplanes > 0).astype(float)
    return sg * mag * mm, mm


def encode(rng, k, p, wh, ms, mc, X):
    """k-bit message per agent (k = 0, int, or inf). X: the training map (memo residuals vs the decoded rule)."""
    n = wh.shape[0]
    msg = empty_msg(n)
    if k == 0:
        return msg
    if k == math.inf:
        msg["mr"][:] = wh
        msg["mm"][:] = 1.0
        msg["ki"][:] = np.where(mc > 0, ms / (mc + KAPPA), 0.0) * C_MSG
        msg["kc"][:] = np.where(mc > 0, C_MSG, 0.0)
        return msg
    br = np.minimum(F * Q, np.rint(p * k)).astype(int)
    nm = (k - br) // IDX_BITS
    mr, mm = rule_code(wh, br)
    msg["mr"][:] = mr
    msg["mm"][:] = mm
    # sender's item-value estimate minus what the receiver's decoded rule already predicts (prior mean LAM0 * 0 where
    # uncovered): the memo carries only what the transmitted rule misses
    memo = np.where(mc > 0, ms / (mc + KAPPA), 0.0)
    est = (X[None, :, :] @ wh[:, :, None])[:, :, 0] / math.sqrt(F) + memo
    base = (X[None, :, :] @ mr[:, :, None])[:, :, 0] / math.sqrt(F)
    res = np.where(mc > 0, est - base, 0.0)
    order = np.argsort(-np.abs(res) - (mc > 0) * 1e-9, axis=1, kind="stable")
    for i in range(n):
        if nm[i] <= 0:
            continue
        idx = order[i, :nm[i]]
        idx = idx[mc[i, idx] > 0]
        msg["ki"][i, idx] = np.where(res[i, idx] >= 0, 1.0, -1.0) * DELTA * C_MSG
        msg["kc"][i, idx] = C_MSG
    return msg


def take(msg, ix):
    return {kk: vv[ix].copy() for kk, vv in msg.items()}


def bits_used(msg):
    return msg["mm"].sum(1), (msg["kc"] > 0).sum(1)


def tlive(seed, j, X, v, msg, lt):
    """Transfer life on map j with its own generator, re-seeded identically every call (common random numbers)."""
    return live(np.random.default_rng([seed, 777, j]), X, v, msg, lt)


def ceiling(seed, tmaps, w):
    """Best perfect-knowledge culture: the true w as the message at the best trust of TC_TRUST, CRN with the test."""
    best = -math.inf
    for lt0 in TC_TRUST:
        m = empty_msg(N); m["mr"][:] = w; m["mm"][:] = 1.0
        r = np.mean([tlive(seed, j, X, v, m, np.full(N, lt0))[0].mean() for j, (X, v) in enumerate(tmaps)])
        best = max(best, float(r))
    return best


class Pop:
    def __init__(self, rng, k):
        self.k = k
        self.p = np.full(N, P0); self.lt = np.full(N, LT0)
        self.msg = empty_msg(N)
        self.rng = rng


def arm_spec(arm):
    """arm -> (k, ctrl, p_fixed). k0 k4 k8 k16 k32 k64 k128 kinf; f16 f64 = foreign at k16 / k64; k64p1 k64p25 =
    k64 with p fixed at 1.0 / 0.25 (no p mutation)."""
    if arm.startswith("f"):
        return int(arm[1:]), "foreign", None
    if arm == "k64p1":
        return 64, "", 1.0
    if arm == "k64p25":
        return 64, "", 0.25
    ks = arm[1:]
    return (math.inf if ks == "inf" else int(ks)), "", None


def run(arm, tag, G, lw, tw, curve_rows):
    k, ctrl, pfix = arm_spec(arm)
    seed = zlib.crc32(f"e1b|{tag}".encode()) % (2 ** 31)   # same tag = same world in every arm (paired)
    rng = np.random.default_rng(seed)
    w = new_world(rng)
    X, v = new_map(rng, w)
    trng = np.random.default_rng(seed + 777)
    tmaps = [new_map(trng, w) for _ in range(R_T)]
    TC = ceiling(seed, tmaps, w)
    if ctrl == "foreign":  # donor: independent world and its own evolutionary stream; normal culture at the same k
        drng = np.random.default_rng(seed + 4242)
        dw = new_world(drng)
        dX, dv = new_map(drng, dw)
        dp, dlt, dmsg = np.full(N, P0), np.full(N, LT0), empty_msg(N)
    p = np.full(N, P0 if pfix is None else pfix); lt = np.full(N, LT0)
    msg = empty_msg(N)
    curve = np.zeros(L); ncur = 0
    for g in range(G):
        cur = curve if g >= 2 * G // 3 else None
        R, R5, O, wh, ms, mc = live(rng, X, v, msg, lt, cur)
        ncur += cur is not None
        out = encode(rng, k, p, wh, ms, mc, X)
        if ctrl == "foreign":
            dR, _, _, dwh, dms, dmc = live(drng, dX, dv, dmsg, dlt)
            dout = encode(drng, k, dp, dwh, dms, dmc, dX)
        _, mn = bits_used(out)
        rb = np.zeros(N) if k in (0, math.inf) else np.minimum(F * Q, np.rint(p * k))  # rule BITS sent (not features)
        cov = out["mm"] > 0
        so = float(((out["mr"] * w[None, :]) > 0)[cov].mean()) if cov.any() else float("nan")
        merr = float(np.abs(np.abs(out["mr"]) - np.abs(w)[None, :])[cov].mean()) if cov.any() else float("nan")
        lw.writerow([tag, g, round(R.mean(), 5), round(R5.mean(), 5), round(O.mean(), 5), round(p.mean(), 5),
                     round(lt.mean(), 5), round(so, 5), round(merr, 5), round(float(rb.mean()), 3), round(float(mn.mean()), 3)])
        if g % TEVAL == 0 or g == G - 1:
            sent = dout if ctrl == "foreign" else out  # what the focal children would receive
            tm = dict(sent, ki=np.zeros((N, M)), kc=np.zeros((N, M)))  # memo indices exist on the training map only
            tr = np.mean([[a.mean(), b5.mean(), o.mean()] for (a, b5, o, *_) in
                          (tlive(seed, j, Xt, vt, tm, lt) for j, (Xt, vt) in enumerate(tmaps))], 0)
            tw.writerow([tag, g, *(round(float(x), 5) for x in tr), round(TC, 5)])
        cand = rng.integers(0, N, size=(N, 3))
        par = cand[np.arange(N), R[cand].argmax(1)]
        if ctrl == "foreign":
            dcand = drng.integers(0, N, size=(N, 3))
            dpar = dcand[np.arange(N), dR[dcand].argmax(1)]
            msg = take(dout, dpar)  # focal children get donor messages; donor children too (normal culture there)
            dmsg = take(dout, dpar)
            dp = np.clip(dp[dpar] + drng.normal(0, SD_P, N), 0.0, 1.0)
            dlt = dlt[dpar] + drng.normal(0, SD_LT, N)
        else:
            msg = take(out, par)
        p = np.full(N, pfix) if pfix is not None else np.clip(p[par] + rng.normal(0, SD_P, N), 0.0, 1.0)
        lt = lt[par] + rng.normal(0, SD_LT, N)
    for t in range(L):
        curve_rows.writerow([tag, t, round(curve[t] / max(1, ncur), 5)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", default="k16")
    ap.add_argument("--tags", default="_dev0")
    ap.add_argument("--gens", type=int, default=300)
    ap.add_argument("--outdir", default="")
    ap.add_argument("--device", default="cpu")  # remote_pool passes it; ignored
    a = ap.parse_args()
    od = a.outdir or os.path.join("runs", "j2live", f"e1b_{a.arm}")
    os.makedirs(od, exist_ok=True)
    t0 = time.time()
    tags = a.tags.split(",")
    src = open(os.path.abspath(__file__), "rb").read()
    cfg = dict(exp="E1b", arm=a.arm, spec=str(arm_spec(a.arm)), tags=tags, gens=a.gens, code_crc32=zlib.crc32(src),
               consts=dict(F=F, M=M, S=S, L=L, N=N, Q=Q, SIG_EPS=SIG_EPS, SIG_OBS=SIG_OBS, EXPL=EXPL, KAPPA=KAPPA,
                           DELTA=DELTA, C_MSG=C_MSG, LAM0=LAM0, TOUR=TOUR, P0=P0, LT0=LT0, SD_P=SD_P, SD_LT=SD_LT,
                           R_T=R_T, TEVAL=TEVAL))
    json.dump(cfg, open(os.path.join(od, "config.json"), "w"), indent=1)
    with open(os.path.join(od, "log.csv"), "w", newline="") as lf, \
            open(os.path.join(od, "transfer.csv"), "w", newline="") as tf, \
            open(os.path.join(od, "curve.csv"), "w", newline="") as cf:
        lw, tw, cw = csv.writer(lf), csv.writer(tf), csv.writer(cf)
        lw.writerow(["tag", "gen", "R", "R5", "O", "p", "lt", "sign_ok", "mag_err", "rule_bits", "memo_n"])
        tw.writerow(["tag", "gen", "TR", "TR5", "TO", "TC"])
        cw.writerow(["tag", "trial", "r"])
        for tag in tags:
            run(a.arm, tag, a.gens, lw, tw, cw)
            lf.flush(); tf.flush(); cf.flush()
    cfg["minutes"] = round((time.time() - t0) / 60, 3)
    json.dump(cfg, open(os.path.join(od, "config.json"), "w"), indent=1)
    print(json.dumps(dict(arm=a.arm, n=len(tags), minutes=cfg["minutes"])), flush=True)


if __name__ == "__main__":
    main()
