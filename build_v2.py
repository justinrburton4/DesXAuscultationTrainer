"""Build the v2-only clip manifest (v2/clips.json) from real recordings with their TRUE recording site.

Usage: python build_v2.py ["New data" dir]     (default: ./New data)
       python build_v2.py --docs                (only rewrite docs/VIGNETTES.md from v2/vignettes.json)
Writes new clips to sounds/v2/ and v2/clips.json. v1 (index.html, sounds.json) is untouched.
Safe to re-run: sounds/v2/ is rebuilt from scratch.

Every clip records where it was actually recorded ("at"): a v2 heart node code, or a key of
v2/sites.json "recordingSites" for lung clips. The page decides where a clip may play from that
(rules P1-P6 in docs/DATA_PLAN.md), so nothing here invents a location.

Sources
  BMD-HS     adults, echo-confirmed AS/AR/MR/MS/MVP and normals, each patient recorded at the aortic,
             pulmonic, tricuspid and mitral areas. One position per patient so the four sites compare.
  CirCor     children, recorded at the same four valve areas; the annotator logged at which areas the
             murmur is heard and where it is loudest, so each clip says "heard here" or "not heard here".
  HF_Lung_V1 adult hospital patients, multichannel device at logged rib spaces (L1-L8). Labelled
             per event (crackles, wheeze, rhonchi); no diagnoses. Stridor at chest sites is not used.
  ICBHI 2017 tracheal recordings play at the trachea. Chest recordings only log side (front/lateral/back),
             so normals use the normal-zone rule (P4), and adventitious ones are used only when the
             patient's diagnosis makes them diffuse (P3: wheeze in asthma/COPD, crackles in COPD).
             Ages, sexes and diagnoses come from the two ICBHI challenge text files if present
             (see icbhi_meta); children are marked so child cases can use child lung normals.
  RespiratoryDatabase@TR is not imported: it has one COPD grade per patient and no per-sound labels, and
             its front channels (L4/R4, L6/R6) have no exact spot, so no clip could be placed honestly.
  HLS-CMDS   manikin clips already in sounds/ are referenced in place (not copied).
"""
import csv, json, re, shutil, sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.signal import butter, sosfiltfilt

from build_extra import RATE, read_wav, to_rate, noise_score, s1_windows, lung_label, write_wav

here = Path(__file__).parent
DATA = next((Path(a) for a in sys.argv[1:] if not a.startswith("--")), here / "New data")
OUT = here / "sounds" / "v2"
HEART_NODE = {"Aor": "AO", "Pul": "PUL", "Tri": "TRI", "Mit": "MIT",      # BMD-HS
              "AV": "AO", "PV": "PUL", "TV": "TRI", "MV": "MIT"}          # CirCor
rng = np.random.default_rng(7)                                            # reproducible picks
clips = []

# ---------- audio helpers ----------
def loop_seg(x, a, n, xf_ms=40):
    """n samples starting at a, with the tail crossfaded into the head so the clip loops without a click."""
    xf = int(RATE * xf_ms / 1000)
    seg = x[a:a + n + xf].copy()
    if len(seg) < n + xf: return None
    r = np.linspace(0, 1, xf)
    out = seg[:n].copy()
    out[:xf] = seg[:xf] * r + seg[n:n + xf] * (1 - r)
    return out

def heart_period(x):
    """Beat length in seconds from the autocorrelation of the 25-150 Hz envelope (0.35-1.6 s)."""
    env = np.abs(sosfiltfilt(butter(4, [25, 150], "bandpass", fs=RATE, output="sos"), x))
    env = sosfiltfilt(butter(2, 15, fs=RATE, output="sos"), env)[::40]       # 100 Hz
    env = env - env.mean()
    ac = np.correlate(env, env, "full")[len(env) - 1:]
    lo, hi = 35, 160
    k = lo + int(np.argmax(ac[lo:hi]))
    return k / 100

def best_heart_window(x, target=7.0):
    """A low-noise window of whole beats (about target s) so the loop keeps the rhythm."""
    T = heart_period(x)
    n = int(round(max(1, round(target / T)) * T * RATE))
    best = None
    for a in range(int(0.5 * RATE), len(x) - n - RATE // 10, RATE // 4):
        s = noise_score(x[a:a + n])
        if best is None or s < best[0]: best = (s, a)
    return best and (best[0], best[1], n)

def save(name, seg):
    write_wav(OUT / name, seg)
    return f"sounds/v2/{name}"

# ---------- heart: BMD-HS ----------
DX = {"AS": "aortic stenosis", "AR": "aortic regurgitation", "MR": "mitral regurgitation", "MS": "mitral stenosis"}
def bmd(per_class=4):
    d = DATA / "BMD-HS" / "repo"
    meta = {r["patient_id"]: r for r in csv.DictReader(open(d / "additional_metadata.csv"))}
    classes = defaultdict(list)
    for r in csv.DictReader(open(d / "train.csv")):
        pid = r["patient_id"]
        les = []
        if r["N"] == "N/A": cond, dx = "Mitral valve prolapse", "mitral valve prolapse"
        elif r["N"] == "1": cond, dx = "Normal", "no valve disease on echo"
        else:
            les = [k for k in DX if r[k] == "1"]
            dx = " and ".join(DX[k] for k in les)
            cond = {("AS",): "Aortic stenosis", ("AR",): "Aortic regurgitation", ("MR",): "Mitral regurgitation",
                    ("MS",): "Mitral stenosis", ("AS", "AR"): "Aortic stenosis and regurgitation",
                    ("MR", "MS"): "Mitral stenosis and regurgitation"}.get(tuple(les), "Multiple valve disease")
            if cond == "Multiple valve disease": dx = ", ".join(DX[k] for k in les)
        recs = [r[f"recording_{i}"] for i in range(1, 9)]
        classes[cond].append((pid, recs, dx, les))
    n = 0
    for cond, pts in sorted(classes.items()):
        scored = []
        for pid, recs, dx, les in pts:
            best = None
            for pos in ("sup", "sit"):              # one position for all four sites, whichever is cleaner
                files = [d / "train" / f"{f}.wav" for f in recs if f"_{pos}_" in f]
                if len(files) != 4 or not all(f.exists() for f in files): continue
                wins = []
                for f in files:
                    sr, x = read_wav(f); x = to_rate(x, sr)
                    w = best_heart_window(x)
                    if w: wins.append((f, x, w))
                if len(wins) != 4: continue
                score = float(np.mean([w[2][0] for w in wins]))
                if best is None or score < best[0]: best = (score, pos, wins)
            if best: scored.append((best[0], pid, dx, best[1], best[2], les))
        scored.sort(key=lambda t: t[0])
        # balance sexes among the cleanest
        pick, seen_sex = [], defaultdict(int)
        for t in scored:
            g = meta.get(t[1], {}).get("Gender", "")
            if seen_sex[g] >= (per_class + 1) // 2 and len(scored) > per_class: continue
            pick.append(t); seen_sex[g] += 1
            if len(pick) == per_class: break
        for score, pid, dx, pos, wins, les in pick:
            m = meta.get(pid, {}); num = pid.split("_")[1]
            for f, x, (s, a, ln) in wins:
                site = HEART_NODE[f.stem.split("_")[-1]]
                seg = loop_seg(x, a, ln)
                if seg is None: continue
                clips.append({"file": save(f"B_{num}_{site}.wav", seg), "kind": "heart", "condition": cond,
                              "src": "bmdhs", "patient": f"bmdhs:{num}", "gender": m.get("Gender", ""),
                              "age": m.get("Age", ""), "dx": dx, "pos": {"sup": "lying flat", "sit": "sitting"}[pos],
                              "at": site, **({"lesions": les} if les else {})})
                n += 1
    print("BMD-HS", n)

# ---------- heart: CirCor ----------
TIMING = {"Early-systolic": "Early systolic murmur", "Mid-systolic": "Mid systolic murmur",
          "Holosystolic": "Holosystolic murmur"}
GRADE = {"I/VI": 1, "II/VI": 2, "III/VI": 3}
def circor(per_class=3, normals=3):
    d = next((DATA / "circor-heart-sound-1.0.3").glob("*/training_data.csv")).parent
    groups = defaultdict(list)
    for r in csv.DictReader(open(d / "training_data.csv")):
        locs = r["Recording locations:"].split("+")
        if not set(HEART_NODE) & set(locs) >= {"AV", "PV", "TV", "MV"} or r["Diastolic murmur timing"] != "nan": continue
        sex = {"Male": "M", "Female": "F"}.get(r["Sex"])
        if not sex: continue
        if r["Murmur"] == "Absent" and r["Outcome"] == "Normal": cond, heard, loud = "Normal", set(), ""
        elif r["Murmur"] == "Present" and r["Systolic murmur timing"] in TIMING and GRADE.get(r["Systolic murmur grading"], 0) >= 2:
            cond = TIMING[r["Systolic murmur timing"]]
            heard = set(r["Murmur locations"].split("+")); loud = r["Most audible location"]
        else: continue
        groups[cond].append((r, sex, heard, loud))
    n = 0
    for cond, rows in sorted(groups.items()):
        cands = []
        for r, sex, heard, loud in rows:
            pid, wins, ok = r["Patient ID"], [], True
            for loc in ("AV", "PV", "TV", "MV"):
                wav = d / "training_data" / f"{pid}_{loc}.wav"
                if not wav.exists() or not wav.with_suffix(".tsv").exists(): ok = False; break
                sr, x = read_wav(wav); x = to_rate(x, sr)
                ws = s1_windows(wav.with_suffix(".tsv"), len(x) / RATE, 5.0, 9.0)
                if not ws: ok = False; break
                s, a, b = min((noise_score(x[int(a * RATE):int(b * RATE)]), a, b) for a, b in ws)
                wins.append((loc, x, s, a, b))
            if not ok: continue
            # Prefer murmurs heard at some sites and not others: that contrast is what the site map teaches.
            contrast = 0 if cond == "Normal" else (0 if 0 < len(heard & {"AV", "PV", "TV", "MV"}) < 4 else 0.5)
            cands.append((np.mean([w[2] for w in wins]) + contrast, pid, sex, heard, loud, r["Age"], wins))
        cands.sort(key=lambda t: t[0])
        for score, pid, sex, heard, loud, age, wins in cands[:normals if cond == "Normal" else per_class]:
            for loc, x, s, a, b in wins:
                site = HEART_NODE[loc]
                seg = loop_seg(x, int(a * RATE), int((b - a) * RATE))
                if seg is None: continue
                c = {"file": save(f"C_{pid}_{site}.wav", seg), "kind": "heart", "condition": cond, "src": "circor",
                     "patient": f"circor:{pid}", "gender": sex, "age": "" if age == "nan" else age, "at": site}
                if cond != "Normal": c["heard"] = loc in heard; c["loudest"] = loc == loud
                clips.append(c); n += 1
    print("CirCor", n)

def same_patient_rank(cands):
    """For normals: at how many locations each patient has a clean normal, and their mean noise score across them.
    Ranking every location by (most locations, cleanest patient) picks the SAME patients everywhere, so a case can be
    filled from one person rather than a different stranger at each site."""
    best = defaultdict(dict)
    for (loc, cond, *_), lst in cands.items():
        if cond != "Normal": continue
        for t in lst: best[t[1]][loc] = min(t[0], best[t[1]].get(loc, t[0]))
    return (defaultdict(set, {p: set(v) for p, v in best.items()}),
            defaultdict(float, {p: float(np.mean(list(v.values()))) for p, v in best.items()}))

# ---------- lung: HF_Lung_V1 ----------
HF_AT = {"L1": "HF_L1", "L2": "HF_L2", "L4": "HF_L4", "L5": "HF_L5", "L6": "HF_L6", "L8": "HF_L8"}  # L3/L7 absent from the files
def hms(t):
    h, m, s = t.split(":"); return int(h) * 3600 + int(m) * 60 + float(s)

def hf(per=2, per_normal=3, sessions=20):
    d = DATA / "HF_Lung_V1" / "extracted"
    cands = defaultdict(list)      # (loc, cond) -> [(score, session, wav, a, n)]
    for lab in sorted(d.glob("*/trunc_*_label.txt")):
        m = re.search(r"trunc_(.+)-(L\d)_(\d+)_label", lab.name)
        sess, loc = m.group(1), m.group(2)
        if loc not in HF_AT: continue
        ev = [(l.split()[0], hms(l.split()[1]), hms(l.split()[2])) for l in open(lab) if l.strip()]
        kinds = {e[0] for e in ev}
        if "Stridor" in kinds: continue
        ins = sorted(e[1] for e in ev if e[0] == "I")
        if len(ins) < 3: continue
        # loop from one inhalation onset to a later one (8-14 s) so the breath cycle stays whole
        win = None
        for i, a in enumerate(ins):
            for b in ins[i + 1:]:
                if 8 <= b - a <= 14.5: win = (a, b)
            if win: break
        if not win: continue
        a, b = win
        inwin = [e for e in ev if e[2] > a and e[1] < b]
        dur = lambda k: sum(min(e[2], b) - max(e[1], a) for e in inwin if e[0] == k)
        nD = sum(1 for e in inwin if e[0] == "D")
        adv = kinds & {"D", "Wheeze", "Rhonchi"}
        if not adv: cond = "Normal"
        elif adv == {"D"} and nD >= 4: cond = "Crackles"
        elif adv == {"Wheeze"} and dur("Wheeze") >= 0.25 * (b - a): cond = "Wheezing"
        elif adv == {"Rhonchi"} and dur("Rhonchi") >= 0.25 * (b - a): cond = "Rhonchi"
        else: continue
        wav = lab.with_name(lab.name.replace("_label.txt", ".wav"))
        if not wav.exists(): continue
        sr, x = read_wav(wav); x = to_rate(x, sr)
        if b * RATE > len(x): continue
        s = noise_score(x[int(a * RATE):int(b * RATE)])
        if np.sqrt(np.mean(x ** 2)) < 1e-4: continue          # silent channel
        cands[(loc, cond)].append((s, sess, x, int(a * RATE), int((b - a) * RATE)))
    # The device records all channels at once, so one session is one patient at up to six sites. Normals: prefer sessions
    # with clean normals at many channels, so Case mode and vignettes can fill the lungs from one person (as with ICBHI).
    nlocs, sscore = same_patient_rank(cands)
    n = 0
    for (loc, cond), lst in sorted(cands.items()):
        seen = set()
        rank = (lambda t: (-len(nlocs[t[1]]), sscore[t[1]], t[0])) if cond == "Normal" else (lambda t: t[0])
        for s, sess, x, a, ln in sorted(lst, key=rank):
            if sess in seen: continue
            seg = loop_seg(x, a, ln, 80)
            if seg is None: continue
            seen.add(sess)
            tag = sess.replace("-", "")[2:]
            clips.append({"file": save(f"H_{tag}_{loc}.wav", seg), "kind": "lung", "condition": cond, "src": "hflung",
                          "patient": f"hflung:{sess}", "gender": "", "at": HF_AT[loc]})
            n += 1
            if len(seen) == (per_normal if cond == "Normal" else per): break
    full = sum(1 for v in nlocs.values() if len(v) == len(HF_AT))
    print("HF_Lung", n, f"({full} sessions have normals at all {len(HF_AT)} channels)")
    if sessions: hf_sessions(d, sessions)

# Whole sessions for lung Case mode: one patient, all six channels, the SAME 15 s segment (k) on every channel, so the
# sites play one person at one moment. Each channel keeps its own labels, so a finding is heard at some sites and not
# at others; that contrast is what a lung case teaches. A finding counts as "clear" on a channel when it is easy to
# hear in the loop (3+ crackles, or wheeze/rhonchi for 15%+ of it) and "faint" when the annotator marked it below that.
HF_MARK = {"D": "crackles", "Wheeze": "wheeze", "Rhonchi": "rhonchi"}
HF_COND = {(): "Normal", ("crackles",): "Crackles", ("wheeze",): "Wheezing", ("rhonchi",): "Rhonchi",
           ("crackles", "wheeze"): "Crackles and wheezes", ("rhonchi", "wheeze"): "Wheezes and rhonchi",
           ("crackles", "rhonchi"): "Crackles and rhonchi", ("crackles", "rhonchi", "wheeze"): "Crackles, wheezes and rhonchi"}
def hf_channel(lab):
    """(window a-b in s, {finding: 'clear'|'faint'}) for one channel file, or None if it can't be used."""
    ev = [(l.split()[0], hms(l.split()[1]), hms(l.split()[2])) for l in open(lab) if l.strip()]
    if any(e[0] == "Stridor" for e in ev): return None
    ins = sorted(e[1] for e in ev if e[0] == "I")
    win = next(((a, b) for i, a in enumerate(ins) for b in reversed(ins[i + 1:]) if 8 <= b - a <= 14.5), None)
    if not win: return None
    a, b = win
    inwin = [e for e in ev if e[2] > a and e[1] < b]
    marks = {}
    for k, name in HF_MARK.items():
        got = [e for e in inwin if e[0] == k]
        if not got: continue
        clear = len(got) >= 3 if k == "D" else sum(min(e[2], b) - max(e[1], a) for e in got) >= 0.15 * (b - a)
        marks[name] = "clear" if clear else "faint"
    return win, marks

def hf_sessions(d, cap):
    """Export up to cap whole sessions with a clear finding on at least one channel, spread across the case findings."""
    segs = defaultdict(dict)       # (session, k) -> loc -> label path
    for lab in d.glob("*/trunc_*_label.txt"):
        m = re.search(r"trunc_(.+)-(L\d)_(\d+)_label", lab.name)
        if m.group(2) in HF_AT: segs[(m.group(1), int(m.group(3)))][m.group(2)] = lab
    best = defaultdict(list)       # session -> [(label score, k, {loc: (win, marks)})]
    for (sess, k), labs in sorted(segs.items()):
        if len(labs) < len(HF_AT): continue
        ch = {loc: hf_channel(lab) for loc, lab in labs.items()}
        if any(v is None for v in ch.values()): continue
        clear = sorted({f for _, m in ch.values() for f, s in m.items() if s == "clear"})
        if not clear: continue
        n_clear = sum(1 for _, m in ch.values() if "clear" in m.values())
        n_none = sum(1 for _, m in ch.values() if not m)
        n_faint = sum(1 for _, m in ch.values() if m and "clear" not in m.values())
        # Prefer contrast (heard here, not there), then few faint channels (ambiguous to grade), then more clear ones.
        best[sess].append(((-(n_none > 0 and n_clear > 0), n_faint, -n_clear), k, ch, HF_COND[tuple(clear)]))
    picks = []
    for sess, lst in best.items():
        for score, k, ch, case in sorted(lst, key=lambda t: t[0])[:3]:         # noise-check the 3 best label segments
            audio, noise = {}, []
            for loc, ((a, b), marks) in ch.items():
                wav = segs[(sess, k)][loc].with_name(segs[(sess, k)][loc].name.replace("_label.txt", ".wav"))
                if not wav.exists(): break
                sr, x = read_wav(wav); x = to_rate(x, sr)
                if b * RATE > len(x) or np.sqrt(np.mean(x ** 2)) < 1e-4: break
                noise.append(noise_score(x[int(a * RATE):int(b * RATE)])); audio[loc] = (x, int(a * RATE), int((b - a) * RATE))
            else:
                picks.append((score, float(np.mean(noise)), sess, k, ch, case, audio)); break
    by_case = defaultdict(list)
    for p in sorted(picks, key=lambda p: (p[0], p[1])): by_case[p[5]].append(p)
    chosen = []
    while len(chosen) < cap and any(by_case.values()):                      # round-robin so every finding gets cases
        for c in sorted(by_case):
            if by_case[c] and len(chosen) < cap: chosen.append(by_case[c].pop(0))
    for score, _, sess, k, ch, case, audio in chosen:
        tag = sess.replace("-", "")[2:]
        for loc, ((a, b), marks) in sorted(ch.items()):
            x, a0, ln = audio[loc]
            seg = loop_seg(x, a0, ln, 80)
            if seg is None: sys.exit(f"build_v2: HF_Lung case {sess} {loc}: segment too short")
            clips.append({"file": save(f"HC_{tag}_{k}_{loc}.wav", seg), "kind": "lung",
                          "condition": HF_COND[tuple(sorted(marks))], "src": "hflung", "patient": f"hflung:{sess}",
                          "gender": "", "at": HF_AT[loc], "lungCase": case, "marks": dict(sorted(marks.items())), "segment": k})
    count = defaultdict(int)
    for p in chosen: count[p[5]] += 1
    print("HF_Lung cases", len(chosen), dict(count), f"({len(picks)} sessions qualified)")

# ---------- lung: ICBHI ----------
ICBHI_AT = {"Tc": "ICBHI_Tc", "Al": "ICBHI_Al", "Ar": "ICBHI_Ar", "Ll": "ICBHI_Ll", "Lr": "ICBHI_Lr",
            "Pl": "ICBHI_Pl", "Pr": "ICBHI_Pr"}
LABEL = {"N": "Normal", "C": "Crackles", "W": "Wheezing", "CW": "Crackles and wheezes"}
# DATA_PLAN rule P3: findings that are diffuse in this diagnosis may fill the side they were recorded on, even though
# ICBHI only logs the side. Wheeze in asthma or COPD; (scanty, coarse) crackles in COPD. Anything else stays unused.
DIFFUSE = {"W": {"Asthma", "COPD"}, "C": {"COPD"}, "CW": {"COPD"}}

def icbhi_meta(d):
    """Per-patient age, sex and diagnosis from the two ICBHI challenge text files, if they are anywhere under d.
    They are not part of the audio download (get them from bhichallenge.med.auth.gr). Without them ages, sexes and
    diagnoses stay unknown: no child or case fills from ICBHI, and no diffuse (P3) chest findings."""
    meta = defaultdict(dict)
    demo = next(d.rglob("ICBHI_Challenge_demographic_information.txt"), None)
    diag = next(d.rglob("ICBHI_Challenge_diagnosis.txt"), None)
    for line in open(demo) if demo else []:
        p = line.split()
        if len(p) < 3 or not p[0].isdigit(): continue           # header or blank
        try: meta[p[0]]["age"] = float(p[1])
        except ValueError: pass
        if p[2] in ("M", "F"): meta[p[0]]["gender"] = p[2]
    for line in open(diag) if diag else []:
        p = line.split()
        if len(p) >= 2 and p[0].isdigit(): meta[p[0]]["dx"] = " ".join(p[1:])
    print("ICBHI metadata:", "demographics" if demo else "no demographics", "+", "diagnoses" if diag else "no diagnoses")
    return meta

def age_group(age):
    return "" if age is None else "child" if age < 18 else "adult"

def icbhi(per_trach=2, per_normal=3, per_diffuse=2):
    d = DATA / "ICBHI_final_database"
    meta = icbhi_meta(d)
    d = d / "ICBHI_final_database"
    cands = defaultdict(list)       # (loc, code, age group, sex for normals) -> [(score, pid, x, a, b)]
    for txt in sorted(d.glob("*.txt")):
        p = txt.stem.split("_")
        if len(p) < 5 or p[2] not in ICBHI_AT: continue
        cyc = [(float(a), float(b), int(c), int(w)) for a, b, c, w in (l.split() for l in open(txt) if l.strip())]
        if len(cyc) < 4: continue
        code, m = lung_label(cyc), meta.get(p[0], {})
        if not code: continue
        # Chest recordings log only the side, so a chest finding is used only if it is diffuse in this patient's
        # diagnosis (P3). Normals use the normal-zone rule (P4). Tracheal recordings play at the trachea only.
        if p[2] != "Tc" and code != "N" and m.get("dx") not in DIFFUSE.get(code, ()): continue
        sr, x = read_wav(txt.with_suffix(".wav")); x = to_rate(x, sr)
        best = None
        for i in range(len(cyc)):
            j = i
            while j + 1 < len(cyc) and cyc[j + 1][0] - cyc[i][0] < 12: j += 1
            a, b = cyc[i][0], cyc[j][0]                       # cycle onset to a later cycle onset
            if b - a < 6 or b * RATE > len(x) or lung_label(cyc[i:j]) != code: continue
            s = noise_score(x[int(a * RATE):int(b * RATE)])
            if best is None or s < best[0]: best = (s, a, b)
        # Normals are picked per sex too: Case mode fills only with a recording of the case patient's sex.
        if best: cands[(p[2], code, age_group(m.get("age")), m.get("gender", "") if code == "N" else "")].append((best[0], p[0], x, best[1], best[2]))
    # Normals: prefer patients with clean normals at several locations, so one person can fill a whole case.
    nlocs, sscore = same_patient_rank({(loc, "Normal" if code == "N" else code, grp, sx): lst for (loc, code, grp, sx), lst in cands.items()})
    # COPD case patients: adults with a known sex, recorded at 4+ locations, with a diffuse added sound on the chest. All of
    # their recordings are kept (past the per-location caps below) so Case mode and the vignette can follow ONE person around
    # the chest. Up to 8 patients, those with the most abnormal locations first.
    locs, adv = defaultdict(set), defaultdict(set)
    for (loc, code, grp, _), lst in cands.items():
        for t in lst:
            locs[t[1]].add(loc)
            if code != "N" and loc != "Tc": adv[t[1]].add(loc)
    ok = [p for p in locs if meta.get(p, {}).get("dx") == "COPD" and meta[p].get("gender") and meta[p].get("age", 0) >= 18
          and adv[p] and len(locs[p]) >= 4]
    focus = set(sorted(ok, key=lambda p: (-len(adv[p]), -len(locs[p]), p))[:8])
    print("ICBHI COPD case patients:", sorted(focus))
    n = 0
    for (loc, code, grp, _), lst in sorted(cands.items()):
        cap = per_trach if loc == "Tc" else per_normal if code == "N" else per_diffuse
        # Normals: patients without lung disease first (Healthy, URTI: all children in ICBHI), then the same-patient ranking.
        # ICBHI has no healthy adults, so adult normals are normal breath cycles from patients with COPD and the like.
        sick = lambda pid: meta.get(pid, {}).get("dx", "") not in ("Healthy", "URTI")
        rank = (lambda t: (sick(t[1]), -len(nlocs[t[1]]), sscore[t[1]], t[0])) if code == "N" else (lambda t: t[0])
        seen, taken = set(), 0
        for s, pid, x, a, b in sorted(lst, key=rank):
            if pid in seen or (pid not in focus and taken >= cap): continue
            seg = loop_seg(x, int(a * RATE), int((b - a) * RATE), 80)
            if seg is None: continue
            seen.add(pid); taken += pid not in focus
            m = meta.get(pid, {})
            c = {"file": save(f"I_{pid}_{loc}_{code}.wav", seg), "kind": "lung", "condition": LABEL[code],
                 "src": "icbhi", "patient": f"icbhi:{pid}", "gender": m.get("gender", ""), "at": ICBHI_AT[loc]}
            if "age" in m: c["age"] = f"{m['age']:g}"; c["ageGroup"] = grp
            if "dx" in m: c["dx"] = m["dx"]
            if loc != "Tc" and code != "N": c["spread"] = "diffuse"
            clips.append(c); n += 1
    print("ICBHI", n)

# ---------- manikin: HLS-CMDS (already in sounds/) ----------
HLS_AT = {"RUSB": "AO", "LUSB": "PUL", "LLSB": "TRI", "A": "MIT"}            # RC/LC are retired in v2
def hls():
    n = 0
    for c in json.loads((here / "sounds.json").read_text())["clips"]:
        if "src" in c: continue
        if c["kind"] == "heart" and c["site"] not in HLS_AT: continue
        at = HLS_AT.get(c["site"], c["site"])          # lung: the v1 site code is a recordingSites key
        clips.append({"file": c["file"], "kind": c["kind"], "condition": c["condition"], "src": "hls",
                      "gender": c["gender"], "at": at})
        n += 1
    print("HLS-CMDS", n)

# ---------- findings: tag every clip from the fixed list (v2/findings.json) ----------
V2 = here / "v2"
def load(name): return json.loads((V2 / name).read_text(encoding="utf-8"))

def finding_ids():
    return {f["id"] for f in load("findings.json")["findings"]}

def tag():
    """clip.findings = what the recorded patient has, from findings.json. BMD-HS murmurs come from the echo lesions.
    A lung normal recorded over the trachea is tracheal, elsewhere vesicular. CirCor clips keep the patient's murmur
    even where the annotator did not hear it; clip.heard says so."""
    F, ids = load("findings.json"), finding_ids()
    trach = {k for k, r in load("sites.json")["recordingSites"].items() if "TRACHEA" in r.get("regions", [])}
    for c in clips:
        if c.get("lesions"): f = [x for l in c["lesions"] for x in F["lesions"][l]]
        elif c["kind"] == "lung" and c["condition"] == "Normal" and c["at"] in trach: f = F["conditions"]["_lungNormalAtTrachea"]
        else:
            f = F["conditions"][c["kind"]].get(c["condition"])
            if not f: sys.exit(f"build_v2: no findings for {c['kind']} condition {c['condition']!r}: add it to v2/findings.json")
        bad = set(f) - ids
        if bad: sys.exit(f"build_v2: unknown finding ids {bad}")
        c["findings"] = list(dict.fromkeys(f))

def check_cases_and_vignettes():
    """Every case and vignette uses known findings, sites and patients (so a typo can't ship)."""
    ids, sites = finding_ids(), set(load("sites.json")["sites"])
    levels = {"loudest", "heard", "normal", "unknown"}
    for name, spec in load("cases.json")["conditions"].items():
        assert set(spec["findings"]) <= ids, (name, spec["findings"])
        for fid, m in spec.get("expect", {}).items():
            assert fid in spec["findings"], (name, fid)
            assert set(m) <= sites and set(m.values()) <= levels, (name, fid, m)
    # Lung cases: every exported session has all six channels, a case condition cases.json knows, and that condition's
    # findings are exactly the session's clear findings (faint ones may add to a channel's own tags, not the case's).
    conds, sess = load("cases.json")["conditions"], defaultdict(list)
    for c in clips:
        if c.get("lungCase"): sess[c["patient"]].append(c)
    for p, cs in sess.items():
        case = cs[0]["lungCase"]
        assert sorted(c["at"] for c in cs) == sorted(HF_AT.values()), (p, "lung case is missing channels")
        assert {c["lungCase"] for c in cs} == {case} and conds.get(case, {}).get("kind") == "lung", (p, case, "not a lung case in cases.json")
        clear = {f for c in cs for f, s in c["marks"].items() if s == "clear"}
        assert set(conds[case]["findings"]) == clear, (p, case, clear)
    by_pt, tags, loud = defaultdict(set), defaultdict(set), defaultdict(set)
    for c in clips:
        by_pt[c.get("patient")].add((c["condition"], c["gender"])); tags[c.get("patient")].update(c.get("findings", []))
        if c.get("loudest"): loud[c["patient"]].add(c["at"])
    S = load("sites.json")
    for v in load("vignettes.json")["vignettes"]:
        sex = {"female": "F", "male": "M"}[v["stem"]["sex"]]
        if v.get("kind") == "lung":
            # A lung vignette is one recorded ICBHI patient: the recordings in 'use' must exist, belong to an adult with the
            # story's diagnosis, sex and age, carry exactly the vignette's findings, and play at exactly the sites in 'where'.
            used = []
            for at, cond in v["use"].items():
                hit = [c for c in clips if c.get("patient") == v["patient"] and c["at"] == at and c["condition"] == cond]
                assert hit, (v["id"], at, cond, "no such recording")
                used.append(hit[0])
            assert all(c.get("dx") == v["condition"] and c["gender"] == sex and c.get("age") == str(v["stem"]["age"]) and c.get("ageGroup") == "adult" for c in used), (v["id"], "patient does not match the story")
            assert set(v["findings"]) == {f for c in used if c["condition"] != "Normal" for f in c["findings"]}, (v["id"], "findings differ from the recordings used")
            heard = set()
            for c in used:
                if c["condition"] == "Normal": continue
                r = S["recordingSites"][c["at"]]
                heard |= {k for k, n in S["sites"].items() if n.get("zone") == "vesicular" and n.get("aspect") == r["aspect"] and ("R" if n["at"]["x"] < 0 else "L") == r["side"]}
            assert set(v["where"]) == heard, (v["id"], "'where' differs from where the recordings play", sorted(heard))
            continue
        assert (v["condition"], sex) in by_pt[v["patient"]], (v["id"], "patient/condition/sex do not match clips.json")
        assert set(v["findings"]) == tags[v["patient"]], (v["id"], "findings differ from the patient's clips", tags[v["patient"]])
        assert set(v["loudest"]) <= sites, v["id"]
        if v["patient"].startswith("circor:"): assert set(v["loudest"]) == loud[v["patient"]], (v["id"], "loudest differs from CirCor")
    print("cases.json and vignettes.json check out")

def vignette_doc():
    """docs/VIGNETTES.md: a readable copy of v2/vignettes.json for clinician review (the JSON is the source)."""
    V, F = load("vignettes.json"), {f["id"]: f["label"] for f in load("findings.json")["findings"]}
    S = load("sites.json")["sites"]
    out = ["# Clinical vignettes (draft for clinician review)", "",
           "Generated from [`v2/vignettes.json`](../v2/vignettes.json) by `python build_v2.py --docs`. Edit the JSON, not this file.", "",
           V["_about"], ""]
    for i, v in enumerate(V["vignettes"], 1):
        st = v["stem"]
        who = ("boy" if st["sex"] == "male" else "girl") if st["age"] < 18 else ("man" if st["sex"] == "male" else "woman")
        out += [f"## {i}. {v['title']}", "",
                f"**Recording:** `{v['patient']}` ({v['condition']}). **Findings:** " + ", ".join(F[f] for f in v["findings"]) + ".", "",
                f"**{'An' if str(st['age']).startswith('8') or st['age'] in (11, 18) else 'A'} {st['age']}-year-old {who}.** {st['complaint']} {st['history']}", "",
                f"**Exam.** {st['exam']} " + "; ".join(f"{k} {x}" for k, x in st["vitals"].items()) + ("." if v.get("kind") == "lung" else ". Heart rate and rhythm: count from the recording."), "",
                f"**On auscultation (answer).** {v['auscultation']}", "",
                (f"**Added sounds at:** " + ", ".join(S[s]["name"] for s in v["where"]) if v.get("kind") == "lung" else
                 f"**Loudest:** " + (", ".join(S[s]["name"] for s in v["loudest"]) or "nowhere (no murmur)")) + f". **Diagnosis:** {v['diagnosis']}", ""]
        for q in v["questions"]:
            out += [f"- *{q['q']}* " + " / ".join(("**" + o + "**") if o == q["answer"] else o for o in q["options"])]
        out += ["", f"**Teaching point.** {v['teach']}", ""]
        if v.get("review"): out += [f"> Clinician check: {v['review']}", ""]
    (here / "docs" / "VIGNETTES.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("docs/VIGNETTES.md written")

if __name__ == "__main__":
    if "--docs" in sys.argv:          # vignette doc only; no audio work
        vignette_doc(); sys.exit()
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    bmd(); circor(); hf(); icbhi(); hls()
    tag(); check_cases_and_vignettes(); vignette_doc()
    (here / "v2" / "clips.json").write_text(json.dumps({"_about": __doc__.strip().splitlines()[0], "clips": clips}, indent=1))
    print(len(clips), "clips ->", "v2/clips.json")
