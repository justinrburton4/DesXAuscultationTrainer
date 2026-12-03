# Roadmap: v2

How we plan to address the feedback in [FEEDBACK.md](FEEDBACK.md). Status: **R1, R2 and Case mode (R5, heart and lung cases) built** (v2 beta at `/v2/`, awaiting phone tests), and **v2 audio is wired to the real recording sites**
(see "R2a" below), the **shared data model (R3)** is in place, and **11 clinical vignettes (R6)** are drafted; the rest is planned. Last updated 2026-12-02.

## Decisions so far

| Decision | Why |
|----------|-----|
| v2 stays a **website**, built so it can be wrapped as a native app later | No install, phones get passed around, changes ship instantly. Android and iPhone both worked in testing. |
| **Front and back views** (2026-12-02). Front trimmed to 7 lung sites, back has 8. Was "anterior only" until the front was settled. | Most findings in the lower lobes (heart failure, fibrosis, effusion) are best heard from the back. |
| Hardware is just the **printed poster with movable NFC circles** | That's what we're testing with. |
| **No simulated per-site audio.** Every sound at every site is a real recording. | We have no validated way to produce what a site sounds like from a recording made somewhere else (see below). |
| **No bell/diaphragm toggle** | Our clips are already recorded through a stethoscope, and testers who hold a real stethoscope to the phone get the real effect. |
| Users can **search by finding** (crackles, systolic murmur, S3, …) | Requested by testers. |

### Why no simulated site audio

How a sound changes between chest sites depends on the source, on frequency (higher frequencies fade faster
through tissue), on body build, and on how far it radiates, which differs by lesion (AS toward the carotids, MR
toward the axilla). Acoustic models of the chest exist in research, but nothing we could use has been checked
against real multi-site recordings. A volume and filter tweak would look plausible but teach wrong cues, such as
"quieter means farther from the lesion" when the real difference is in quality, timing or radiation. So cases
are limited to what real multi-site recordings support, and that makes sourcing (D) the critical path.

## Where the app is today

- One static page (`index.html`) with 6 heart sites (`RUSB LUSB LLSB RC LC A`) and 6 front lung sites.
- An NFC tag opens `…/#/<SITE>`, and `tap(site)` plays a random clip for that site, filtered by condition and sex.
- Clips come from HLS-CMDS (mannequin), CirCor (children, 4 valve sites) and ICBHI (lung). Heart labels describe
  timing, not diagnosis.
- No case or patient model.

## v2 at a glance

```
            ┌──────────── one data model ────────────┐
            │ findings · clips (finding+site+source) │
            │ pathologies (site → finding)           │
            └───────┬───────────┬───────────┬────────┘
            Explore     Quiz      Case       Vignette
             (R4)       (R4b)     (R5)       (R6)
   R1 one tab / audio ─┐
   R2 new sites ✓ ─────┼─► R3 data model ─► R4 ─► R5 ─► R6
   D  sourcing (critical path, runs alongside) ─┘
```

---

## R1. Reliable taps and audio (F1 + iPhone audio)

- **Android:** read tags in the page with Web NFC (`NDEFReader.scan()` after a "Start session" tap).
  Tags keep their URL, so the first tap still opens the site.
- **iPhone:** Safari will keep opening a new tab per tag. To keep that from hurting:
  - store the session (mode, patient, case, sites tapped) in `localStorage`, so every new tab resumes it;
  - set `navigator.audioSession.type = 'playback'` so the ring/silent switch doesn't mute Web Audio. This is the
    suspected cause of the iPhone user who got no sound, not yet confirmed.
- **Trigger for going native:** if iPhone tabs are still the top complaint after v2, wrap the same site
  (e.g. Capacitor) and use universal/app links so stickers open the app directly. Costs an Apple developer
  account, a domain we control, and store review.
- **First step:** device spike. iPhone on silent with and without the audio-session fix; Android reading stickers in the page.

## R2. Anterior site set (built in v2, 2026-11-30)

Med students and surgeons asked for sites that match the standard auscultatory areas (F2). v2 now uses them.
Layout and names live in [`v2/sites.json`](../v2/sites.json), so circles can be moved to match the poster without code changes.

Positions (revised 2026-11-30 after tester review; location accuracy matters most):
- **Heart:** the four classic areas from a standard rib-cage diagram, plus Erb's point. Tricuspid sits directly under
  Erb's point on the left sternal border, as most sources teach. The axillary mitral site is dropped.
- **Lung:** 11 nodes, first mapped from the commercial mannequin, then re-placed on 2026-12-01 to the standard teaching
  sites (see the table below and [LUNG_SITES.md](LUNG_SITES.md)).
- Each lung node has a **lobe** (from the lobe-region vest reference and standard surface anatomy). A lung recording plays at
  the **nearest node in the same lobe**, and never across a lobe boundary. The readout says where it was actually recorded.
  `regionFill: true` in `sites.json` would play it at every node in that lobe instead (not on).

**Placement model (2026-12-01).** All nodes are now placed from one anatomical model in `v2/sites.json` (cm from the sternal
notch, intercostal-space heights at the sternum, ribs sloping down laterally, midclavicular line 9 cm and anterior axillary
line 12.8 cm from the midline), checked against the mannequin's measured positions. So nodes labeled with the same rib space
really line up. Open `v2/?landmarks` to see the ribs, sternum, clavicles and lines drawn over the torso.

| Group | Code (sticker URL `…/v2/#/CODE`) | Landmark | Lobe | Clips today |
|-------|------|----------|------|-------------|
| Heart | `AO` Aortic | 2nd ICS, right sternal border | | from v1 `RUSB` |
| | `PUL` Pulmonic | 2nd ICS, left sternal border | | from v1 `LUSB` |
| | `ERB` Erb's point | 3rd ICS, left sternal border | | **none yet** |
| | `TRI` Tricuspid | 4th ICS, left lower sternal border | | from v1 `LLSB` |
| | `MIT` Mitral (apex) | 5th ICS, midclavicular line | | from v1 `A` |
| Lung | `TRACH` Trachea | Above the sternal notch | trachea | **none yet** |
| | `RSC` / `LSC` Apex | Above the clavicle | RUL / LUL | **none yet** |
| | `RUP` / `LUP` Upper chest | 2nd ICS, midclavicular line | RUL / LUL | v1 `RUA` / `LUA` (exact site) |
| | `RMID` / `LMID` Mid-chest | 4th ICS, midclavicular line | **RML** / **lingula** (LUL) | v1 `RMA` / `LMA` (exact site) |
| | `RAX` / `LAX` Axilla | 5th ICS, mid-axillary line | RML or RLL / LUL or LLL (boundary) | **none yet** |
| | `RBASE` / `LBASE` Base | 6th ICS, just behind the anterior axillary line | RLL / LLL | v1 `RLA` / `LLA` (nearest in lobe) |

**Lung nodes revised 2026-12-01** to match OSCE and clinical teaching ([LUNG_SITES.md](LUNG_SITES.md)): the upper chest
moved from the 1st to the 2nd ICS, the mid-chest from the 3rd to the 4th ICS so the right middle lobe and lingula each
have a node, and the lower-side nodes moved out to the axilla. Old codes `RIC LIC RLAT LLAT` are aliases, so existing
tags still open the nearest new node.

- v1 and `sounds.json` are unchanged. v2 remaps clip sites when it loads, so both versions share one sound library.
- Old stickers still work in v2: `RUSB LUSB LLSB A` map to the heart sites, and `RUA … LLA` follow the same nearest-node-in-lobe rule.
  `RC`/`LC` are retired and their 10 clips are not used in v2.
- Sites with no recordings are faded. Tapping one says so and plays nothing, in line with "no simulated site audio".
  Since R2a only **Erb's point** is faded in Explore: the trachea, apices and axillae play ICBHI recordings (see R2a and D).
- Lobe assignments for the axilla nodes (boundary of the middle/lingula and lower lobes) and for recordings at the 4th–6th ICS are
  surface-anatomy calls and should be checked by a clinician.
- New torso artwork that we draw ourselves. Reference figures are copyrighted.

### Back view (built 2026-12-02)

A **Front / Back** switch sits at the top left of the map. The back has 8 lung sites (apices, upper and lower
interscapular, bases below the scapular tip), drawn as seen from behind with the shoulder blades and spine. A sticker
for a back site turns the map to the back. The front lost its supraclavicular apices and anterolateral bases (`RSC`
`LSC` `RBASE` `LBASE`); those codes are now aliases for the back apices and bases, so old stickers still work. Front
lung sites: trachea, upper chest, mid-chest, axillae. Vignettes stay front only. Details and sources: [LUNG_SITES.md](LUNG_SITES.md).

## R2a. Audio wired to the real recording sites (built 2026-12-01)

v2 no longer reuses v1's `sounds.json`. `build_v2.py` writes `v2/clips.json` and `sounds/v2/` (about 34 MB since the lung cases were added on 2026-12-02). Each clip records
**where it was really recorded**, and the page decides where it may play using DATA_PLAN rules P1, P2, P4 and P6 (written out
in `sites.json` → `rules`). The "Clips today" column above is replaced by this:

| Site | What plays there now |
|------|----------------------|
| `AO` `PUL` `TRI` `MIT` | **BMD-HS adults** (echo-confirmed AS, AR, MR, MS, MVP, AS+AR, MS+MR, multi-valve, normal; 33 patients, each recorded at all four areas in one position), **CirCor children** (12 patients at all four areas, each clip marked murmur *heard* or *not heard* here, and where it's loudest), HLS-CMDS manikin |
| `ERB` | nothing (no public dataset records there) |
| `TRACH` | ICBHI tracheal recordings (normal, crackles, wheeze, both; adults and children) only. Tracheal clips never play on the chest, and chest clips never play here. |
| `RUP` `LUP` `RMID` `LMID` | HF_Lung L1/L5/L2/L6 recorded at the spot (P1), manikin (P1), ICBHI normals by side (P4), ICBHI COPD crackles and wheeze by side (P3) |
| `RPB` `LPB` (back bases, since 2026-12-02) | HF_Lung L4/L8 (10th ICS, side; `playsAt` in sites.json, P2), ICBHI back normals by side (P4), ICBHI COPD crackles and wheeze by side (P3) |
| `RPA` `LPA` `RPU` `LPU` `RPL` `LPL` (back) | ICBHI back normals by side (P4) and COPD crackles, wheeze and both by side (P3). ICBHI logs only the side, so the three nodes on a side play the same recordings. |
| `RAX` `LAX` | Manikin lower-chest recordings (6th ICS MCL, nearest in lobe, P2), ICBHI lateral normals by side (P4) and COPD crackles and wheeze by side (P3). HF_Lung has no L3/L7 files. |

What changed in use:
- **Picking a case follows one recorded patient around the chest** (feedback F3). Tap AO, then MIT, and you hear the *same*
  aortic stenosis patient at both. **New patient** swaps in another person with the same case. If that person wasn't recorded at a
  site, another patient plays and the readout says so.
- **No normal stand-in** when the chosen case has no recording at a site (R4): the site is dimmed and says so.
- The readout stays at v1's level: the label plus a short note ("Recorded from a patient.", "Recorded from a child. Murmur
  not heard here.", "Different patient."). How a clip was placed is **not shown to users** (per tester feedback, 2026-12-01);
  it lives in `clips.json`, `sites.json` and these docs.
- Heart cases are grouped: valve disease (adults), murmurs by timing, extra sounds and rhythm.
- ICBHI adventitious chest clips were dropped from v2 at first (their height was made up). Since 2026-12-02 only COPD crackles and
  wheeze come back, played across their whole side (P3). v1 is unchanged.
- **[clinician check]** HF_Lung L8 is listed as "10th ICS left MCL" (below the lung there), so it's placed as the mirror of
  L4 (left mid-axillary line).
- **Sources and credits page** (`v2/attributions.html`, linked from the ⓘ popover): every dataset with its authors, DOI,
  license and how the clips were cut. Clip counts are read from `clips.json`, so the page can't drift from what plays.

**Gap-filling pass (2026-12-01; metadata added 2026-12-02).** The two ICBHI metadata files are now in `New data/` (see
[DATA_PLAN.md](DATA_PLAN.md), data-use audit). `build_v2.py` picks up `ICBHI_Challenge_demographic_information.txt` and `ICBHI_Challenge_diagnosis.txt` from
anywhere under `New data/ICBHI_final_database/`. With them:
- ICBHI clips carry age, sex and diagnosis. Children (under 18) are tagged `ageGroup: child`, normals are picked per age group,
  and child cases get **real child lung normals** at every lung site, trachea included. Adult cases also get ICBHI fills for
  the trachea, apices and axillae. Case fills now require a matching age group, and a clip with no known age is never used as one.
- Chest wheeze from asthma or COPD patients, and chest crackles from COPD patients, are imported with `spread: diffuse` and play
  across their side (rule P3). This gives the axillae and apices their first adventitious sounds.
- With the real files (2026-12-02): adult heart cases fill all 15 lung nodes, and child cases fill all of them except `RAX` for
  girls (no girl recorded on the right side). Only one ICBHI patient has asthma, with no usable wheeze, so the P3 sounds are COPD only.
  ICBHI has no healthy adults, so adult ICBHI normals are normal breaths from COPD patients **[clinician check]**.

Getting the files: the official site's certificate had expired, so they came from two independent GitHub mirrors with
identical files (`evelyn0414/OPERA` and `davidesalvi/ICBHI_2017`).

### Using the ICBHI diagnoses (built 2026-12-02)

- **Explore:** a "COPD" search entry (added sounds from patients with COPD, chest only). The readout says "Recorded from a patient
  with COPD". Adult "Normal" clips say "A normal breath cycle from a patient with COPD", since ICBHI has no healthy adults.
- **Case mode:** COPD lung cases from ICBHI patients recorded at 3+ places with added sounds at 2+ of them (12 patients; one spot
  alone isn't diffuse). A site plays the patient's recording for its side and view (rule P3), the added sound where both exist.
  Unrecorded sites and the trachea stay dimmed. The reveal names the diagnosis and says sounds can't make it (`dxTeach`).
- **Vignette:** one lung vignette (`copd`, ICBHI 198, a 71-year-old man), with a lung path in `vignette.html`. The build checks
  that `use` and `where` match the clips. Advice follows NICE NG115 (spirometry) and NG12 (chest X-ray). **Clinician check:** X-ray
  timing, and that crackles suit the story.

## R3. Shared data model

- **Findings:** a fixed list in categories: murmurs (systolic/diastolic/continuous), extra heart sounds
  (S3, S4, clicks, opening snap, rubs), rhythms, breath-sound types (vesicular, bronchial, diminished/absent),
  added lung sounds (crackles, wheeze, rhonchi, stridor, pleural rub).
- **Clips:** each tagged with finding(s), site, source, recording patient ID (so clips from the same person
  stay together), sex, and age group.
- **Pathologies:** for each site, the finding expected there (`loudest`, `heard`, `normal`, `unknown`), based on
  clinical knowledge. Cases use the main patient's real recordings, and may fill `normal` sites from other patients or
  datasets (decided 2026-12-01; see R5).

**Built 2026-12-01 (draft for clinician review).**
- **Fixed findings list** in [`v2/findings.json`](../v2/findings.json): 32 findings in 6 categories (heart sounds, murmurs,
  extra heart sounds, rhythms, breath sounds, added lung sounds). Specific findings have a parent, so an ejection systolic
  murmur also counts as a systolic murmur. Some findings have no recording yet (continuous murmur, opening snap, ejection click,
  pericardial rub, bronchial and bronchovesicular breathing, reduced breath sounds, stridor). They're in the list so vignettes and quizzes can use
  them, and search shows only findings that have a recording.
- **Every clip is tagged** (`clip.findings` in `clips.json`, written by `build_v2.py`, which stops if a condition has no mapping).
  BMD-HS murmurs come from each patient's echo lesions, so a multi-valve clip lists exactly that patient's murmurs. A normal lung
  recording over the trachea is *tracheal* and elsewhere *vesicular*. A CirCor clip keeps the child's murmur even at a site where
  the annotator didn't hear it, and `heard: false` says so.
- **Every case is tagged** (`findings` in `cases.json`), and its expected-findings map is now **per finding and per site**
  (`expect`). For aortic stenosis with regurgitation, the ejection murmur is loudest at the aortic area and the early diastolic
  murmur at Erb's point. A site's overall level is the strongest of its findings, and the answer keys are unchanged (the build
  checked this). In heart cases, lung sites expect normal breath sounds.
- **Search runs on the tags.** One entry per finding, grouped by category, plus each diagnosis (AS, MR, …) as its own entry.
  "Tracheal breath sounds" and "Vesicular breath sounds" are now separate. Before, any normal lung clip matched both.
- Still to do: a clinician pass over the list and the condition-to-finding map, and lung pathologies (asthma, COPD, heart
  failure, pneumonia) with their own `expect` maps. Lung cases exist (R5, finding-based), but HF_Lung has no diagnoses.

## R4. Explore mode (decided 2026-11-30, mostly built in v2)

v2 already does most of this: a random clip when no case is picked, a chosen case filters every site and dims sites with no
recording of it, and heart and lung share one view. **Still to do:** search by finding (today it's two grouped dropdowns, and
many entries are diagnoses, so "systolic murmur" needs a finding tag on each case), a one-tap Normal button, and moving the
quiz checkbox out to Quiz mode (R4b).

**Built 2026-12-01 (checked in a browser; not yet on a phone).** One "Find a sound" search box replaces the two dropdowns.
[`v2/findings.json`](../v2/findings.json) is the fixed findings list (see R3), with search aliases (AS, S3, rales, …), and search
matches each clip's finding tags; each diagnosis is also searchable. Choosing a finding plays only matching recordings, a heart finding
dims the lung sites and vice versa, and New patient still follows one person. A **Normal** button swaps to a normal recording at the
same site and back. The quiz checkbox and Reveal button are gone from Explore. The groupings are a draft for clinician review.

Free practice: hear what a finding sounds like at each site. The answer is always shown.

| Question | Decision |
|----------|----------|
| Entry point | **Both, and the finding is optional.** Tapping a sticker with no finding chosen plays a random finding recorded at that site (balanced across findings, like today). Searching or picking a finding filters every site to it. |
| What a tap plays once a finding is chosen | **Only sites where that finding is recorded play it, and the others are dimmed** with a note saying there's no recording there. Clips at different sites may come from different patients. Explore never fills a gap with a normal sound, because that would suggest the finding is absent there. |
| Normal comparison | **A one-tap "Normal" button** switches to a normal recording from the same site and back. |
| Quiz | **Not in Explore.** It moves to its own Quiz mode (R4b). The current "hide the answer" toggle goes away in Explore. |
| Context shown | **Label only**, as today. Keep the short source notes (e.g. "Recorded from a child"). No "listen for" teaching text for now. |
| Heart and lung | **One view.** All stickers stay live, as on the poster. Choosing a heart finding dims the lung sites and vice versa. One finding picker with search covers both. |

## R4b. Quiz mode: name the sound (decided 2026-11-30)

Tests **recognition**; case mode (R5) tests **localization**, so they don't overlap.

Tap any sticker → hear a recording with the answer hidden → pick the finding from 3–4 choices → get the answer and a running score.
Distractors should be plausible for that site and kind (heart choices for a heart site). Details such as session length and
scoring display are still open.

## R5. Case mode: find the abnormality (F3) (planned 2026-12-01)

**Built 2026-12-01 (first version, heart cases).** An Explore / Case switch sits above the diagram. Case data, the
expected-findings maps and teaching lines are in [`v2/cases.json`](../v2/cases.json) (a draft for clinician review). The
pool is 45 patients: 33 BMD-HS adults and 12 CirCor children. What's in this version and what isn't:
- Each site's clip is fixed at case start and saved in the session, so it survives a reload or a sticker opening a new tab.
- Adult cases fill all 15 lung nodes with normals: the front and the back bases from one HF_Lung patient, the axillae from the manikin
  or ICBHI, and the trachea and upper back from an ICBHI adult of the patient's sex. The front and back can be two different people.
- Child cases fill every lung node from ICBHI children, except `RAX` for girls (no girl recorded on the right side).
- *(Until 2026-12-02, adult cases left the trachea, apices and axillae dimmed and child cases had no lung fills. The ICBHI
  metadata closed both gaps.)*
- Heart sites are never filled from another person. Every case patient is recorded at all four valve areas, and Erb's point
  stays dimmed.
- The answer chips are optional. Reveal works without them, so a facilitator can run it as a group discussion. There's no score.
- Not yet: a per-site map drawn on the diagram beyond the loudest-site ring, and clinician sign-off on `cases.json`.

**Lung cases built 2026-12-02.** One HF_Lung_V1 session is one patient: the device records six channels at the same moment,
and they play at `RUP`, `RMID`, `RPB` (right) and `LUP`, `LMID`, `LPB` (left). `build_v2.py` (`hf_sessions`) exports
whole sessions (all six channels from the same 15 s segment, patient `hflung:<session>`), keeping each channel's own labels.
These clips are for Case mode only; Explore keeps its hand-picked HF_Lung clips.
- **Pool:** 20 sessions picked round-robin across the case findings (crackles, wheeze, rhonchi and their combinations),
  preferring sessions where the finding is heard at some sites and absent at others. 29 sessions qualify; the cap keeps
  `sounds/v2/` small (each session adds about 0.6 MB). Raise `hf(sessions=…)` to use more.
- **Per site, measured (like CirCor):** *heard* (a clear added sound: 3+ crackles, or wheeze/rhonchi for 15%+ of the loop),
  *faint* (the annotator marked it, but below that) or *not heard*. HF_Lung has no diagnoses, so the case is the finding,
  not a disease.
- **Questions:** what added sounds (Normal, crackles, wheeze, rhonchi or a combination), then select every site where you hear
  them. "Where" is right when every clearly heard site is picked and no silent one is; faint sites count either way.
- **Reveal:** the chest rings the sites where sounds were heard and marks the group's picks right or wrong. A table lists all six
  sites with what was marked there ("Crackles", "Wheeze (faint)", "No added sounds") and whether the group listened.
- Heart sites stay dimmed (no heart recording from this person). So do the trachea, axillae and upper/lower back, which the
  device didn't cover: an added sound could be there, so filling them with someone else's normal would be a guess.
- New cases alternate evenly between heart and lung. HF_Lung has no sexes, so lung cases only come up with no sex chosen.
- Still to do: a clinician check of the heard/faint thresholds and the teaching lines; lung pathologies with diagnoses
  (asthma, COPD, heart failure, pneumonia) need a dataset that has them (ICBHI with its diagnosis file).

**The picture:** a group of med students around one poster and phone, like a class with a patient. They listen at
several sites, discuss, and agree on **what the finding is, where it is loudest, and what it means**. The patient must
behave like a real one: go to the apex, move away, come back, and the apex sounds **exactly the same**. Something only
audible in some places stays only audible there.

### Flow

1. **Start case.** The app picks a recorded patient. The case name is hidden: the screen shows only "Case 3 · adult" or
   "Case 3 · child" (age group is fine to show, since a clinician would know it).
2. **Listen.** Tap stickers in any order, as often as you like. Each site plays the **one clip** fixed for that site
   when the case started. Tapped sites are ticked on the diagram.
3. **Answer** (one shared answer, entered after discussion):
   - **Finding:** pick from a short list (e.g. systolic murmur, diastolic murmur, normal).
   - **Loudest site:** tap it on the diagram.
   - **What it means** (adult cases only): pick the lesion (AS, AR, MS, MR, MVP, mixed).
4. **Reveal:** the answer, and for each site what it is in this patient (murmur heard / not heard / loudest, where
   the data says), which sites were never listened to, and a short teaching line ("AS: loudest at the aortic area,
   radiates to the carotids"). **Next case** or **Same case again**.

A facilitator can skip the answer step and just tap **Reveal** after the discussion, so the mode works for a class
as well as for solo practice. There's no score in the first build.

### Consistency rules (what makes it feel like a real patient)

- At case start, build a **site → clip map** from one patient and keep it for the whole case. Taps never re-roll.
  (Today Explore picks at random among a patient's clips, and plays a *different* patient where the locked one wasn't
  recorded. Case mode must do neither.)
- **A case may draw on several patients and datasets, as long as the result matches how the body works** (decided
  2026-12-01). Each case has an **expected-findings map**: for every site, what a clinician would expect to hear with
  this pathology (`loudest`, `heard`, `normal`, or `unknown`). Then, for each site:
  1. Use the case's main patient if they were recorded there.
  2. Otherwise, if the map says **normal**, use a normal recording of that site from another patient or dataset. This
     matches reality: with AS you'd expect normal vesicular breath sounds over the lungs, so any real normal lung recording
     from that spot is accurate.
  3. Otherwise (`loudest`, `heard` or `unknown` with no recording) the site is dimmed as "not recorded in this case".
     It never gets a normal sound where the finding should be audible, because that would teach that it's absent.
- The filled-in clips are chosen once, at case start, like the rest of the map, so they don't change either.
- **Keep the virtual patient believable:** fill from the same age group (a child's heart rate and breath sounds differ
  from an adult's) and, for heart sites, prefer a normal recording with a heart rate close to the main patient's. Two heart
  sites a few centimetres apart can't have different heart rates in one body. If no close match exists, leave the heart
  site dimmed rather than fill it. Lung fills don't need this, because breath sounds aren't tied to heart rate.
- Example, adult AS: `AO` loudest, `PUL` `TRI` `MIT` heard (the same BMD-HS patient, recorded at all four), `ERB` heard
  (no recording, so dimmed), every lung site normal (filled from HF_Lung, the manikin or ICBHI normals at that spot).
- The case and its site map are saved in the session (`localStorage`), so an iPhone opening a new tab per sticker
  resumes the same patient and the same clips.
- "Same case again" keeps the map. "Next case" picks a different patient, without repeats until the pool runs out.

### Which recordings can be cases (heart first)

| Source | Patients | Answer key for "loudest site" | "What it means" |
|--------|----------|-------------------------------|-----------------|
| CirCor (children) | 9 with murmurs (early, mid, holosystolic), 3 normal, all 4 valve sites | **Measured on the patient:** each site labeled murmur heard / not heard, and the loudest site | Timing only. CirCor has no diagnosis, so this step is skipped. |
| BMD-HS (adults) | 33 (AS, AR, MS, MR, AS+AR, MS+MR, multi-valve, normal, 1 MVP), all 4 valve sites | **Clinical expectation** for the lesion (decided 2026-12-01; see below) | Echo-confirmed lesion |
| HF_Lung (lungs) | 20 sessions (of 29 that qualify), all 6 channels from one moment, findings differ by site | **Measured per site** from the labels: heard / faint / not heard | n/a (no diagnoses) |

**Lungs came after heart cases** and were built 2026-12-02 (above). With the nodes now fixed, the six HF_Lung channels
reach six of the 15 lung nodes, front and back, which is enough for a "where is it heard" case. The other nine stay dimmed.

### Answer key for the BMD-HS adults (decided 2026-12-01)

BMD-HS cases follow **medical knowledge of each lesion and what a clinician would expect to find**. The
expected-findings map and the answer come from standard teaching, which matches the reference table in
[FEEDBACK.md](FEEDBACK.md):

| Lesion | Loudest | Also heard / radiation | Expected normal |
|--------|---------|------------------------|-----------------|
| Aortic stenosis | `AO` | toward the carotids and apex; often across the precordium | lungs |
| Aortic regurgitation | `ERB` (valvular) or `AO` (root dilation) | left sternal border | lungs |
| Mitral regurgitation | `MIT` | toward the axilla | lungs |
| Mitral stenosis | `MIT` (low-pitched, best in left lateral position) | localized to the apex | lungs |
| MVP | `MIT` (click, then late systolic murmur) | | lungs |
| Mixed and multi-valve | each lesion's own site | | lungs |

- The table above is a draft for a clinician to check before it ships. Where teaching varies (for example, whether a
  murmur counts as "heard" at a given site) the site is marked `unknown`, so it's never filled with a normal sound.
- The heart sites use the patient's own recordings, so what they hear at each site is real. The map sets the **answer**
  and decides **fills**. It never changes a real recording.
- AR is loudest at `ERB`, where nothing is recorded, so the answer can name a site the group can't listen to. The reveal
  says so ("loudest at Erb's point, not recorded here"). If that gets confusing in testing, grade AR on `AO` or skip it
  until we have Erb's point recordings.
- Later: a clinician could mark the loudest site on the 33 × 4 clips, giving a measured key like CirCor's.

### Build steps

1. Expected-findings maps per case (a small data file), draft from the tables above, for a clinician to review.
2. Case engine: choose the main patient, build and save the site → clip map using the fill rules, dim the rest, never re-roll.
3. Mode switch (Explore / Case) in the header. Case mode hides the case dropdowns and the label until reveal.
4. Answer panel and reveal (per-site map, sites never listened to, teaching line).
5. Teaching lines and finding choices per case, in the same data file.
6. Phone test with a group: does the same site always sound the same, and does it survive iPhone opening new tabs?

## R6. Clinical vignettes (F4)

A case plus a stem (age, sex, complaint, history, vitals) and follow-up questions. A clinician writes or reviews
them. Start with the 8–12 pathologies best supported by recordings.

**Drafted 2026-12-01: 11 vignettes** in [`v2/vignettes.json`](../v2/vignettes.json), readable in [VIGNETTES.md](VIGNETTES.md)
(generated by `python build_v2.py --docs`). There's no screen for them yet.

| # | Vignette | Recorded patient |
|---|----------|------------------|
| 1 | Aortic stenosis: 57-year-old man, exertional near-syncope | BMD-HS 015 |
| 2 | Aortic regurgitation: 24-year-old man, rheumatic, wide pulse pressure | BMD-HS 074 |
| 3 | Mitral regurgitation: 46-year-old man, tired and breathless | BMD-HS 086 |
| 4 | Mitral stenosis: 26-year-old woman, worse after pregnancy | BMD-HS 024 |
| 5 | Mitral valve prolapse: 33-year-old man, palpitations and sharp chest pain | BMD-HS 022 |
| 6 | AS + AR: 17-year-old, murmur at a sports physical (likely bicuspid valve) | BMD-HS 003 |
| 7 | MS + MR: 55-year-old woman, known rheumatic heart disease | BMD-HS 029 |
| 8 | Normal adult: 22-year-old woman, pre-employment check | BMD-HS 106 |
| 9 | Multiple valve disease: 38-year-old man (advanced) | BMD-HS 001 |
| 10 | Child, holosystolic murmur at school screening (diagnosis not given: refer for echo) | CirCor 57706 |
| 11 | Normal child, worried parent | CirCor 85212 |

How they're built:
- **Each vignette is tied to one real recorded patient** whose sex, age band and diagnosis match the story. The build checks the
  patient, condition, sex and finding tags against `clips.json`, and for CirCor the loudest site too. The story itself is fictional.
- **No heart rate or rhythm in the vitals.** The student counts them from the recording, so the story can't contradict what they
  hear. (An automatic rate estimate from the recordings was tried and was unreliable: some patients came out at half or double.)
- **Stories don't describe lung findings**, because Case mode fills the lung sites with normal recordings.
- Each has the answer (findings, loudest site, diagnosis), 1–2 follow-up questions with choices, a teaching point, and a
  "clinician check" note where the recording may not show the classic sign (for example, the MS rumble in a supine diaphragm recording).
- **One lung vignette, COPD (built 2026-12-02).** HF_Lung has no diagnoses, so its crackles and wheezes can't honestly be given a
  story. ICBHI's diagnoses give COPD; it has almost no asthma or pneumonia (see R2a), so none for those.
- Next: clinician review of the stories and answer keys.

**Vignette mode (built 2026-12-01):** [`v2/vignette.html`](../v2/vignette.html), reached from a third mode button (Vignette) in
`v2/index.html`. The mockup at [`v2/mockups/vignette.html`](../v2/mockups/vignette.html) was approved the same day and built from.
Stickers work as in the other modes: while Vignette is the session's mode, `index.html` sends `#/SITE` to `vignette.html`, and the
run (patient, step, answers) is kept in localStorage so a tab opened by a sticker carries on with the same patient. Web NFC, the
"Tap to play" audio unlock and the iPhone silent-switch fix come from `index.html`. Explore and Case go back to `index.html?mode=…`.
It follows the manikin-lab and OSCE order from
[the UX conventions report](../reports/Auscultation%20trainer%20UX%20conventions.md) ("Listen Before You Auscultate": history, predict, listen, localize, interpret, reveal).
It has to work for a group at the poster, a solo learner and an instructor at a projector (decided 2026-12-01).
1. **Choose a patient.** Rows show only age, sex and the presenting complaint, never the diagnosis or title. There's also a Random button and done ticks.
2. **History.** The story, the exam and a vitals grid in which HR says "Count" and Rhythm says "Listen". Then an optional prediction:
   "what do you expect to hear?"
3. **Examine.** The v2 chest, playing this patient's own recordings (adult lungs: normal HF_Lung recordings made at the exact spot).
   A collapsible patient strip, the recording position as a caption, prompts in place of a facilitator, and "2 of 4 heart sites".
4. **Answer, every step skippable.** Finding (choose all you hear, with timing-based names) → best heard at (tap the chest; Erb's point
   can be picked even with no recording) → diagnosis (skipped for CirCor, which has no diagnosis) → the vignette's follow-ups.
   "Skip to reveal" is always there, so a group can just discuss.
5. **Reveal.** One OSCE-style sentence, the diagnosis, a score only for the steps answered (plus the prediction), and the answer key
   on the chest (loudest, heard, not heard; sites never listened to are faded), the teaching point and the follow-up answers.
   A waveform of the recording and a line on what's real versus written were tried and cut in review; a Sources link stays.
- Wide screens (960px and up, for projecting) use two columns: the story and questions on the left, the chest on the right, with larger type.
- Product context for design work is now in [`PRODUCT.md`](../PRODUCT.md).
- Open questions for testing: does the prediction step help or slow groups down; whether the multi-select finding question
  is too hard for the four-murmur case.

## D. Sourcing: critical path

The 2026-11-30 research is summarized in [RESOURCES.md](RESOURCES.md). In short: real recordings from one patient at
several sites exist only for children's murmurs (CirCor), adult AS/AR/MR/MS (BMD-HS), COPD and
localized crackles/wheezes. We have permission to use every clip we have access to, so the limit is what's
available, not licensing. **The case catalog follows the data, not the textbook.** Pathologies without real
recordings at several sites appear only in Explore, labeled as recorded at one site.

The per-site plan, the rules for when a recording may play at a node it wasn't recorded at, and the order of work are in
[DATA_PLAN.md](DATA_PLAN.md) (2026-12-01). Do first: re-import ICBHI with its true locations (trachea and side of chest
included), then HF_Lung_V1, RespiratoryDatabase@TR and BMD-HS, and build an attributions page.

**Status 2026-12-01.** Done: ICBHI by true location (with age, sex and diagnosis support), HF_Lung_V1, BMD-HS, rule P3 and
the attributions page. **RespiratoryDatabase@TR was reviewed and not imported.** It gives one COPD grade per patient but no
labels for the sounds in each recording, and its front channels (L4/R4, L6/R6) have no exact spot, so no clip could be placed
or labeled without guessing. Still missing (DATA_PLAN section 6 has the full list): the ICBHI metadata files, real recordings
at Erb's point, focal findings at the apices, stridor recorded at the neck, and posterior sites.

## Alignment with DXWP-96028-2026 (added 2026-12-02)

Checked against the DesX paper *Auscultation Trainer: Research & Development*. Nothing built contradicts it. These are the gaps.
Owners, order and whether each is in scope for the 05 MAR 2027 deadline are not decided.

| # | Gap | Paper says | Today | Possible next step |
|---|-----|-----------|-------|--------------------|
| A1 | Audience | Health workers in LMICs, including non-physician primary workers | Medical and nursing students (PRODUCT.md) | Add the user group, write real personas and a journey map, test with a primary-care worker |
| A2 | Offline use | Resource-constrained settings | Static site, online only, NFC phone needed, iPhone opens a tab per tag | Service worker to cache the page and clips (~15 MB), or a native wrapper (see R1) |
| A3 | Lung coverage | Respiratory disease equal to heart; crackles, rhonchi, wheeze, stridor | **Lung cases built 2026-12-02** (20 HF_Lung sessions, six sites each, by finding rather than diagnosis). Every lung node has crackles or wheeze in Explore. Still no lung vignettes and no stridor recording | Lung vignettes or diagnosis cases from ICBHI COPD patients (see R6); stridor needs our own recordings |
| A4 | Cost and hours | Under $300 to manufacture, 300 development hours, by 05 MAR 2027 | Not tracked | Keep a bill of materials and an hours log in `docs/` |
| A5 | Posterior sites | Prior art (MATT) covers anterior and posterior | **Built 2026-12-02:** Front / Back switch in v2 with 8 back sites; front trimmed to 7 lung sites | Print the back poster; clinician check of back landmarks; back sites have normals only (plus HF_Lung crackles and wheeze at the bases) until a source with logged back spots is added |
| A6 | Referral | Know when further investigation or referral is needed | **Done 2026-12-02:** every vignette ends with a referral question using three tiers (urgent about 2 weeks, soon 4 to 6 weeks, routine a few months, or none). Palpitation cases include an ECG. Checked against NICE NG208 and the 2020 ACC/AHA guideline | Clinician check of the tiers and pre-referral steps; no wrong-but-responsible distractors yet |
| A7 | AI stethoscopes | Prepare learners for conventional and AI-enabled stethoscopes | No placement feedback or recording practice | Decide whether this is in scope |

## Open questions

1. ~~Explore mode: the six questions in R4.~~ Settled 2026-11-30 (see R4 and R4b).
2. ~~Can a case combine sites from different patients?~~ Settled 2026-12-01: yes, as long as it matches how the body works (see R5, consistency rules).
3. Who owns the clinical findings matrix, and who reviews vignettes?
4. Which pathologies come first?
5. ~~Exact anterior lung landmarks.~~ Settled 2026-11-30: the 11 mannequin nodes (see R2).
