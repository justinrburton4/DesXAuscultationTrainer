# Lung auscultation sites: what to include

Research note, 2026-12-01. Goal: choose lung nodes that match what students practise for OSCEs and what clinicians
actually listen to. Builds on [ROADMAP.md](ROADMAP.md) (R2, "anterior only for now") and [DATA_PLAN.md](DATA_PLAN.md).

## 1. What the sources teach

There is no single standard. Sources disagree on the count (8 to 24 sites) and on whether to start front or back.
I found no study that measures the minimum number of sites needed. Every source agrees on three rules:

1. **Cover every lobe**, including the right middle lobe and lingula.
2. **Compare side to side** at each level (left, then right, then down), not down one side and then the other.
3. **Listen through a full breath** at each site, and avoid bone (scapula, clavicle) and breast tissue.

| Source | Anterior | Lateral | Posterior |
|---|---|---|---|
| [Geeky Medics OSCE guide](https://geekymedics.com/respiratory-examination-2/) (UK med-school standard) | 5 pairs: supraclavicular, upper (~2nd ICS MCL), mid (~4th ICS), lower, and a lower-lateral pair toward the axilla | included in anterior set | 4 pairs: apex above scapula, two interscapular, bases below scapula |
| [Open RN Nursing Skills 2e, §10.3](https://wtcs.pressbooks.pub/nursingskills/chapter/10-3-respiratory-assessment/) (CC BY 4.0) | 12 sites (6 pairs): supraclavicular, 3 parasternal levels (kept medial to avoid breast), 2 lower-lateral | — | 12 sites (6 pairs), zig-zag, medial to scapula, bases widen laterally |
| [Toronto Met. nursing text](https://pressbooks.library.torontomu.ca/assessmentnursing/chapter/posterior-and-lateral-thorax-auscultation/) | apices, then side to side down near sternum | **3 right** (upper, middle, lower lobe), **2 left** (upper, lower) | 4–8 per side; "posterior thorax is primarily lower lobes" |
| [Wikipedia, Respiratory examination](https://en.wikipedia.org/wiki/Respiratory_examination) | upper lobes | **right axilla = middle lobe, left axilla = lingula** | lower lobes fill ~¾ of posterior fields |
| [UCSD lung exam outline](https://meded.ucsd.edu/clinicalmed/lung.htm) (via search snippet; page blocked) | anterior fields, then trachea | right middle lobe | posterior first, top to bottom |
| [StatPearls NBK459253](https://www.ncbi.nlm.nih.gov/books/NBK459253/) (via snippet) | RML heard "laterally and in the lower anterior right chest" | — | middle lobe has no posterior projection |

### Anatomy that decides the sites

- **Horizontal fissure:** 4th rib at the right sternal border to ~5th rib at the mid-axillary line. Below it, on the
  right front, is the middle lobe.
- **Oblique fissure:** T3 spinous process round to the 6th rib at the mid-clavicular line. Anteriorly, almost
  everything above it is upper/middle lobe, so **the lower lobes are reached mainly from the back and the side**.
- **Lower lung edge at rest:** 6th rib at MCL, 8th rib at MAL, 10th rib posteriorly. A site at the 6th ICS MCL is at
  or below the lung edge.

### What clinicians actually do

- With a patient sitting up, the **back gets the most attention**: it is mostly lower lobe, which is where the common
  findings live (gravity-dependent crackles in heart failure, pulmonary fibrosis, basal pneumonia, effusion).
  [Open RN](https://wtcs.pressbooks.pub/nursingskills/chapter/10-3-respiratory-assessment/) even advises starting at
  the bases in a breathless patient, before they tire.
- **Anterior + axillary** is what's possible with a supine or ventilated patient, and it is the only route to the
  **right middle lobe** (front or right axilla) and the **lingula** (front or left axilla).
- Apices matter less often (upper-lobe pneumonia, TB, apical masses). The trachea is not on most checklists but is the
  reference for bronchial breath sounds and the place for stridor.

## 2. How the current v2 nodes compare

Current set (`v2/sites.json`, from the commercial mannequin): `TRACH`, apex ×2, `IC` ×2 (1st ICS), `MID` ×2 (3rd ICS
MCL), `LAT` ×2 (5th ICS AAL), `BASE` ×2 (6th ICS AAL).

| Node | Issue |
|---|---|
| `IC` 1st ICS below clavicle | Taught upper-lobe site is the **2nd ICS MCL**. The 1st ICS is crowded against the clavicle and the apex node. |
| `MID` 3rd ICS MCL | Still upper lobe on both sides, so **no node samples the right middle lobe or lingula from the front**. These are the lobes students most often miss, and the reason the front exam exists. |
| `LAT` 5th ICS AAL | Sits on the oblique fissure (DATA_PLAN already calls it a boundary node) and only 1 ICS above `BASE` at nearly the same line, so the two are almost redundant. No node is in the axilla, which every source includes. |
| `BASE` 6th ICS AAL | Good: inside the lung edge and below the oblique fissure, so it is genuinely lower lobe. |

Side benefit: the ICBHI-derived **recording sites are already at the 2nd and 4th ICS MCL** (`RUA/LUA`, `RMA/LMA`).
Moving the `IC` and `MID` nodes there turns rule-P2 "borrowed" clips into **P1 exact matches**.

## 3. Recommendation

### Now: anterior + lateral (keep 11 nodes, move 6) — built in v2, 2026-12-01

| # | Node | Landmark | Lobe(s) | Change |
|---|---|---|---|---|
| 1 | `TRACH` | Over trachea, above sternal notch | trachea (bronchial reference, stridor) | keep |
| 2–3 | `RSC` / `LSC` apex | Supraclavicular fossa | RUL / LUL apex | keep |
| 4–5 | `RUP` / `LUP` upper anterior | **2nd ICS, mid-clavicular line** | RUL / LUL | replaces `IC` (1st ICS) |
| 6–7 | `RMID` / `LMID` mid anterior | **4th ICS, mid-clavicular line** | **RML** / **lingula** | moved down from 3rd ICS; lobe tags change |
| 8–9 | `RAX` / `LAX` axilla | **5th ICS, mid-axillary line** | R: RML/RLL, L: lingula/LLL (boundary) | replaces `LAT`, moved out to the axilla |

Placement notes (as built):
- `LMID` stays on the MCL. Moving it medially would put it over the cardiac notch, where the heart touches the chest wall
  with no lung in front. On the MCL it is one rib space above the mitral node and the markers don't overlap.
- The three right lobes meet near the 5th rib at the mid-axillary line, so no single axillary spot is purely middle lobe.
  At the 5th ICS the axilla node samples the lateral lower lobe with the middle lobe just in front, hence the boundary tag.
  `RMID` is the reliable middle-lobe node.
- The mid-axillary line is the edge of the torso in a front view, so the axilla nodes are drawn at 15 cm from the
  midline (MAL 15.5 cm) to stay inside the outline.
- Old tag codes `RIC LIC RLAT LLAT` are aliases for `RUP LUP RAX LAX`.
| 10–11 | `RBASE` / `LBASE` lower anterolateral | 6th ICS, anterior axillary line | RLL / LLL | keep |

This keeps the node count and poster footprint the same, gives every lobe at least one node, and matches the
Geeky Medics and Open RN front patterns. On a female torso the MCL sites move medial or the breast is displaced, as
Open RN notes. The axillary nodes sit at the edge of a front-view poster; if they don't fit, a small side-view inset is
the usual fix.

### Update 2026-12-02: front trimmed to 7, back added (built in v2)

The front lost `RSC`/`LSC` (supraclavicular apices) and `RBASE`/`LBASE` (6th ICS anterior axillary line). The back
apices and bases replace them, and the old codes are aliases for those back sites. The front keeps what can only be
heard from the front or side: trachea, upper lobes (2nd ICS), right middle lobe and lingula (4th ICS), and the axillae.

Back sites as built (`v2/sites.json`, `anatomyBack`; y is cm below the level of the sternal notch, vertebrae about 2.3 cm apart):

| Node | Landmark | Lobe(s) | at (cm) |
|---|---|---|---|
| `RPA` / `LPA` | above the shoulder blade, beside the spine, T1–T2 | upper | x ±5, y −1.5 |
| `RPU` / `LPU` | between shoulder blade and spine, T3–T4 | upper / lower (boundary: the oblique fissure starts at T3) | x ±4.5, y 3.5 |
| `RPL` / `LPL` | between shoulder blade and spine, T5–T6 | lower | x ±4.5, y 9 |
| `RPB` / `LPB` | below the scapular tip, scapular line, T8–T10 | lower | x ±10, y 16.5 |

Recordings: ICBHI back recordings (`Pl`/`Pr`) log only the side, so they play as normal breath sounds at every back
site on that side (P4). HF_Lung L4/L8 (10th ICS mid-axillary line) play at the back bases (`playsAt`): that spot is
below the lung edge at the side and level with the posterior base. All back sites are tagged vesicular, although the
upper interscapular area is often bronchovesicular. **[clinician check]**, along with the vertebral levels.

Position check, 2026-12-02 (after the face and shoulder blades were drawn):
- `TRACH` moved from 4 cm to 1.5 cm above the notch (both the node and the ICBHI tracheal recording site). At 4 cm it
  sat on the drawn chin: the figure shows only about 3 cm of neck between chin and notch.
- `RPB`/`LPB` moved from 9 to 10 cm out, so they sit on the scapular line under the drawn inferior angle (about
  9.5 cm out, 13 cm down) rather than medial to it. `anatomyBack.scapula.inferior` updated to match the drawing.
- Vertebral levels in the back landmarks are spinous processes (what a clinician palpates), which sit about one
  vertebral body lower than the body of the same number. On that reading the apex (T1–T2), upper interscapular
  (T3–T4, on the start of the oblique fissure), lower interscapular (T5–T6), base (T8–T9, inside the T10 lung edge)
  and the inferior angle (T7) all agree with the drawing.
- Checked and unchanged: aortic and pulmonic (2nd ICS just lateral to the sternal edge), tricuspid (4th ICS left
  lower sternal border), mitral (5th ICS MCL, 9 cm), upper chest (2nd ICS MCL, upper lobes), mid-chest (4th ICS MCL,
  below the horizontal fissure: middle lobe and lingula), axillae (5th ICS MAL, boundary nodes). Erb's point and tricuspid were later
  moved (2026-12-02) onto the pulmonic line at 2.5 cm, with Erb's (lower 3rd ICS) midway between pulmonic and
  tricuspid (lower 4th ICS), as most trainers draw them.

### Posterior plan (as researched, before building)

| Level | Landmark | Lobe |
|---|---|---|
| Apex ×2 | Above the scapular spine, ~T1–T2, paravertebral | upper lobes |
| Upper interscapular ×2 | T3–T4, between scapula and spine | upper (above oblique fissure) / lower |
| Lower interscapular ×2 | T5–T6, medial to scapula | lower lobes |
| Bases ×2 | Below scapular tip, T8–T10, scapular line | lower lobes (HF, ILD, effusion live here) |
| *(optional)* Lateral bases ×2 | T9–T10, posterior axillary line | lower lobes / costophrenic angle |

This is Geeky Medics' four-pair pattern; the optional pair gets to the Open RN/Toronto end of the range. For
heart-failure and fibrosis cases, the posterior bases are the single most valuable addition, so if back sites have to
be phased, add **bases first**.

### Priority if you have to cut

1. Bases (posterior, then anterolateral) · 2. RML/lingula (`MID`, axilla) · 3. Upper anterior · 4. Apices ·
5. Trachea (keep anyway: cheap and it anchors the normal-sound zones).

**Clinician check needed** for the axillary boundary tags, the 2nd ICS MCL normal-sound zone (vesicular vs.
bronchovesicular), and the fissure landmarks below.

## 4. Diagrams

- **Open RN Nursing Skills 2e (CC BY 4.0, reusable with attribution):**
  - Anterior pattern: <https://wtcs.pressbooks.pub/app/uploads/sites/29/2020/07/unnamed-6.png>
    ("Anterior Respiratory Auscultation Pattern.png" by Meredith Pomietlo for Chippewa Valley Technical College)
  - Posterior pattern: <https://wtcs.pressbooks.pub/app/uploads/sites/29/2020/07/unnamed-5.png>
  - Thorax landmarks (anterior, posterior, lateral lines): <https://wtcs.pressbooks.pub/app/uploads/sites/29/2020/07/collage-6.png>
- **Geeky Medics (copyrighted; view only, don't reuse on the poster):**
  - Anterior: <https://geekymedics.com/wp-content/uploads/2025/02/annoated_anterior_respiratory_auscultation_locations-scaled-700x400.jpg>
  - Posterior: <https://geekymedics.com/wp-content/uploads/2025/01/annotated_respiratory_auscultation_locations-scaled-700x400.jpg>
- **Toronto lateral pattern** (3 right, 2 left), Figure 3.12 on the
  [Toronto page](https://pressbooks.library.torontomu.ca/assessmentnursing/chapter/posterior-and-lateral-thorax-auscultation/).

Not checked directly (blocked to automated reading): Littmann/3M auscultation guide, Physiopedia, Bates' Guide
chapter 15. Worth a look by hand before the clinician review.
