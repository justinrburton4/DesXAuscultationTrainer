# Resources

A shortlist from the 2026-11-30 deep research. The full report, with sources and the starter findings matrix, is in
[reports/Auscultation trainer resources.md](../reports/Auscultation%20trainer%20resources.md). The raw notes are in
`research_notes/Auscultation trainer resources/`.

> **Permission (confirmed by the project lead, 2026-11-30):** we have permission to use every clip we have
> access to. The License column below is kept for attribution: the attributions page should still credit each
> source with its authors, DOI and license, and note any trimming, normalization or resampling.

## Recordings with several sites from the same patient (case mode)

| Source | What | Sites | License | Status |
|--------|------|-------|---------|--------|
| [CirCor 1.0.3](https://physionet.org/content/circor-heart-sound/1.0.3/) | Children's murmurs, no diagnoses. "Most audible location" can be the answer key. | AV, PV, TV, MV | ODC-By 1.0 | In use. Build case sets from it. |
| [BMD-HS](https://arxiv.org/html/2409.00724v1) | Adults with echo-confirmed AS, AR, MR, MS | 4 valve areas, sitting and supine | Permission confirmed | Find the right repository and download it. |
| [HF_Lung_V1](https://gitlab.com/techsupportHF/HF_Lung_V1) | Crackle, wheeze, rhonchi and stridor events, no diagnoses | 8 front and side channels (2nd/5th ICS on the midclavicular line, midaxillary line) | CC BY 4.0 | Download. |
| [RespiratoryDatabase@TR](https://data.mendeley.com/datasets/p9z4h98s6j/2) | COPD, severity 0–4 | 12 lung channels, front and back | CC BY 4.0 | Download. Need the channel-to-site map. |
| [ICBHI 2017](https://bhichallenge.med.auth.gr/ICBHI_2017_Challenge) | Diagnoses; crackles and wheezes | Trachea, one front, one back and one side site per side | Permission confirmed | In use. |

### Downloaded and checked (2026-11-30)

All three are in `New data/` (git-ignored), next to CirCor and ICBHI. All are 4 kHz mono WAV, the same rate the app already uses.

| Dataset | What's actually there | Watch out for |
|---------|-----------------------|---------------|
| **BMD-HS** (`New data/BMD-HS/repo`) | 109 adults × 8 recordings of 20 s each (aortic, pulmonic, tricuspid, mitral; sitting and supine). Diagnosis is in the filename: AS 8 patients, AR 7, MR 11, MS 11, normal 21, multi-valve 51. One patient has MVP. Metadata gives age band, sex, smoking. | The public license is CC BY-NC-ND 4.0 (no derivatives), but **we have permission directly from the authors** (confirmed 2026-11-30), so trimmed and normalized clips are fine. Credit the BMD-HS paper (doi:10.1016/j.cmpbup.2026.100237). |
| **HF_Lung_V1** (`New data/HF_Lung_V1/extracted`) | 5,261 multichannel 15 s windows from 76 sessions. Only **6 sites are actually used**: L1/L5 = 2nd ICS midclavicular, L2/L6 = 5th ICS midclavicular, L4/L8 = 10th ICS midaxillary (L3/L7 never appear). 512 windows have all 6 sites recorded at once. Windows where a finding shows at only 1–2 of 6 sites: crackles 86 (26 sessions), wheeze 95 (34 sessions), rhonchi 24 (7 sessions). | No diagnoses. One annotator per file, so "only at 1–2 sites" may be labeling noise rather than true localization. Pick candidates by listening. |
| **RespiratoryDatabase@TR** (`New data/RespiratoryDatabase_TR/extracted`) | 42 patients × 12 lung channels (L1–L6, R1–R6), 30 s each. `Labels.xlsx` gives COPD0–COPD4. | **Channel map** (Altan et al. 2017, [arXiv 2101.10946](https://arxiv.org/abs/2101.10946)): L1/R1 posterior upper, L2/R2 posterior middle, L3/R3 posterior lower, L5/R5 posterior costophrenic angle, L6/R6 **anterior lower**. **L4/R4 isn't defined in the text** and is probably the other anterior site, shown only in the paper's Figure 3a. So it's mostly **back-of-chest** data, with only 1–2 front sites: low value for the front-first v2, useful for the later back poster. Left and right were recorded at the same time. Subjects **coughed in the first ~5 s** to sync the two stethoscopes, so trim that off. No heart channels in this release. |

## Recordings from one site (free explore)

| Source | What | License | Note |
|--------|------|---------|------|
| [KAUH](https://data.mendeley.com/datasets/jwyy9np4gv/3) | Pneumonia, effusion, heart failure, fibrosis, asthma, COPD and more | CC BY 4.0 | Probably one site per patient; check. |
| [HLS-CMDS](https://archive.ics.uci.edu/dataset/1202) | Recorded on a manikin; the only labeled pleural rub | CC BY 4.0 | In use. |
| [PhysioNet 2016](https://physionet.org/content/challenge-2016/1.0.0/), [EPHNOGRAM](https://registry.opendata.aws/ephnogram/) | Normal and abnormal hearts | ODC-By 1.0 | Fillers only. |
| [Michigan Heart Sound & Murmur Library](https://deepblue.lib.umich.edu/items/d9d03331-12f5-414e-9c19-3c5985bedb49) | Standard teaching clips | Permission confirmed | Get access to the files. |
| Yaseen 2018 | AS, MR, MS, MVP | None | **Avoid.** No license, and the clips reportedly came from textbooks. |

## Gaps (no real recordings from one patient at several sites)

Erb's point; HCM; pericardial rub; S3 in heart failure; bronchial breathing over consolidation; reduced breath
sounds over effusion or pneumothorax; pleural rub from a real patient.

## Clinical references

- Merck Manual Professional (cardiac and pulmonary evaluation): free to read, copyrighted. This is the main source for the starter matrix.
- Sarkar et al. 2015, *Annals of Thoracic Medicine*: CC BY-NC-SA 3.0, lung auscultation.
- Frank & Jacobe, AAFP 2011: murmurs in children.
- StatPearls and Clinical Methods (NCBI Bookshelf): recommended, but not read directly (blocked by a bot check).
- Kyoto Kagaku LSAT: its per-case maps of which sites sound abnormal are a useful model (product, not open).

## Vignettes

Write our own. Use MedEdPORTAL's "Listen Before You Auscultate" (history first) as the structure. Reuse only CC BY
material (Open RN Nursing Skills, MedEdPORTAL items marked CC BY). Treat Geeky Medics and OSCEstop as copyrighted.

## Prior art

Cardionics/3B **SimScope** is an RFID stethoscope that plays an assigned clip at tagged body sites. No peer-reviewed
NFC poster trainer was found, and no study has measured localization skill. A small evaluation of our own could be publishable.
