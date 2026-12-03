# Data plan: real recordings for every v2 site

How each site on the v2 poster gets real recordings, and the rules for when a recording made somewhere else may
play at a node. Written 2026-12-01, building on [ROADMAP.md](ROADMAP.md) (R2 sites, D sourcing) and
[RESOURCES.md](RESOURCES.md). Items marked **[clinician check]** are standard teaching but were not confirmed in a
source we could read this session.

## 1. Medical accuracy check

What the sources support, and what it changes compared with the first brainstorm.

| Claim | Verdict | Source |
|-------|---------|--------|
| Normal breath sounds depend on **location**: tracheal over the trachea; bronchial over the manubrium (and normally the right upper chest); bronchovesicular at the 1st–2nd intercostal spaces anteriorly; vesicular over most of the lung fields | Supported | [Sarkar 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4518345/), [Merck](https://www.merckmanuals.com/professional/pulmonary-disorders/approach-to-the-pulmonary-patient/evaluation-of-the-pulmonary-patient) |
| "Wheeze is diffuse" | **Corrected.** Diffuse in asthma and COPD, but a **focal wheeze means local obstruction** (tumor, plug, foreign body). How far a sound spreads depends on the **diagnosis**, not only the sound. | Sarkar 2015 |
| "Crackles are focal" | **Corrected.** Pneumonia: localized. Heart failure: both sides, **posterior bases**. ILD/IPF: bases first, spreading upward. COPD: scanty and diffuse. Bronchiectasis: often both bases. | Sarkar 2015 |
| Pleural rub is localized | Supported (usually lower lateral **[clinician check]**) | Merck, Sarkar 2015 |
| Stridor is loudest over the neck and trachea | Supported | Merck, Sarkar 2015 |
| Horizontal fissure runs from the sternum along the **4th rib** to meet the oblique fissure | Supported | [TeachMeAnatomy](https://teachmeanatomy.info/thorax/organs/lungs/) |
| Oblique fissure reaches the 6th costal cartilage anteriorly and crosses about the 5th rib at the mid-axillary line; lower lung border at the 6th rib (MCL), 8th (mid-axillary), 10th (posterior) | Standard anatomy, **not verified** this session **[clinician check]** | (StatPearls and Kenhub pages could not be read) |
| The **lower lobes lie mostly posterior**; from the front, only a small low-lateral strip is lower lobe | Supported in outline | Wikipedia summary (secondary); Sarkar's HF advice agrees |
| No lung sound is specific to one disease or site, and examiners often disagree | Supported | [StatPearls NBK537253](https://www.ncbi.nlm.nih.gov/books/NBK537253/), [UW physdx](https://depts.washington.edu/physdx/pulmonary/evid1.html) |

What this changes:

1. **How far a recording may spread is set per recording, from its finding and its diagnosis.** A wheeze from an
   asthma or COPD patient may fill its lobe. A wheeze with no diagnosis may not, because it could be a focal obstruction.
2. **Normal sounds have zones, not lobes.** The trachea node is tracheal: a trachea recording must not play anywhere
   else, and a chest recording must not play there. The upper-chest (`UP`, 2nd ICS MCL) nodes sit at the lateral edge
   of the bronchovesicular zone (1st–2nd ICS, strongest near the sternum), so either normal may play there **[clinician check]**.
3. **Heart failure and ILD crackles are classically posterior.** The front-only poster can show them only at the base
   nodes, and the app should say "classically heard best at the back".
4. **The axilla nodes (`RAX`, `LAX`, 5th ICS mid-axillary line) sit where the fissures meet the side of the chest.**
   `RAX` is tagged right middle or lower lobe and `LAX` left upper (lingula) or lower lobe: **boundary nodes [clinician check]**.
   A recording from either lobe may use them. (Replaced `RLAT`/`LLAT` on 2026-12-01, see [LUNG_SITES.md](LUNG_SITES.md).)

## 2. Placement rules

A recording carries: its dataset, where it was really recorded (landmark, side, lobe, or "unknown"), the patient,
the diagnosis if known, and the finding. It may play at a node under the **first** rule that matches. Whatever rule
places it, the readout always says where it was really recorded.

| # | Rule | When it applies | Where it may play |
|---|------|-----------------|-------------------|
| P1 | **Exact** | Recorded at the node's landmark (same line, within one intercostal space) | That node |
| P2 | **Nearest in lobe** | Lobe known, finding is focal or the diagnosis is unknown | The nearest node in the same lobe (current v2 behaviour) |
| P3 | **Diffuse fill** | Lobe known, and the diagnosis makes the finding diffuse: wheeze or rhonchi in asthma/COPD, scanty coarse crackles in COPD | Every node in that lobe, same side |
| P4 | **Normal zone** | Normal breath sound, side known | Nodes in the same normal-sound zone on that side: vesicular (`SC`, `UP`, `MID`, `AX`, `BASE`), bronchovesicular (`UP`, edge of zone), tracheal (`TRACH`) |
| P5 | **Coarse location** | Only the side (and front or lateral) is known, as in ICBHI | Only via P3 or P4. Never for focal findings. |
| P6 | **Stridor** | Stridor | `TRACH` only |
| — | **Case mode** | Any case | Only recordings of **one patient at several sites** (P1 for every node). No borrowing. |

The spread table behind P3 lives in `v2/sites.json` next to the sites, so a clinician can review and edit it in one place.

## 3. Per-site plan

"Now" = files already in the repo. "Next" = public datasets to add, in order. Lobe and zone are what the rules use.

### Lung

| Node | Lobe / normal zone | Now | Next (rule) | Gap after all public data |
|------|--------------------|-----|-------------|---------------------------|
| `TRACH` | Trachea / tracheal | none | **ICBHI `Tc`** (real patients, diagnoses; P1). Stridor: HF_Lung has stridor labels but at chest sites, so not here. | Stridor recorded at the neck |
| `RSC` `LSC` apex | RUL / LUL, vesicular | none | No dataset records above the clavicle. Normals via P4, asthma/COPD wheeze via P3, from upper-lobe recordings. | Focal apical findings (e.g. upper-lobe pneumonia). MSCAD has "apical" sites but is gated and NC-SA licensed. |
| `RUP` `LUP` upper chest (2nd ICS MCL) | RUL / LUL, vesicular to bronchovesicular | HLS-CMDS `RUA`/`LUA` (manikin, P1). ICBHI `Ar`/`Al` assigned to a **random** zone (wrong, see step 1) | **HF_Lung L1 / L5** (2nd ICS MCL, P1, same patient); RespiratoryDatabase@TR upper-anterior channels (P1, once positions are confirmed) | Bronchovesicular normals from healthy adults at this exact spot |
| `RMID` `LMID` mid-chest (4th ICS MCL) | RML / lingula (LUL), vesicular | HLS-CMDS `RMA` / `LMA` (manikin, P1) | HF_Lung L2 (5th ICS right MCL, middle lobe) → `RMID` and L6 (5th ICS left MCL, lingula) → `LMID` (P1, within one ICS). RespDB@TR mid-anterior channels. | Focal right-middle-lobe and lingular pneumonia from real patients |
| `RAX` axilla (boundary) | RML or RLL / vesicular | none | **HF_Lung L3** (4th ICS right mid-axillary, middle lobe; P1, within one ICS). ICBHI `Lr` via P4/P3 only (height unknown). | none for common findings |
| `LAX` axilla (boundary) | LUL or LLL / vesicular | none | **HF_Lung L7** (4th ICS left mid-axillary, upper lobe; P1, within one ICS). ICBHI `Ll` via P4/P3. RespDB@TR costophrenic channels if lateral. | Focal left lower-lobe findings recorded laterally |
| `RBASE` `LBASE` base | RLL / LLL, vesicular | HLS-CMDS `RLA` / `LLA` (manikin, 6th ICS MCL, P2) | **HF_Lung L4** (10th ICS right mid-axillary, lower lobe, P2). HF_Lung L8 is listed as "10th ICS left MCL", likely a typo for mid-axillary: **check the files before using it**. RespDB@TR lower and costophrenic channels. KAUH "anterior lower" with HF or fibrosis diagnoses, via P3. | Heart failure and ILD crackles are classically **posterior**. Show them here with a note, and add back-of-chest sites later. |

### Heart

| Site | Now | Next | Gap |
|------|-----|------|-----|
| `AO` `PUL` `TRI` `MIT` | CirCor (children, real, valve sites), HLS-CMDS (manikin) | **BMD-HS**: adults, echo-confirmed AS, AR, MS, MR and multi-valve disease at these 4 sites, 8 recordings per subject (sitting and supine). Licence is unconfirmed: the paper is CC BY-NC-SA and the GitHub repo returned 404, so contact the authors. RespDB@TR has 4 heart channels, from COPD patients. | Adult HCM, VSD, ASD (no open labeled set) |
| `ERB` | none | No public dataset records at Erb's point. (BMD-HS AR is recorded at the aortic and pulmonic sites, not here, so it doesn't count.) | **Our own recordings** with a clinical partner, with consent and ethics approval, or a request to dataset authors. Until then it stays faded. |

## 4. Work steps, in order

1. **Fix and extend ICBHI (data already in hand).** `build_extra.py` already reads the location field (`Al`/`Ar`
   in the filename) and drops the others.
   - Stop the round-robin zone and keep the true location (`Tc`, `Al`, `Ar`, `Ll`, `Lr`) plus the patient ID.
   - Read the per-patient diagnosis file.
   - Import `Tc` and `Ll`/`Lr` clips.
   - Write to a **v2-only manifest** (e.g. `v2/clips.json`) with new files in `sounds/`, so v1 and `sounds.json` stay untouched.
   - *Coverage after:* `TRACH` gets real recordings. `RAX`/`LAX` get normals and asthma/COPD wheeze.
   - **Done 2026-12-01**, except for the diagnosis and age data. `build_v2.py` keeps the true location (`Tc`, `Al`, `Ar`, `Ll`, `Lr`)
     and patient ID, and reads the per-patient files `ICBHI_Challenge_diagnosis.txt` and
     `ICBHI_Challenge_demographic_information.txt` if they are anywhere under `New data/ICBHI_final_database/`. **Neither file is
     there yet** (the official download was blocked by an expired certificate). Once both are added and the build is re-run:
     clips carry age, sex and diagnosis, children are tagged for child cases, and chest wheeze (asthma, COPD) and crackles (COPD)
     come in with `spread: diffuse` for P3. Without them, only tracheal clips and chest normals are used, as before.
2. **Build the rules in v2.** Add P1–P6 and the spread table to `sites.json`. Clips carry `recordedAt`, `diagnosis`
   and `patient`. The readout shows "Recorded at …" and the rule used. Add the "classically posterior" note for basal crackles.
3. **Clinician review** of: the spread table, boundary nodes (`RAX`, `LAX`), oblique-fissure and lower-border
   landmarks, and the zone of each node. Before Explore ships.
4. **Download HF_Lung_V1** (CC BY 4.0).
   - Take the multichannel files with an `L1`–`L8` location. The README says files without a location must not be given one.
   - Group files recorded at the same time into one patient set.
   - Pick 15 s segments with labeled crackle, wheeze or rhonchi events.
   - There are no diagnoses, so P1/P2 only.
   - *Coverage after:* `RUP`/`LUP`, `RMID`/`LMID`, `RAX`/`LAX`, `RBASE` (and `LBASE` if L8 checks out), with same-patient sets for Case mode.
   - **Done 2026-12-01 (`build_v2.py`), with one surprise:** the files contain only L1, L2, L4, L5, L6 and L8. There is no L3/L7,
     so `RAX`/`LAX` get nothing from HF_Lung. L8 is placed as left mid-axillary **[clinician check]**. Steps 1 (without
     diagnoses, which aren't in `New data/`), 2 (P1, P2, P4, P6) and 6 (BMD-HS) are also done. See ROADMAP R2a.
5. **RespiratoryDatabase@TR** (CC BY 4.0). **Reviewed 2026-12-01, not imported** (see below).
   - Read the paper for the exact positions of the 12 lung channels (the abstract only says upper, middle, lower and
     costophrenic, front and back).
   - COPD severity labels let wheeze and scanty crackles use P3.
   - *Coverage after:* same-patient COPD cases across front and back, plus 4 heart channels.
   - **What we found in the files:** 42 patients × 12 lung channels and a `Labels.xlsx` with only `COPD0`–`COPD4` per patient.
     There are no heart channels in this release and no per-sound labels (no crackle, wheeze or normal marks). COPD0 means
     "at risk", not "normal". P3 needs a known finding and P4 needs a known normal, so no clip qualifies. Channels L6/R6
     ("anterior lower") and the undefined L4/R4 also have no exact spot. **To use it later:** label findings by listening
     (a clinician, per channel), and confirm the channel map from Figure 3a of Altan et al. 2017. Mostly useful for the back poster.
6. **BMD-HS**: confirm the licence with the authors, then import. *Coverage after:* adult valve-disease cases at 4
   heart sites from one patient each.
7. **KAUH** (CC BY 4.0): one site per patient, but with diagnoses (asthma, COPD, HF, fibrosis, pneumonia, effusion).
   Explore only, via P2–P4.
8. **Remaining gaps** (Erb's point, the apices, stridor at the neck): our own recordings with a clinical
   partner, or requests to dataset authors.
9. **Attributions page** listing every dataset and licence (roadmap D). Needed before any wider release.
   **Done 2026-12-01:** `v2/attributions.html` (linked from the ⓘ popover), with authors, DOI, license, processing notes and
   live clip counts from `clips.json`. RespiratoryDatabase@TR is listed as "reviewed, not used yet".

## 5. Coverage at a glance

● real recording at the site · ◐ borrowed by rule (P2–P4) · ○ nothing

| Node | Today | After step 1–2 | After step 4–6 |
|------|-------|----------------|----------------|
| TRACH | ○ | ● | ● |
| R/L SC | ○ | ◐ | ◐ |
| R/L UP | ● manikin | ● manikin | ● |
| RMID / LMID | ● manikin | ● manikin | ● |
| RAX / LAX | ○ | ◐ | ◐ (HF_Lung has no L3/L7) |
| RBASE / LBASE | ◐ manikin | ◐ | ● / ● if L8 checks out |

*(Lung rows updated 2026-12-01 after the nodes moved to the standard sites; manikin = HLS-CMDS.)*
| AO PUL TRI MIT | ● | ● | ● adults (BMD-HS) |
| ERB | ○ | ○ | ○ until we record |

*(The table above predates the back view; the audit below is the current picture.)*

### Data-use audit, 2026-12-02 (nodes fixed: 5 heart, 7 front lung, 8 back lung)

Worked out by running the page's own placement (`placeClip`) and case-building (`buildCase`) code over `v2/clips.json`
(556 clips after the ICBHI metadata arrived, none unplaced). Rule column: exact = P1, lobe = P2, diffuse = P3, zone = P4.

| Node | Explore: what plays (sources, rule) | Case mode, adult heart case | Case mode, child heart case |
|------|-------------------------------------|-----------------------------|-----------------------------|
| `AO` `PUL` `TRI` `MIT` | 52–58 clips each: BMD-HS (8 adult lesions + normal), CirCor (child murmurs, heard/not heard), HLS manikin extras (AF, S3, S4, AV block…). All P1 | patient's own recording | patient's own recording |
| `ERB` | nothing | dimmed | dimmed |
| `TRACH` | ICBHI tracheal: normal, crackles, wheeze, both (P1), adults and children | normal, ICBHI adult of the same sex | normal, ICBHI child |
| `RUP` `LUP` `RMID` `LMID` | HF_Lung (P1) normal, crackles, wheeze, rhonchi; HLS manikin (P1) incl. fine/coarse crackles, pleural rub; ICBHI front normals (P4) and COPD crackles/wheeze (P3) | normal, one HF_Lung patient | normal, ICBHI child |
| `RAX` `LAX` | HLS lower-chest (6th ICS MCL, P2) all findings; ICBHI lateral normals (P4) and COPD crackles/wheeze (P3) | normal, HLS manikin or ICBHI | normal, ICBHI child (`RAX` dimmed for girls: no girl recorded on the right side) |
| `RPA`…`LPL` (6 back) | ICBHI back normals (P4) and COPD crackles, wheeze, both (P3) | normal, ICBHI adult of the same sex | normal, ICBHI child |
| `RPB` `LPB` | HF_Lung L4/L8 (P2 via `playsAt`): normal, crackles, wheeze, rhonchi; ICBHI back normals (P4) and COPD findings (P3) | normal, same HF_Lung patient as the front | normal, ICBHI child |

Fixed in this audit:
- **HF_Lung normals now come from the same patients at every channel.** The device records all channels at once, and 18
  sessions have clean normals at all six, but each channel used to pick its own cleanest sessions, so a case's lungs mixed a
  different stranger at every site. Normals are now ranked by (channels covered, the session's mean noise), so 3 sessions
  supply all six channels. ICBHI normals use the same ranking (patients 163 and 170 now cover all 7 locations).
- **More normals per location** (HF_Lung and ICBHI: 2 → 3), so the six back nodes no longer play the same two recordings.
- **Vignettes fill the lungs the way Case mode does:** all four HF_Lung front sites from one session (they used to take the
  first file found per site, from different people), and the axillae from the manikin lower-chest normals (they were dark).
  Adult vignettes also fill `TRACH` from an adult ICBHI tracheal normal of the patient's sex.
- **ICBHI metadata added** (`ICBHI_Challenge_demographic_information.txt`, `ICBHI_Challenge_diagnosis.txt`, 126 patients).
  The official site's certificate has expired, so they came from two independent GitHub mirrors (the OPERA benchmark repo
  `evelyn0414/OPERA` and `davidesalvi/ICBHI_2017`), which are byte-identical. ICBHI clips now carry age, sex and diagnosis.
  COPD crackles, wheeze and both reach every front, side and back node (P3); only one asthma patient exists, with no usable wheeze.
- **ICBHI normals are picked per sex** and prefer patients without lung disease (Healthy, URTI). Every one of those is a child:
  **ICBHI has no healthy adults**, so adult normals are normal breath cycles from COPD patients. **[clinician check]** whether
  that is acceptable as "normal lungs" in a heart case.
- Result: every adult heart case (33) now has all 15 lung nodes filled; child heart cases (12) fill all lung nodes except
  `RAX` for girls. `ERB` is the only node dark in every case.

- **HF_Lung sessions are now lung cases** (built the same day). 54 sessions have all six channels. A segment qualifies
  when every channel has a usable loop (3+ inhalations, no stridor) and at least one channel has a clear added sound;
  29 sessions qualify and 20 are exported, spread across the findings, as whole sessions (`hf_sessions`: one 15 s segment,
  all six channels, patient `hflung:<session>`, each channel's own labels in `marks`). In a lung case `RUP` `RMID` `RPB`
  `LUP` `LMID` `LPB` play that one patient; the heart sites, `TRACH`, `RAX` `LAX` and the other six back nodes are dimmed.
  The page keeps these clips out of Explore. The build checks that every exported session has all six channels and that
  its case condition in `cases.json` lists exactly the session's clear findings.

Not used, and why:
- **ICBHI chest findings outside COPD** (pneumonia, bronchiectasis, LRTI, bronchiolitis crackles): only the side is logged and
  these are focal or patchy, so P3 doesn't allow them. They would be good material once a clinician agrees a spread rule.
- **HLS manikin heart extras** (AF, S3, S4, AV block, tachycardia) are Explore only: manikin clips have no patient, so no case.

## 6. Still missing

| Gap | Why | What would close it |
|-----|-----|---------------------|
| Healthy adult lung normals | ICBHI's healthy patients are all children; adult normals come from COPD patients' normal cycles | A healthy-adult lung dataset with site labels, or our own recordings |
| `ERB` Erb's point | No public dataset records there | Our own recordings (consent, ethics), or ask the BMD-HS or CirCor authors |
| Focal findings at the apices (`RSC`/`LSC`) | No dataset records above the clavicle | Our own recordings. MSCAD has "apical" sites but is gated and NC-SA. |
| Adventitious sounds at the axillae beyond P3 | HF_Lung has no L3/L7 files. ICBHI lateral clips give only the side. | Our own recordings at the 4th–5th ICS mid-axillary line |
| Stridor at the neck | HF_Lung stridor was recorded on the chest | Our own recordings, or a pediatric dataset with neck sites |
| Usable RespDB@TR clips | No per-sound labels | Clinician labeling by listening (see step 5) |
| Lung cases beyond six sites | HF_Lung covers 6 of 15 lung nodes; L3/L7 files are missing | RespDB@TR (back and lateral channels, once labelled) or our own multichannel recordings |
| Back of the chest | Back view built 2026-12-02; ICBHI `Pl`/`Pr` normals by side (P4) and HF_Lung L4/L8 at the bases | RespDB@TR back channels (needs per-sound labels first) |
