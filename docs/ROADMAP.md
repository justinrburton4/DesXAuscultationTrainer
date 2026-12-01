# Roadmap: v2

How we plan to address the feedback in [FEEDBACK.md](FEEDBACK.md). Status: **R1 built** (v2 beta at `/v2/`, awaiting phone tests); the rest is planned.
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
   R2 new sites ───────┼─► R3 data model ─► R4 ─► R5 ─► R6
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

## R2. Anterior site set

| Group | Sites |
|-------|-------|
| Heart (5) | Aortic `AO`, Pulmonic `PUL`, Erb's point `ERB`, Tricuspid `TRI`, Mitral/apex `MIT` |
| Lung (~11) | Trachea, then left/right pairs: above the clavicles, below the clavicles, mid-chest, two lower pairs along the sides |

- Exact lung landmarks to be confirmed with testers (based on the stepladder teaching and the mannequin reference).
- Site positions live in a config file, since circles get moved on the poster.
- Old codes (`RUSB LUSB LLSB A`) stay as aliases for stickers already out there. `RC`/`LC` are retired.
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

Do first: download BMD-HS, HF_Lung_V1 and RespiratoryDatabase@TR, and build an attributions page.

## Open questions

1. ~~Explore mode: the six questions in R4.~~ Settled 2026-11-30 (see R4 and R4b).
2. Can a case combine sites recorded from **different** patients if a clinician approves it, or must it be one patient?
3. Who owns the clinical findings matrix, and who reviews vignettes?
4. Which pathologies come first?
5. Exact anterior lung landmarks.
