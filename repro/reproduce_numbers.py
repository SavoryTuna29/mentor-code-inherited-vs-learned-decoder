"""Paper 15: re-derive every number quoted in paper.md from the shipped run outputs (numpy only; no simulator is run).
    python reproduce_numbers.py      # prints each number with its label and writes numbers.json
Label prefixes:
  C.  hash checks (raw, LF-normalised or CRLF bytes; C.sha.*.match records which) and run counts
  F.  batch 42, per-trial mentor channel: inherited vs within-life learned decoder (b42_score.py); F.mancheck
  G.  batch 46, replication on the amd class and life length 40/80/160 (b46_score.py); G.mancheck
  X.  post hoc numbers added after red-team review 1 (analysis/p15_rt1.py; batches 42 and 46 runs)
  Y.  post hoc numbers added after red-team review 2 (analysis/p15_rt2.py; batch 49 runs)
  J.  post hoc numbers added after the version 2 red-team pass (analysis/p15_v2.py; batch 50 runs)
  I.  batch 50, the channel factorial (frequency x content; b50_score.py; version 2); I.mancheck
  H.  batch 49, life length 240/320: does the learned decoder overtake? (b49_score.py); H.mancheck (if shipped)
Interval values are {mean, ci: [2.5%, 97.5%], ...} (percentile bootstrap over seeds, B 10000, seed 12345)."""
import hashlib
import json
import os
import subprocess
import sys

H = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(H, "..", "prereg")
_42, _46, _49 = "b42_mentor_decoder.sha256", "b46_life_length.sha256", "b49_crossover.sha256"
_50 = "b50_channel_factorial.sha256"
REG = {"e1b_ratchet.py": (_42, _46), "e1h_ratchet.py": (_42, _46), "mancheck.py": (_42, _46),
       "b42_score.py": (_42,), "../prereg/mancheck_b42.json": (_42,), "runs/b42_queue_msi.json": (_42,),
       "../prereg/b42_mentor_decoder.md": (_42,),
       "e1k_ratchet.py": (_46,), "b46_score.py": (_46,), "../prereg/mancheck_b46.json": (_46,),
       "runs/b46_queue_nuc.json": (_46,), "../prereg/b46_life_length.md": (_46,)}
if os.path.exists(os.path.join(P, _49)):
    REG.update({"e1k_ratchet.py": (_46, _49), "e1b_ratchet.py": (_42, _46, _49), "e1h_ratchet.py": (_42, _46, _49),
                "mancheck.py": (_42, _46, _49), "b49_score.py": (_49,), "../prereg/mancheck_b49.json": (_49,),
                "runs/b49_queue_nuc.json": (_49,), "../prereg/b49_crossover.md": (_49,)})
REG.update({"e1m_ratchet.py": (_50,), "b50_score.py": (_50,), "../prereg/mancheck_b50.json": (_50,),
            "runs/b50_queue_msi.json": (_50,), "../prereg/b50_channel_factorial.md": (_50,)})
REG["e1h_ratchet.py"] = REG["e1h_ratchet.py"] + (_50,)
REG["e1b_ratchet.py"] = REG["e1b_ratchet.py"] + (_50,)
REG["mancheck.py"] = REG["mancheck.py"] + (_50,)
OUT = {}


def hash_match(path, reg_hash):
    raw = open(path, "rb").read()
    lf = raw.replace(b"\r\n", b"\n")
    for mode, b in (("raw", raw), ("lf", lf), ("crlf", lf.replace(b"\n", b"\r\n"))):
        if hashlib.sha256(b).hexdigest() == reg_hash:
            return mode
    return None


def registered(regfile, path):
    base = os.path.basename(path)
    for line in open(os.path.join(P, regfile), encoding="utf-8"):
        p = line.split()
        if len(p) == 2 and os.path.basename(p[1].lstrip("*")) == base:
            return p[0]
    raise SystemExit(f"{path} not in {regfile}")


def run(args, check=True, capture=False):
    return subprocess.run([sys.executable] + args, cwd=H, check=check, text=True,
                          stdout=subprocess.PIPE if capture else subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          env=dict(os.environ, PYTHONIOENCODING="utf-8"))


def mancheck(spec):
    r = run(["mancheck.py", spec, "--root", "runs/j2live"], check=False, capture=True)
    return dict(passed=r.returncode == 0, lines=[ln for ln in r.stdout.splitlines() if not ln.startswith("PASS field")])


def flat(prefix, d, depth=0):
    for k, v in d.items():
        key = f"{prefix}.{k}"
        if isinstance(v, dict) and not ({"mean", "ci"} <= set(v)) and depth < 3:
            flat(key, v, depth + 1)
        else:
            OUT[key] = v


def main():
    for path, regs in REG.items():
        for reg in regs:
            mode = hash_match(os.path.join(H, path), registered(reg, path))
            OUT[f"C.sha.{os.path.basename(path)}.{reg.split('.')[0]}"] = dict(matches_registered=mode is not None, match=mode)
            if mode is None:
                raise SystemExit(f"{path} does not match its registered hash in {reg}")
    batches = [("F", "mancheck_b42.json", "b42_score.py", "b42_score.json"),
               ("G", "mancheck_b46.json", "b46_score.py", "b46_score.json")]
    if os.path.exists(os.path.join(H, "runs", "j2live", "e1k_eI_L320_b49_0", "log.csv")):
        batches.append(("H", "mancheck_b49.json", "b49_score.py", "b49_score.json"))
    for key, spec, score, out in batches:
        OUT[f"{key}.mancheck"] = mancheck(os.path.join("..", "prereg", spec))
        run([score])
        flat(key, json.load(open(os.path.join(H, "runs", out))))
    batches.append(("I", "mancheck_b50.json", "b50_score.py", "b50_score.json"))
    for key, spec, score, out in batches[-1:]:
        OUT[f"{key}.mancheck"] = mancheck(os.path.join("..", "prereg", spec))
        run([score])
        flat(key, json.load(open(os.path.join(H, "runs", out))))
    run(["analysis/p15_rt1.py"])
    flat("X", json.load(open(os.path.join(H, "runs", "p15_rt1.json"))))
    run(["analysis/p15_rt2.py"])
    flat("Y", json.load(open(os.path.join(H, "runs", "p15_rt2.json"))))
    run(["analysis/p15_v2.py"])
    flat("J", json.load(open(os.path.join(H, "runs", "p15_v2.json"))))
    jd = os.path.join(H, "runs", "j2live")
    OUT["C.jobs"] = {b: sum(1 for d in os.listdir(jd) if f"_{b}_" in d) for b in ("b42", "b46", "b49", "b50")}
    json.dump(OUT, open(os.path.join(H, "numbers.json"), "w"), indent=1, default=float)
    for k, v in OUT.items():
        print(k, json.dumps(v, default=float))


if __name__ == "__main__":
    main()
