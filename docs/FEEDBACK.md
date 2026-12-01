# Feedback log

Raw feedback from people who used the trainer, kept as close to what they said as possible.
The plan for acting on it lives in [ROADMAP.md](ROADMAP.md). Each item has an ID so the roadmap
and commits can point at it.

## Round 1: NFC sticker prototype (logged 2026-11-30)

**Setup:** physical prototype, NFC stickers placed on the body at the current sites, each tag holding
a URL like `…/#/RUSB`. **Testers:** medical students and surgeons.

| ID | Feedback | Status |
|----|----------|--------|
| F1 | Every NFC tap opens a new Chrome tab. This should be avoided. | Planned (R1) |
| F2 | The current sites don't match what med students learn. Testers pointed to the standard cardiac auscultatory areas (aortic, pulmonic, left sternal border / Erb's point, tricuspid, mitral/apex; see the reference below). | Built in v2 (R2) |
| F3 | In practice, clinicians listen at several sites on one patient with one pathology and look for where the abnormality is. Where it's heard depends on the disease (some are loudest at the aortic area, others elsewhere). | Planned (R3) |
| F4 | They want to practice with clinical vignettes (related to F3). | Planned (R4) |

### Clarifications (from the user, 2026-11-30)

- **F3/F4 aren't only about murmurs.** A case plays whatever is audible for that pathology or presentation
  (extra heart sounds, clicks, rubs, rhythm changes, lung findings, and so on).
- **Keep a free-listening mode** like the current one, where users browse by site or by sound type
  (e.g. "systolic murmur").
- **Devices:** testers used both Android and iPhone. Both worked, but Android was more consistent.
  One iPhone user got no audio at all.

### More from testing and project decisions (2026-11-30)

- **Listening:** earbuds and phone speakers both worked well. Testers also turned the volume down and held a
  real stethoscope against the phone, liked it, and found it worked well.
- **Finding search:** users should be able to search by finding (e.g. crackles, systolic murmur).
- **Hardware scope for now:** a printed poster of the torso silhouette with NFC circles that can be moved
  around. No other hardware.
- **Site layout reference:** a commercial auscultation mannequin uses the five heart areas plus about 11 front
  lung sites (trachea, then left/right pairs from above the clavicles down the sides). Ignore its abdominal sites.

### Second reference: how auscultation is taught (Osmosis figure, shared 2026-11-30)

Also copyrighted, so not stored here. What it adds:
- **Heart:** the same five areas (aortic, pulmonic, Erb's point, tricuspid, mitral) with the intercostal landmarks.
- **Lungs:** listen through a full inspiration and expiration at each spot, and move in a **stepladder
  pattern**, comparing left and right at each level. Normal sounds change with location: bronchial over the
  trachea, bronchovesicular beside the sternum at the 1st–2nd intercostal spaces, vesicular over the rest of the lung fields.
- **Bell vs diaphragm:** the bell picks up low-pitched sounds (e.g. some murmurs), the diaphragm picks up
  higher-pitched normal and abnormal sounds.

### Third reference: auscultation pattern infographic (shared 2026-11-30)

The first v2 site layout was "not quite right"; location accuracy matters most to testers. This figure (copyrighted, not
stored here) is what positions are now matched to:
- **Lungs, anterior:** 8 points in a stepladder: (1, 2) just below each clavicle, (3, 4) mid-chest close to the sternum,
  (5, 6) lower chest, (7, 8) out at the sides by the armpits. Hold each point for 2 full breaths, and follow the pattern.
  There's no trachea or supraclavicular point.
- **Heart:** aortic, pulmonic, tricuspid, mitral/apex, plus **mitral, mid-axillary**. Listen for 2 heart cycles.
  Erb's point isn't in this figure, but it stays because the UWorld figure and testers named it.

### Fourth round of references: final site choice (2026-11-30)

The user settled the layout:
- **Heart:** the four sites in a standard rib-cage diagram (aortic, pulmonic, tricuspid, mitral) are the most important.
  Keep Erb's point, with **tricuspid just under Erb's point**, as most sources teach.
- **Lung:** use the blue nodes on the commercial mannequin (trachea, then 5 left/right pairs). This replaces the 8-point infographic layout.
- **Lobe regions:** a second commercial trainer (a vest) marks lung lobes. A lung recording may play at the nearest node
  as long as it's in the same lobe.

### Reference for F2

Testers shared a UWorld "Cardiac auscultatory locations" figure. **It is copyrighted, so it is not
stored in this repo and must not be copied into the app.** We use it only for which sites to teach
and which lesions to associate with each one, and we draw our own diagram.

| Area | Landmark (standard teaching) | Lesions associated with it in the reference |
|------|------------------------------|---------------------------------------------|
| Aortic | 2nd intercostal space, right sternal border | Systolic: aortic stenosis. Diastolic: aortic regurgitation (root dilation) |
| Pulmonic | 2nd intercostal space, left sternal border | Systolic: pulmonic stenosis, ASD |
| Left sternal border (Erb's point) | 3rd intercostal space, left sternal border | Systolic: HCM. Diastolic: pulmonic regurgitation, aortic regurgitation (valvular) |
| Tricuspid | 4th–5th intercostal space, left lower sternal border | Systolic: tricuspid regurgitation, VSD. Diastolic: tricuspid stenosis |
| Mitral (apex) | 5th intercostal space, midclavicular line | Systolic: mitral regurgitation, MVP. Diastolic: mitral stenosis |
