"""E1m (batch 50; channel factorial): e1h_ratchet.py (batch 42, frozen) + two switches, the decoded output ALWAYS an
additive score on the current offers.
  --freq trial | birth   trial (default): a fresh message at every trial; birth: one message at the start of life
                         (trial 0) only.
  --content offers | rule  offers (default): the mentor encodes its values of the 8 current offers under a fresh slot
                         permutation (e1h); rule: the mentor encodes its 16-feature rule estimate under a fresh sign
                         frame s over the 16 features (stream seed + 6262), the receiver decodes u = s * (D bits) and
                         scores each current offer j as x_j . u / sqrt(F).
  With birth + rule the decoded rule is held for the whole life and scores every trial's offers; with birth + offers
  the score exists at trial 0 only (later trials have no message, score 0).
  Encoder E is k x 8 (offers) or k x 16 (rule); decoder D is 8 x k or 16 x k. Fixed code (f arms): offers as e1h;
  rule: bit j = sign of the framed estimate of rule feature j (j < k), decoder D[j, j] = B.LEVEL[0][0].
  Only decoders I and F (and n0) are supported outside trial + offers. At trial + offers, e1m reproduces e1h exactly in
  every e1h log column (checked before freezing); extra columns ds (decoded sign accuracy over the trials that have a
  non-tied score) and n_scored (mean number of such trials per life) are appended.
--- e1h docstring follows ---
E1h (batch 42; new line, paper 15): a PER-TRIAL MENTOR CHANNEL with an inherited or a within-life LEARNED decoder.
The world, the item maps, the Bayesian life, the tournament and selection are e1b's (paper 6), imported unchanged. The
channel is NOT papers 6/13's birth message: there is no birth message here (every child starts at the no-culture
prior). Instead, at each of the L = 40 trials of a child's life, its mentor (its tournament parent, with the knowledge
the parent ended its own life with) sends k bits about the S = 8 offers the child is looking at.

Per trial, for child n with offers o_1..o_S:
  mentor estimate   y_j = x_{o_j} . w_hat_par / sqrt(F) + memo_par(o_j)      (the parent's end-of-life knowledge)
  shared frame      a fresh random permutation pi of the S slots, per child and per trial (stream seed + 6161),
                    shared by sender and receiver; position p carries slot pi[p]. Slot positions carry no fixed
                    meaning, so a decoder (inherited or learned) cannot store anything about the world: only the
                    bits can tell the child which slot is good.
  sender            yc = y[pi] - mean(y);  evolved code: bits = sign(E yc), E (k x S) inherited;
                    fixed code (f arms, k = S): bits_p = sign(yc_p) ("is this slot above the mentor's mean?");
                    constant key (c arms): bits = +1 (no per-trial information).
  receiver          s' = D bits (S), unpermuted to slots: score[pi[p]] = s'[p]; choice value = own estimate + score.
  decoders          I (inherited): D is a gene (k x S per agent), founders 0, mutation SD_D per birth, no learning.
                    L (learned): D = 0 at birth and learned during life; nothing about D is inherited.
                    B (Baldwin): D starts at the inherited gene and is learned during life; children inherit the
                    gene (mutated), not the learned D.
                    F (fixed, ceiling): D = DELTA_F * identity (f arms only).
  learning signal   only what the child senses (never the hidden map or rule). Default --target own: at every trial
                    each position's row of D is fitted (LMS, rate ETA) to the child's OWN current estimate of that
                    offer, centred over the 8 offers: its beliefs come only from its own bites. Alternative
                    --target r (not used in batch 42): LMS on the chosen slot's row toward the tasted reward minus the
                    child's prior estimate; dev smoke showed it cannot learn a convention within 40 trials.
Arms: eI eL eB (evolved sender code) and eIc eLc eBc (their constant-key twins); fL (fixed sender code + learned
decoder: the positive control for the learning machinery); fF (fixed code + fixed decoder: the ceiling); n0 (no mentor).
Readouts per generation (mean over agents): R, R5, O as e1b; dacc_late / dacc_all = decoded sign accuracy, the share
of the S offers for which sign(score_j - mean score) = sign(v_j - mean v) (true payoffs; 0.5 when all scores tie),
over trials 31-40 / all trials; macc = the mentor's own sign accuracy (y in place of score); mbest = share of trials
in which the mentor's best offer is the truly best; dnorm = mean |D| at the end of life; lt (unused here; kept).
Generation 0 has no mentors (no bits, score 0).
  python e1h_ratchet.py --arm fL --tags _x0 --gens 400 --outdir DIR"""
import argparse
import csv
import json
import math
import os
import time
import zlib

import numpy as np

import e1b_ratchet as B

F, M, S, L, N = B.F, B.M, B.S, B.L, B.N
SD_E, SD_D = 0.05, 0.02
ETA = 0.02
DELTA_F = 0.5
TARGET = "own"
FREQ = "trial"
CONTENT = "offers"
ARMS = ("eI", "eL", "eB", "eIc", "eLc", "eBc", "fL", "fF", "n0")


def parse(arm):
    if arm not in ARMS:
        raise SystemExit(f"bad arm {arm}")
    return dict(sender={"e": "evo", "f": "fixed", "n": "none"}[arm[0]], dec=arm[1] if arm != "n0" else "-",
                key=arm.endswith("c"))


def live(rng, frng, X, v, lt, a, k, E, Dg, mwh, mmemo, mentor, frng2=None):
    """One generation's lives (vectorised over the N children). Returns R, R5, O, wh, ms, mc and the readouts."""
    n = N
    prec, b, ms, mc = B.decode(B.empty_msg(n), lt)  # no birth message: the no-culture prior
    P = np.zeros((n, F, F)); P[:, np.arange(F), np.arange(F)] = prec
    s2 = B.SIG_OBS ** 2 + B.SIG_EPS ** 2
    ar = np.arange(n)
    learn = a["dec"] in ("L", "B")
    rule = CONTENT == "rule"
    if a["dec"] == "I" or a["dec"] == "B":
        D = Dg.copy()
    elif a["dec"] == "F" and rule:
        D = np.zeros((n, F, k)); D[:, np.arange(min(k, F)), np.arange(min(k, F))] = B.LEVEL[0][0]
    elif a["dec"] == "F":
        D = np.broadcast_to(DELTA_F * np.eye(S), (n, S, S)).copy()
    else:
        D = np.zeros((n, S, k))
    ds_sum = np.zeros(n); ds_cnt = np.zeros(n); u_hold = None
    R = np.zeros(n); R5 = np.zeros(n); O = np.zeros(n)
    da_all = np.zeros(n); da_late = np.zeros(n); macc = np.zeros(n); mbest = np.zeros(n)
    use = mentor and a["sender"] != "none"
    for t in range(L):
        wh = np.linalg.solve(P, b[:, :, None])[:, :, 0]
        off = rng.integers(0, M, size=(n, S))
        own = (X[off] @ wh[:, :, None])[:, :, 0] / math.sqrt(F) + np.take_along_axis(ms / (mc + B.KAPPA), off, 1)
        tv = v[off]
        tsg = np.sign(tv - tv.mean(1, keepdims=True))
        send = use and (FREQ == "trial" or t == 0)
        if use and rule:
            y = (X[off] @ mwh[:, :, None])[:, :, 0] / math.sqrt(F) + np.take_along_axis(mmemo, off, 1)
            if send:  # rule content: framed rule estimate -> decoded rule -> scores on the current offers
                sfr = frng2.choice((-1.0, 1.0), size=(n, F))
                z = sfr * mwh
                if a["key"]:
                    bits = np.ones((n, k))
                elif a["sender"] == "fixed":
                    bits = np.where(z[:, :k] >= 0, 1.0, -1.0)
                else:
                    bits = np.where(np.einsum("nkf,nf->nk", E, z) >= 0, 1.0, -1.0)
                u_hold = np.einsum("nfk,nk->nf", D, bits) * sfr
            score = (X[off] @ u_hold[:, :, None])[:, :, 0] / math.sqrt(F)
            macc += (np.sign(y - y.mean(1, keepdims=True)) == tsg).mean(1)
            mbest += (y.argmax(1) == tv.argmax(1))
        elif use and not send:  # offers content, birth frequency, after trial 0: no message
            y = (X[off] @ mwh[:, :, None])[:, :, 0] / math.sqrt(F) + np.take_along_axis(mmemo, off, 1)
            score = np.zeros((n, S))
            macc += (np.sign(y - y.mean(1, keepdims=True)) == tsg).mean(1)
            mbest += (y.argmax(1) == tv.argmax(1))
        elif use:
            y = (X[off] @ mwh[:, :, None])[:, :, 0] / math.sqrt(F) + np.take_along_axis(mmemo, off, 1)
            pi = np.argsort(frng.random((n, S)), 1)  # position p carries slot pi[p]
            yc = np.take_along_axis(y, pi, 1); yc = yc - yc.mean(1, keepdims=True)
            if a["key"]:
                bits = np.ones((n, k))
            elif a["sender"] == "fixed":
                bits = np.where(yc >= 0, 1.0, -1.0)
            else:
                bits = np.where(np.einsum("nks,ns->nk", E, yc) >= 0, 1.0, -1.0)
            sp = np.einsum("nsk,nk->ns", D, bits)
            score = np.zeros((n, S)); np.put_along_axis(score, pi, sp, 1)
            macc += (np.sign(y - y.mean(1, keepdims=True)) == tsg).mean(1)
            mbest += (y.argmax(1) == tv.argmax(1))
        else:
            score = np.zeros((n, S))
        sc = score - score.mean(1, keepdims=True)
        tie = np.abs(sc).max(1) < 1e-12
        acc = np.where(tie, 0.5, (np.sign(sc) == tsg).mean(1))
        ds_sum += np.where(tie, 0.0, acc); ds_cnt += (~tie)
        da_all += acc
        if t >= L - 10:
            da_late += acc
        val = own + score
        ch = val.argmax(1)
        ex = rng.random(n) < B.EXPL
        ch = np.where(ex, rng.integers(0, S, n), ch)
        it = off[ar, ch]
        r = v[it] + rng.normal(0, B.SIG_OBS, n)
        O += v[off].max(1)
        R += r
        if t < 5:
            R5 += r
        if use and learn and TARGET == "r":  # LMS on the chosen slot's row, from the child's own bite outcome
            err = (r - own[ar, ch]) - score[ar, ch]
            pstar = np.argmax(pi == ch[:, None], 1)
            D[ar, pstar, :] += ETA * err[:, None] * bits
        elif use and learn:  # TARGET "own": every position's row predicts the child's own centred estimate
            oc = np.take_along_axis(own - own.mean(1, keepdims=True), pi, 1)
            D += ETA * (oc - (sp - sp.mean(1, keepdims=True)))[:, :, None] * bits[:, None, :]
        x = X[it] / math.sqrt(F)
        P += x[:, :, None] * x[:, None, :] / s2
        b += x * r[:, None] / s2
        res = r - (x * wh).sum(1)
        ms[ar, it] += res
        mc[ar, it] += 1.0
    wh = np.linalg.solve(P, b[:, :, None])[:, :, 0]
    rd = dict(dacc_all=da_all / L, dacc_late=da_late / 10, macc=macc / L, mbest=mbest / L,
              dnorm=np.abs(D).mean((1, 2)), ds_sum=ds_sum, ds_cnt=ds_cnt)
    return R / L, R5 / 5, O / L, wh, ms, mc, rd, use


def run(arm, tag, G, lw, k):
    a = parse(arm)
    seed = zlib.crc32(f"e1b|{tag}".encode()) % (2 ** 31)  # same world as e1b for the same tag
    rng = np.random.default_rng(seed)
    w = B.new_world(rng)
    X, v = B.new_map(rng, w)
    grng = np.random.default_rng(seed + 9090)
    frng = np.random.default_rng(seed + 6161)
    frng2 = np.random.default_rng(seed + 6262)
    lt = np.full(N, B.LT0)
    din = F if CONTENT == "rule" else S
    E = grng.normal(0, 1, (N, k, din)) if a["sender"] == "evo" else None
    Dg = np.zeros((N, din, k))
    mwh = np.zeros((N, F)); mmemo = np.zeros((N, M))
    for g in range(G):
        R, R5, O, wh, ms, mc, rd, used = live(rng, frng, X, v, lt, a, k, E, Dg, mwh, mmemo, g > 0, frng2)
        tot = rd["ds_cnt"].sum()
        ds = round(float(rd["ds_sum"].sum() / tot), 5) if tot > 0 else float("nan")
        f = lambda x: round(float(np.mean(x)), 5) if used else float("nan")
        lw.writerow([tag, g, round(R.mean(), 5), round(R5.mean(), 5), round(O.mean(), 5), round(lt.mean(), 5),
                     round(float(rd["dacc_all"].mean()), 5), round(float(rd["dacc_late"].mean()), 5),
                     f(rd["macc"]), f(rd["mbest"]), round(float(rd["dnorm"].mean()), 5), ds,
                     round(float(rd["ds_cnt"].mean()), 3)])
        cand = rng.integers(0, N, size=(N, 3))
        par = cand[np.arange(N), R[cand].argmax(1)]
        mwh = wh[par].copy()
        mmemo = np.where(mc > 0, ms / (mc + B.KAPPA), 0.0)[par]
        if a["sender"] == "evo":
            E = E[par] + grng.normal(0, SD_E, E.shape)
        if a["dec"] in ("I", "B"):
            Dg = Dg[par] + grng.normal(0, SD_D, Dg.shape)
        lt = lt[par] + rng.normal(0, B.SD_LT, N)


def main():
    global ETA, DELTA_F, TARGET, FREQ, CONTENT
    ap = argparse.ArgumentParser()
    ap.add_argument("--arm", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--gens", type=int, default=400)
    ap.add_argument("--k", type=int, default=S)
    ap.add_argument("--eta", type=float, default=ETA)
    ap.add_argument("--delta", type=float, default=DELTA_F)
    ap.add_argument("--target", default=TARGET, choices=("r", "own"))
    ap.add_argument("--freq", default=FREQ, choices=("trial", "birth"))
    ap.add_argument("--content", default=CONTENT, choices=("offers", "rule"))
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--device", default="cpu")
    a = ap.parse_args()
    ETA, DELTA_F, TARGET, FREQ, CONTENT = a.eta, a.delta, a.target, a.freq, a.content
    if (FREQ, CONTENT) != ("trial", "offers") and parse(a.arm)["dec"] in ("L", "B"):
        raise SystemExit("learned decoders are supported only at --freq trial --content offers")
    pa = parse(a.arm)
    k = S if pa["sender"] == "fixed" else a.k
    os.makedirs(a.outdir, exist_ok=True)
    t0 = time.time()
    src = open(os.path.abspath(__file__), "rb").read()
    cfg = dict(exp="E1m", arm=a.arm, tags=a.tags.split(","), gens=a.gens, code_crc32=zlib.crc32(src),
               consts=dict(SENDER=pa["sender"], DEC=pa["dec"], KEY=int(pa["key"]), K=k, S=S, ETA=ETA,
                           DELTA_F=DELTA_F, TARGET=TARGET, SD_E=SD_E, SD_D=SD_D, CHANNEL="per-trial mentor",
                           FREQ=FREQ, CONTENT=CONTENT))
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    with open(os.path.join(a.outdir, "log.csv"), "w", newline="") as lf:
        lw = csv.writer(lf)
        lw.writerow(["tag", "gen", "R", "R5", "O", "lt", "dacc_all", "dacc_late", "macc", "mbest", "dnorm", "ds", "n_scored"])
        for tag in a.tags.split(","):
            run(a.arm, tag, a.gens, lw, k)
            lf.flush()
    cfg["minutes"] = round((time.time() - t0) / 60, 3)
    json.dump(cfg, open(os.path.join(a.outdir, "config.json"), "w"), indent=1)
    print(json.dumps(dict(arm=a.arm, minutes=cfg["minutes"])))


if __name__ == "__main__":
    main()
