# Roadmap: v2

How we plan to address the feedback in [FEEDBACK.md](FEEDBACK.md). Status: **R1 and R2 built** (v2 beta at `/v2/`, awaiting phone tests); the rest is planned.
Last updated 2026-11-30.

## Decisions so far

| Decision | Why |
|----------|-----|
| v2 stays a **website**, built so it can be wrapped as a native app later | No install, phones get passed around, changes ship instantly. Android and iPhone both worked in testing. |
| **Anterior only** for now. Back sites come once anterior is settled. | Keep scope small. |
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
  Filling them (Erb's point, trachea, apices, axillae) is part of D.
- Lobe assignments for the axilla nodes (boundary of the middle/lingula and lower lobes) and for recordings at the 4th–6th ICS are
  surface-anatomy calls and should be checked by a clinician.
- New torso artwork that we draw ourselves. Reference figures are copyrighted.

## R3. Shared data model

- **Findings:** a fixed list in categories: murmurs (systolic/diastolic/continuous), extra heart sounds
  (S3, S4, clicks, opening snap, rubs), rhythms, breath-sound types (vesicular, bronchial, diminished/absent),
  added lung sounds (crackles, wheeze, rhonchi, stridor, pleural rub).
- **Clips:** each tagged with finding(s), site, source, recording patient ID (so clips from the same person
  stay together), sex, and age group.
- **Pathologies:** for each site, the finding heard there, including "normal for this site". Only built from
  real recordings of the same patient, or from a clinician-approved set where the sites come from different
  patients (we need to decide if that's acceptable; see open questions).

## R4. Explore mode (decided 2026-11-30)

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

## R5. Case mode: find the abnormality (F3)

Start a case → tap sites in any order → mark the site(s) where it's abnormal and choose the finding →
reveal with teaching points, a map of each site, and which sites were skipped (and, for lungs, whether left
and right were compared).

Limited to pathologies where we have real recordings of the same patient at several sites. Today that's mainly
CirCor (pediatric murmurs, 4 heart sites). Lung coverage depends on D.

## R6. Clinical vignettes (F4)

A case plus a stem (age, sex, complaint, history, vitals) and follow-up questions. A clinician writes or reviews
them. Start with the 8–12 pathologies best supported by recordings.

## D. Sourcing: critical path

The 2026-11-30 research is summarized in [RESOURCES.md](RESOURCES.md). In short: real recordings from one patient at
several sites exist only for children's murmurs (CirCor), adult AS/AR/MR/MS (BMD-HS), COPD and
localized crackles/wheezes. We have permission to use every clip we have access to, so the limit is what's
available, not licensing. **The case catalog follows the data, not the textbook.** Pathologies without real
recordings at several sites appear only in Explore, labeled as recorded at one site.

The per-site plan, the rules for when a recording may play at a node it wasn't recorded at, and the order of work are in
[DATA_PLAN.md](DATA_PLAN.md) (2026-12-01). Do first: re-import ICBHI with its true locations (trachea and side of chest
included), then HF_Lung_V1, RespiratoryDatabase@TR and BMD-HS, and build an attributions page.

## Open questions

1. ~~Explore mode: the six questions in R4.~~ Settled 2026-11-30 (see R4 and R4b).
2. Can a case combine sites recorded from **different** patients if a clinician approves it, or must it be one patient?
3. Who owns the clinical findings matrix, and who reviews vignettes?
4. Which pathologies come first?
5. ~~Exact anterior lung landmarks.~~ Settled 2026-11-30: the 11 mannequin nodes (see R2).
