# Public lung sound datasets for an anterior-chest auscultation trainer (as of Nov 2026)

Quick inventory (details and sources are in the sections below; "?" means not verified this session):

| Dataset | Host / URL | License | Population | Size | Device | Location coding | Multi-site per patient? | Diagnosis labels | Event labels |
|---|---|---|---|---|---|---|---|---|---|
| ICBHI 2017 (in use) | bhichallenge.med.auth.gr | "freely available for research"; no named license found on primary source (one secondary paper says CC0) | adults + children? | 920 recs, 126 subjects, 5.5 h | several (see Gaps) | Tc, Al, Ar, Pl, Pr, Ll, Lr | Yes, for some patients | yes (COPD, URTI, LRTI, pneumonia, bronchiectasis, bronchiolitis, asthma? see Gaps) | crackles / wheezes per respiratory cycle |
| KAUH / Fraiwan 2021 | data.mendeley.com/datasets/jwyy9np4gv | CC BY 4.0 | adults? (see Gaps) | 112 patients | Littmann 3200 | P/A + U/M/L + L/R | Probably not (see Gaps) | asthma, COPD, BRON, HF, lung fibrosis, pneumonia, pleural effusion, bronchitis, normal | I, E, W, C, N |
| SPRSound | github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound | CC BY 4.0 | pediatric, 1 mo to 18 y | 2022: 1,949 train + 734 test; 2023: 871; 2024: 1,704; 2025: 1,309 test | Yunting Model II | p1 to p4 posterior/lateral; p5 to p8 added in 2024/25 | Yes (patient ID in filename) | none (record-level class only) | rhonchi, wheeze, stridor, coarse and fine crackle |
| HF_Lung_V1 | gitlab.com/techsupportHF/HF_Lung_V1 | CC BY 4.0 | adults (ER/ICU, respiratory care ward) | 9,765 x 15 s, 279 patients | Littmann 3200 + HF_Type-1 multichannel | L1 to L8 anterior/lateral (HF_Type-1 only) | Yes, simultaneous multichannel (HF_Type-1) | none | inhale, exhale, wheeze, stridor, rhonchi, crackle |
| HF_Lung_V2 | not public / on request | unclear | adults | larger than V1 | same | same | ? | none | same |
| RespiratoryDatabase@TR | data.mendeley.com/datasets/p9z4h98s6j | CC BY 4.0 | adult COPD | 12 lung + 4 heart channels per patient | 2 digital stethoscopes | anterior + posterior, upper/mid/lower + costophrenic | Yes, 12 sites per patient | COPD0 to COPD4 severity | none found |
| BRACETS | data.mendeley.com/datasets/f43c7snks5 | CC BY 4.0 | 78 adults (PT, GR) | 1,097 sounds + 795 EIT | ? | ? (single and multichannel) | likely (see Gaps) | respiratory disease classes (not listed) | ? |
| HLS-CMDS (in use) | data.mendeley.com/datasets/8972jxbpmp | CC BY 4.0 | manikin, not patients | 535 recs (50 lung) | Littmann CORE | 12 named anterior landmarks | n/a (manikin) | none | normal, wheeze, fine and coarse crackles, rhonchi, pleural rub |
| MSCAD (COVID) | zenodo.org/records/7857970 | CC BY-NC-SA 4.0, restricted access by form | adults | Part 1: 1,333 patients / 18,497 recs; Part 2: 319 patients / 4,547 recs | ? | L/R main bronchus, basal, apical | Yes (standard sites) | COVID status + chronic conditions | none described |
| SMART-Ped (2026) | Scientific Data s41597-026-08805-9 | ? | pediatric, smartphone | 1,500 recs, 209 participants | smartphone | ? | ? | ? | wheeze, crackle |

## Which datasets record several chest locations per patient and code each location?

### Takeaway
For "same patient, several anterior sites" the best real-patient sources are HF_Lung_V1's HF_Type-1 multichannel files (8 coded anterior/lateral sites, L1 to L8, recorded together), RespiratoryDatabase@TR (12 anterior and posterior channels per COPD patient), and ICBHI 2017 (Tc/A/P/L x left/right, with several sites for some patients). KAUH codes location in detail but seems to give one site per patient. SPRSound is multi-site per child but posterior and lateral only.

### Cited Findings
- ICBHI 2017: 920 audio files and 920 annotation files from 126 patients. Sites are trachea (Tc), anterior left/right (Al/Ar), posterior left/right (Pl/Pr) and lateral left/right (Ll/Lr) — [ResearchGate summary of Rocha et al.](https://www.researchgate.net/publication/321135914_A_Respiratory_Sound_Database_for_the_Development_of_Automated_Classification); 5.5 h, 6,898 annotated respiratory cycles, 126 subjects — [auditory.org announcement](https://auditory.org/postings/2018/8.html)
- KAUH / Fraiwan: 112 patients (P1 to P112). Location codes: P (posterior), A (anterior), U (upper), M (middle), L (lower), L (left), R (right). "L" is used for both lower and left, so position in the string decides which. Littmann 3200 over Bluetooth. Each recording is exported in three filter modes: Bell 20–200 Hz, Diaphragm 100–500 Hz, Extended 50–500 Hz. The filename starts with the filter code, then the patient number. "Audio Files.zip" holds the WAVs; "Stethoscope Files.zip" holds the originals — [Mendeley Data jwyy9np4gv v3](https://data.mendeley.com/datasets/jwyy9np4gv/3)
- SPRSound: 4 standard sites, left posterior (p1), left lateral (p2), right posterior (p3), right lateral (p4). The 2024 and 2025 releases add p5 to p8. Filename format is patientID_age_gender_location_recordingNo, so files from one patient can be grouped — [SPRSound GitHub](https://github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound)
- HF_Lung_V1 HF_Type-1 sites: L1 2nd ICS right MCL; L2 5th ICS right MCL; L3 4th ICS right MAL; L4 10th ICS right MAL; L5 2nd ICS left MCL; L6 5th ICS left MCL; L7 4th ICS left MAL; L8 10th ICS left MCL. Filenames are `trunc_yyyy-mm-dd-HH-MM-ss-LX_N`. Littmann files (`steth_...`) have no location, and the README says not to infer one. Dates are randomly shifted — [HF_Lung_V1 README](https://gitlab.com/techsupportHF/HF_Lung_V1/-/raw/master/README.md)
- RespiratoryDatabase@TR: 12 lung channels per patient covering upper, middle and lower zones plus the costophrenic angle, front and back, recorded with two digital stethoscopes at Antakya State Hospital. Also 4 heart channels (aortic, pulmonary, tricuspid, mitral) — [Altan et al., arXiv 2101.10946](https://export.arxiv.org/abs/2101.10946); the Mendeley page says "12-channel lung sounds for each patient", each at least 17 s — [Mendeley p9z4h98s6j v2](https://data.mendeley.com/datasets/p9z4h98s6j/2)
- HLS-CMDS: 12 manikin landmarks. Lung sounds at Right/Left Upper Anterior, Right/Left Mid Anterior and Right/Left Lower Anterior; heart sounds at the sternal borders, apex and costal margins. Location is recorded in the CSV metadata. Recordings are 15 s — [Mendeley 8972jxbpmp v3](https://data.mendeley.com/datasets/8972jxbpmp/3)
- MSCAD: pulmonary sites are left and right main bronchus, basal segment and apical segment of the upper lobe; cardiac sites are the four valve areas — [Zenodo 7857970](https://zenodo.org/records/7857970)
- BRACETS: 1,097 respiratory sounds (single and multichannel) plus 795 EIT recordings from 78 adults in Portugal and Greece. The Mendeley page does not describe location coding — [Mendeley f43c7snks5](https://data.mendeley.com/datasets/f43c7snks5/1); paper: Pessoa et al., CMPB 2023, doi:10.1016/j.cmpb.2023.107720 — [PDF](https://eden.dei.uc.pt/~ruipedro/publications/Journals/CMPB_2023_Pessoa.pdf)
- A non-public study recorded 6–10 sites per patient with a Littmann stethoscope in 172 COVID-19 cases at Tongji Hospital. No public release was found — [search summary, PMC7893566](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7893566/)

### Inferences
- Mapping to the 11-site poster:
  - HF_Lung L1/L5 (2nd ICS MCL) fit "below clavicle".
  - L2/L6 (5th ICS MCL) fit "mid-chest".
  - L3/L7 and L4/L8 (MAL) fit "lower lateral".
  - Nothing covers the trachea or supraclavicular sites.
  - HF_Lung has no diagnosis labels, so it cannot drive pathology cases directly. It can still give same-patient files with event labels, such as crackles at L4 but not at L1.
- ICBHI is the only multi-site set that also has a diagnosis and a trachea site. Its location codes are coarse (one "anterior" per side), so placing a file on upper vs mid anterior needs extra metadata. The ICBHI paper may give finer positions; not checked.
- RespiratoryDatabase@TR is probably the closest real-patient match to "one patient, many anterior and posterior sites", but only for COPD. The exact channel-to-site map has to come from the 2017 NES paper (doi:10.28978/nesciences.349282).
- SPRSound is the best pediatric multi-site source, but it is posterior and lateral, so keep it for the later back-of-chest phase.

### Gaps
- KAUH: it is unverified whether each patient has more than one chest site. My understanding, not confirmed this session, is that each patient has one site exported in three filter modes, which would rule it out for multi-site cases. Check by listing the filenames per patient.
- The RespiratoryDatabase@TR channel-to-site mapping (L1–L6 R/L or similar) was not confirmed. The Mendeley file list was empty in the captured page.
- BRACETS location coding, device and sample rate were not found. Check the GitHub repo and the CMPB paper.
- How many ICBHI patients have recordings at several sites was not quantified.
- The SPRSound p5–p8 site definitions were not found.
- SMART-Ped site details are unknown; the Nature page redirected to a login.

## Which label by diagnosis and which label sound events?

### Takeaway
Diagnosis labels: KAUH (the widest disease mix, including pneumonia, pleural effusion, HF, fibrosis, bronchiectasis), ICBHI, RespiratoryDatabase@TR (COPD severity only), MSCAD (COVID and chronic conditions), BRACETS. Event labels: SPRSound (including stridor and fine vs coarse crackle), HF_Lung (wheeze, stridor, rhonchi, crackle with timestamps), HLS-CMDS (simulated, including pleural rub), ICBHI (crackle/wheeze per cycle), KAUH (W/C/N). No real-patient dataset found labels bronchial breathing, pleural rub or pneumothorax.

### Cited Findings
- KAUH sound codes: I (inspiratory), E (expiratory), W (wheezes), C (crackles), N (normal). Diagnoses include asthma, COPD, bronchiectasis (BRON), heart failure, lung fibrosis "etc." — [Mendeley jwyy9np4gv](https://data.mendeley.com/datasets/jwyy9np4gv/3); the Data in Brief paper lists seven conditions (asthma, heart failure, pneumonia, bronchitis, pleural effusion, lung fibrosis, COPD) plus normal — [ScienceDirect S2352340921001979](https://www.sciencedirect.com/science/article/pii/S2352340921001979) (via search snippet; the page itself returned 403)
- SPRSound record labels: Normal, CAS, DAS, CAS & DAS, Poor Quality. Event labels: Normal, Rhonchi, Wheeze, Stridor, Coarse Crackle, Fine Crackle, Wheeze+Crackle, with start and end in ms — [SPRSound GitHub](https://github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound)
- HF_Lung_V1 label counts: inhalation 34,095; exhalation 18,349; CAS 13,883 (wheeze 8,457, stridor 686, rhonchi 4,740); DAS 15,606 (all crackles). Each file has a single annotator — [HF_Lung_V1 README](https://gitlab.com/techsupportHF/HF_Lung_V1/-/raw/master/README.md)
- RespiratoryDatabase@TR uses five COPD severity classes (COPD0–COPD4), assigned by two pulmonologists from chest X-ray, PFT and auscultation — [Mendeley p9z4h98s6j](https://data.mendeley.com/datasets/p9z4h98s6j/2)
- HLS-CMDS lung categories: Normal, Wheezing, Fine Crackles, Coarse Crackles, Rhonchi, Pleural Rub. Mixed heart+lung recordings come with their source tracks — [Mendeley 8972jxbpmp](https://data.mendeley.com/datasets/8972jxbpmp/3)
- MSCAD conditions: COVID-19 confirmed, high-risk, healthy; Part 1 chronic conditions are hypertension 739, HF 213, COPD 185, MI 123, asthma 73, emphysema 33 — [Zenodo 7857970](https://zenodo.org/records/7857970)
- SMART-Ped: 1,500 smartphone recordings from 209 children, collected Sep 2020 – Jun 2025. At least two annotators rated quality and wheezes and crackles — [Scientific Data, SMART-Ped](https://www.nature.com/articles/s41597-026-08805-9) (via search snippet)
- BRACETS supports six disease-classification tasks; the page does not list the diagnoses — [Mendeley f43c7snks5](https://data.mendeley.com/datasets/f43c7snks5/1)
- ICBHI annotations mark crackles and wheezes per respiratory cycle (6,898 cycles) — [auditory.org](https://auditory.org/postings/2018/8.html)

### Inferences
- For case mode, KAUH is the only open, freely licensed real-patient set with pleural effusion and pneumonia diagnoses plus anterior/posterior zone codes. Each file shows "diagnosis X heard at zone Y", but a true multi-site case probably cannot be built from one KAUH patient (see Gap above).
- Bronchial breath sounds over consolidation, diminished sounds over effusion, pleural rub and pneumothorax are not event-labeled in any real-patient set found. HLS-CMDS (manikin) is the only source of a labeled pleural rub.
- Stridor and the fine vs coarse crackle distinction come from SPRSound (pediatric) and HF_Lung (stridor only).

### Gaps
- Exact ICBHI diagnosis list and counts were not verified this session. From memory: COPD, URTI, LRTI, bronchiectasis, pneumonia, bronchiolitis, asthma, healthy. Verify from Rocha et al. 2019, Physiol. Meas.
- Per-diagnosis patient counts for KAUH were not retrieved, and the age range was not confirmed.
- No dataset labeling ILD vs fibrosis subtypes, pneumothorax or bronchial breathing was found. Absence is not confirmed exhaustively.

## License terms: can clips be redistributed inside a free educational web app?

### Takeaway
CC BY 4.0 sets allow redistribution, including modification and commercial use, with attribution: KAUH, SPRSound, HF_Lung_V1, RespiratoryDatabase@TR, BRACETS, HLS-CMDS. ICBHI is "freely available for research" with no license named on the primary page, so redistributing its clips in an app is uncertain. MSCAD is CC BY-NC-SA with gated access, so it would need permission and share-alike. HF_Lung_V2 is not openly licensed.

### Cited Findings
- KAUH: CC BY 4.0 — [Mendeley](https://data.mendeley.com/datasets/jwyy9np4gv/3)
- SPRSound: CC-BY-4.0 — [GitHub](https://github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound)
- HF_Lung_V1: CC BY 4.0, held by Heroic-Faith Medical Science Co. Ltd.; the TSECC source data is also CC BY 4.0 — [README](https://gitlab.com/techsupportHF/HF_Lung_V1/-/raw/master/README.md)
- HF_Lung_V2: "not open to the public" per the 2021 preprint — [arXiv 2102.04062](https://arxiv.org/pdf/2102.04062); a 2026 paper says it is "available upon request" (conflicting) — [RA-QA arXiv 2602.18452](https://arxiv.org/pdf/2602.18452)
- RespiratoryDatabase@TR: CC BY 4.0 — [Mendeley](https://data.mendeley.com/datasets/p9z4h98s6j/2)
- BRACETS: CC BY 4.0 — [Mendeley](https://data.mendeley.com/datasets/f43c7snks5/1)
- HLS-CMDS: CC BY 4.0 — [Mendeley](https://data.mendeley.com/datasets/8972jxbpmp/3)
- MSCAD: CC BY-NC-SA 4.0; files restricted, non-commercial only, requested through a Google Form — [Zenodo](https://zenodo.org/records/7857970)
- ICBHI: the challenge site says the database "is made freely available for research" and asks users to cite Rocha et al. 2019 — [ICBHI challenge page](https://bhichallenge.med.auth.gr/ICBHI_2017_Challenge) (via search snippet; the site's TLS certificate had expired when fetched). A 2026 paper says ICBHI is used under CC0 — [Resp-Agent arXiv 2602.15909](https://arxiv.org/pdf/2602.15909) (secondary, unverified)

### Inferences
- For a free educational app, the CC BY 4.0 sets are clearly usable. The app needs an attributions page that names the authors and dataset DOI, gives the license link, and notes any edits such as trimming or loudness normalization.
- ICBHI is already in use, so its terms need confirming. Email icbhi_challenge@med.auth.gr or find a named license on the download page before treating it as redistributable.

### Gaps
- No named license was confirmed for ICBHI from a primary source.
- SMART-Ped's license and repository were not retrieved (login redirect).
- Patient-consent restrictions beyond the license text (for example, clinical data use terms) were not checked for any dataset.

## Dataset-level technical details (size, sample rate, device, population)

### Takeaway
Littmann 3200 is the most common device (KAUH, HF_Lung, RespiratoryDatabase@TR per secondary sources). Sample rates were mostly not stated on the landing pages fetched and must be read from the WAV headers.

### Cited Findings
- HF_Lung_V1: 261 TSECC patients plus 18 respiratory-care residents in Northern Taiwan (Aug 2018 – Oct 2019); 9,765 x 15 s files; train/test split — [README](https://gitlab.com/techsupportHF/HF_Lung_V1/-/raw/master/README.md)
- SPRSound: Shanghai Children's Medical Center; Yunting Model II; ages 1 month to 18 years — [GitHub](https://github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound)
- HLS-CMDS: Littmann CORE through Eko software, 15 s WAVs; diaphragm mode for lung sounds; 50 lung, 50 heart and 145 mixed recordings (plus 290 source tracks) — [Mendeley](https://data.mendeley.com/datasets/8972jxbpmp/3)
- MSCAD: WAV audio plus vitals as CSV and HL7 FHIR — [Zenodo](https://zenodo.org/records/7857970)
- A 2024 survey (AuscultaBase) lists HF_Lung as CC-BY-4.0 and summarizes many body-sound datasets; useful for cross-checking — [arXiv 2411.07547](https://arxiv.org/pdf/2411.07547)
- A 2026 scoping review of public respiratory sound datasets exists — [Technologies 14(8):486](https://doi.org/10.3390/technologies14080486) (not read)

### Inferences
- Datasets were not checked against each other on loudness or sample rate. The project already normalizes loudness, so resampling to a common rate (e.g. 4 or 8 kHz content, served at 44.1/48 kHz) is a reasonable pipeline step.

### Gaps
- These figures were not verified on primary pages this session; they come from memory and need checking against the files: ICBHI sample rates 4–44.1 kHz with devices AKG C417L, Littmann Classic II SE, Littmann 3200, Meditron; KAUH 4 kHz; SPRSound 8 kHz; HF_Lung 4 kHz.
- Not covered or not found: a "BUET" lung sound dataset (no evidence found in this session's searches); Coswara and similar COVID cough/breath sets (no chest-location labels, so out of scope per brief); R.A.L.E. and other commercial teaching libraries (not open-licensed); the Kaggle "Asthma vs Healthy" set (seen in results, details not checked: https://www.kaggle.com/datasets/yashanathaniel/asthma-respiratory-dataset).
- The research hit its tool-call budget. The 2026 scoping review above is the best next source for any 2025–2026 datasets missed here.
