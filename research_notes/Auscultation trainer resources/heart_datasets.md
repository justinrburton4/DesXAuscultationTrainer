# Public Heart Sound (PCG) Datasets for an Auscultation Trainer

Research date: 2026-11-30. About 19 tool calls. Licenses are reported only where a source states one; anything unconfirmed is marked **UNVERIFIED**.

## Inventory table (summary)

| Dataset | URL | License (as stated) | Size | Fs | Device | Population | Labels | Sites | Multi-site same patient? |
|---|---|---|---|---|---|---|---|---|---|
| CirCor DigiScope 2022 (v1.0.3) | https://physionet.org/content/circor-heart-sound/1.0.3/ | ODC-By 1.0 (open access) | 5,272 recs / 1,568 subjects, 558.9 MB | 4000 Hz (per example header) | Not named on page | Pediatric 0–21 y, NE Brazil | Murmur present/absent/unknown, rich murmur descriptors, Normal/Abnormal outcome; no specific diagnoses | AV, PV, TV, MV, Phc (labeled in filename) | **Yes**, labeled |
| BUET Multi-disease (BMD-HS) | https://github.com/mHealthBuet/BMD-HS-Dataset (link conflicts, see below) | **UNVERIFIED** (paper is CC BY-NC-SA 4.0; dataset license not confirmed) | 864 recs / 108 subjects | 4 kHz | Littmann 3200 | Adults (mostly), Bangladesh | **Diagnosis**: AS, AR, MR, MS, multi-valve, normal; echo-confirmed | Mitral, tricuspid, pulmonic, aortic; sitting + supine | **Yes**: 8 recs per subject (4 sites x 2 postures), site in filename |
| HLS-CMDS | https://data.mendeley.com/datasets/8972jxbpmp/3 ; https://archive.ics.uci.edu/dataset/1202 | CC BY 4.0 (per UCI) | v2/v3: 50 heart, 50 lung, 145 mixed | 22,050 Hz | Littmann CORE Digital | **Manikin** (not patients) | Sound type (normal/abnormal heart sound types) | Apex, RUSB, LUSB, LLSB, RC, LC | Manikin sites, coded |
| PhysioNet/CinC 2016 | https://physionet.org/content/challenge-2016/1.0.0/ | ODC-By 1.0 | ~3,126 training recs, ~1.1 GB | 2000 Hz (resampled) | Mixed (multiple source DBs) | Children + adults | Normal / abnormal / unsure; signal quality | Up to 9 locations; sites not systematically labeled | 1–6 recs per subject; site labels not given |
| Yaseen et al. 2018 | https://github.com/yaseen21khan/Classification-of-Heart-Sound-Signal-Using-Multiple-Features- | **None stated** (no LICENSE in repo) | 1,000 clips (200 per class), ~3 s each | 8 kHz (per secondary papers) | Unknown; reportedly compiled from textbooks/websites | Unknown | **Diagnosis**: N, AS, MR, MS, MVP | Not stated | No |
| PASCAL 2011 | Original challenge site (not fetched); mirror https://mldata-static.ml.tu-berlin.de/repository/data/viewslug/record-of-heart-sound/2.html | Mirror says CC0 — **UNVERIFIED** against original | A: 176 recs; B: 656 recs | (not verified) | A: iStethoscope Pro iPhone app; B: DigiScope | B: Portuguese hospital (RHP) | A: normal/murmur/extra sound/artifact; B: normal/murmur/extrasystole | Not labeled | No |
| ZCHSound | http://zchsound.ncrcch.org.cn/ (TLS certificate error when fetched) | **UNVERIFIED** | 1,259 participants (clean + noisy subsets); ~566 CHD cases (secondary source) | Not verified | Electronic stethoscopes | **Pediatric**, Zhejiang Univ. Children's Hospital, 2020–22 | Congenital heart disease (specific types not verified) | Not verified | Not verified |
| EPHNOGRAM | https://physionet.org/content/ephnogram/ | ODC-By 1.0 (per AWS registry) | 68–69 simultaneous ECG+PCG recs | Likely 8 kHz (inferred, not confirmed) | Single PCG stethoscope | Healthy adults during exercise | Not pathology | Single site | No |
| Michigan Heart Sound & Murmur Library | https://deepblue.lib.umich.edu/items/d9d03331-12f5-414e-9c19-3c5985bedb49 | **UNVERIFIED** (Deep Blue returned 403) | 24.6 MB zip of MP3s | — | — | Educational teaching recordings | Named conditions (teaching library) | Teaching positions (not verified) | Not verified |
| UK NHS multi-centre VHD (2026 paper) | https://pmc.ncbi.nlm.nih.gov/articles/PMC12890582/ | **Not public** (on request, ethics restrictions) | 6,479 recs / 1,767 patients | — | Littmann 3200 / Eko DUO | Adults | Echo-graded valve lesions (AS, MR, AR, MS, PS/PR, TS/TR) | AV, PV, TV, MV | Yes, but NOT obtainable |
| Zenodo HFrEF ECG+PCG | https://zenodo.org/records/16934966 | Not checked | 2,480 ECG+PCG pairs / 620 subjects | Not checked | Not checked | Adults (presumed) | HFrEF vs not (reference standard unverified) | Multi-channel (details unverified) | Possibly (unverified) |

## Which datasets have multiple auscultation sites per patient, and do they label which site is which?

### Takeaway
Only two openly obtainable datasets of real patients have labeled multi-site recordings from the same person: CirCor (pediatric, four labeled valve areas plus "other", with per-patient murmur location fields) and BMD-HS (adult, four valve areas in two postures, echo-confirmed valve diagnoses). BMD-HS is the best fit for an adult "find the lesion" case mode, if its license allows redistribution. No dataset found labels Erb's point as a distinct site.

### Cited Findings
- CirCor: 5,272 recordings from 1,568 subjects aged 0–21 (mean 6.1), collected in Northeast Brazil in 2014 and 2015 campaigns — [PhysioNet CirCor 1.0.3](https://physionet.org/content/circor-heart-sound/1.0.3/)
- CirCor site codes are AV, PV, TV, MV, Phc (any other location), encoded in filenames `ABCDE_XY.wav`, with repeat recordings as `ABCDE_XY_n` — [PhysioNet CirCor 1.0.3](https://physionet.org/content/circor-heart-sound/1.0.3/)
- CirCor covers the four main auscultation locations for its 1,568 patients — [CirCor paper, arXiv](https://arxiv.org/pdf/2108.00813v1)
- BMD-HS: 864 recordings from 108 subjects; each subject has eight 20-s recordings: four sites (mitral, tricuspid, pulmonic, aortic) recorded both sitting and supine — [BMD-HS arXiv 2409.00724](https://arxiv.org/html/2409.00724v1)
- BMD-HS filenames encode disease type, patient ID, posture and auscultation site (exact pattern not given in paper) — [BMD-HS arXiv](https://arxiv.org/html/2409.00724v1)
- HLS-CMDS heart sounds were recorded on a manikin at Apex, RUSB, LUSB, LLSB, RC, LC (lung: RUA, RMA, RLA, LUA, LMA, LLA) — [UCI listing](https://archive.ics.uci.edu/dataset/1202)
- PhysioNet 2016: each subject contributed 1–6 recordings; recordings could come from any of nine locations, but per-recording site labels are not described — [PhysioNet Challenge 2016](https://physionet.org/content/challenge-2016/1.0.0/)
- UK NHS 2026 study: 99% of 1,767 patients had aortic, tricuspid and mitral recordings with echo-graded lesions, but data are "not publicly available due to clinical ethics requirements" — [PMC12890582](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890582/)

### Inferences
- For case mode: CirCor gives pediatric multi-site sets where the "Most audible location" field defines the correct answer. BMD-HS gives adult valve-disease sets (AS, AR, MR, MS) at four sites, which matches the poster's aortic/pulmonic/tricuspid/mitral sticker sites. Erb's point would need a stand-in, either CirCor "Phc" (an unspecified location, so not reliable) or a manikin clip from HLS-CMDS (LLSB/LUSB are nearby but not Erb's).
- BMD-HS's two postures could support a "reposition the patient" teaching extension.

### Gaps
- BMD-HS repository URL conflict: the paper text says `github.com/mHealthBuet/BMD-HS-Dataset` (fetch returned 404), the hyperlink points to `github.com/sani002/HS-Dataset`, and PyHealth docs cite `github.com/sani002/BMD-HS-Dataset` — [arXiv](https://arxiv.org/html/2409.00724v1); [PyHealth docs](https://pyhealth.readthedocs.io/en/latest/api/datasets/pyhealth.datasets.BMDHSDataset.html). Exact filename pattern and dataset LICENSE file not confirmed.
- ZCHSound recording sites not verified (site unreachable due to TLS certificate mismatch).
- Not researched in this pass: Shenzhen HSS (ComParE 2018), SUFHSDB, HeartWave ([ResearchGate](https://www.researchgate.net/publication/374830422_HeartWave_A_Multiclass_Dataset_of_Heart_Sounds_for_Cardiovascular_Diseases_Detection)). Their sites and licenses are unknown.

## Which datasets label by diagnosis rather than only normal/abnormal?

### Takeaway
Diagnosis labels are rare. BMD-HS (AS, AR, MR, MS, multi-valve; echo-confirmed) and Yaseen 2018 (AS, MR, MS, MVP, normal) are the main open sets. ZCHSound covers pediatric congenital disease. CirCor, PhysioNet 2016 and PASCAL give only murmur or normal/abnormal labels. No open dataset found labels HCM, pericarditis, ASD/VSD in adults, or HF with S3 specifically. HLS-CMDS (manikin) may fill some of these as simulated sounds.

### Cited Findings
- BMD-HS subject counts: AS 8, AR 7, MR 11, MS 11, multi-disease 50, normal 21; echo-verified, with echo report in each annotation file — [BMD-HS arXiv](https://arxiv.org/html/2409.00724v1)
- Yaseen repo: 5 classes AS, MR, MS, MVP, N; 1,000 files, 200 per class — [GitHub](https://github.com/yaseen21khan/Classification-of-Heart-Sound-Signal-Using-Multiple-Features-)
- Secondary papers describe the Yaseen clips as about 3 s each, downsampled to 8 kHz mono, and sourced from medical textbooks and online websites — search results citing [arXiv 2309.07466](https://arxiv.org/pdf/2309.07466) and [arXiv 2301.09362](https://arxiv.org/pdf/2301.09362) (which paper made which claim was not confirmed)
- CirCor Outcome is Normal/Abnormal from cardiologist assessment (history, exam, echo); no specific disease diagnoses are listed — [PhysioNet CirCor](https://physionet.org/content/circor-heart-sound/1.0.3/)
- PhysioNet 2016 labels are normal/abnormal/unsure; abnormal patients include MVP, MR, AS, valvular surgery and CAD, but not labeled per case — [PhysioNet 2016](https://physionet.org/content/challenge-2016/1.0.0/)
- PASCAL A: normal, murmur, extra heart sound, artifact; B: normal, murmur, extrasystole — [SciTePress](https://www.scitepress.org/Papers/2013/42344/)
- ZCHSound: 1,259 pediatric participants from Zhejiang University Children's Hospital (2020–2022), clean and noisy subsets, published in IEEE TBME 2024 — [oa.mg record](https://oa.mg/work/10.1109/tbme.2023.3348800); ~566 CHD cases per a secondary source (not verified)
- Zenodo 16934966: 2,480 ECG+PCG pairs from 620 subjects aimed at HFrEF detection — [Zenodo](https://zenodo.org/records/16934966)
- Zenodo 17489962 has valvular disease patients with echo parameters, but contains ECG/SCG/GCG and no PCG audio — [Zenodo](https://zenodo.org/records/17489962)

### Inferences
- Yaseen clips are short (~3 s), single-site, and reportedly drawn from textbooks/websites. That raises copyright concerns on top of the missing license, so they are risky to redistribute even with attribution.
- BMD-HS classes are small (7–11 subjects per single lesion), but each subject has four sites, which is enough to build a handful of AS/AR/MR/MS cases.

### Gaps
- ZCHSound diagnosis breakdown (ASD/VSD/PDA etc.) not verified.
- Michigan library condition list not retrieved (Deep Blue 403).
- No open dataset found for HCM, pericardial rub or S3/heart failure with real patient multi-site audio.

## License terms: can clips be redistributed in a free educational web app?

### Takeaway
Clear yes with attribution: CirCor, PhysioNet 2016 and EPHNOGRAM (all ODC-By 1.0, open access, not credentialed), plus HLS-CMDS (CC BY 4.0 per UCI). Unclear, needs checking or permission: BMD-HS, ZCHSound, Michigan, PASCAL (CC0 only on a mirror). No license, so avoid without permission: Yaseen. Not available: UK NHS dataset.

### Cited Findings
- CirCor: Open Data Commons Attribution License v1.0, open access; cite the dataset DOI 10.13026/tshs-mw03, PhysioNet and Oliveira et al. (IEEE JBHI) — [PhysioNet CirCor](https://physionet.org/content/circor-heart-sound/1.0.3/)
- PhysioNet 2016: ODC-By 1.0 — [PhysioNet 2016](https://physionet.org/content/challenge-2016/1.0.0/)
- EPHNOGRAM: ODC-By 1.0 — [AWS Open Data registry](https://registry.opendata.aws/ephnogram/)
- HLS-CMDS: CC BY 4.0; cite Torabi, Shirani, Reilly, IEEE Data Descriptions 2025, doi:10.1109/IEEEDATA.2025.3566012 — [UCI](https://archive.ics.uci.edu/dataset/1202); Mendeley page license field not confirmed — [Mendeley](https://data.mendeley.com/datasets/8972jxbpmp/3)
- BMD-HS paper is CC BY-NC-SA 4.0; the dataset's own license not confirmed — [arXiv](https://arxiv.org/html/2409.00724v1)
- PASCAL: TU Berlin mirror lists CC0; no license found on the original site — [mldata mirror](https://mldata-static.ml.tu-berlin.de/repository/data/viewslug/record-of-heart-sound/2.html)
- Yaseen repo shows no license file or statement — [GitHub](https://github.com/yaseen21khan/Classification-of-Heart-Sound-Signal-Using-Multiple-Features-)
- Michigan library: a library guide says files can be listened to online or downloaded as an MP3 zip, which is not a license statement — [FSU guide](https://guides.library.med.fsu.edu/sounds); Deep Blue record lists authors Judge R. and Mangrulkar R., first published via Open.Michigan 2015 — [Deep Blue](https://deepblue.lib.umich.edu/items/d9d03331-12f5-414e-9c19-3c5985bedb49)
- UK NHS VHD data: available on request for research only; no data license — [PMC12890582](https://pmc.ncbi.nlm.nih.gov/articles/PMC12890582/)

### Inferences
- ODC-By and CC BY both allow redistribution, including trimmed and normalized clips, as long as there is attribution, so an app credits page is enough. If BMD-HS turns out to be CC BY-NC-SA, a free non-commercial app can use it, but derived clips must be shared under the same license.
- Open.Michigan materials were often CC BY, but this was **not confirmed** for this library. Don't assume it.

### Gaps
- Dataset LICENSE files for BMD-HS (both GitHub URLs), ZCHSound terms of use, Michigan rights statement, and the original PASCAL terms were not retrieved.

## Coverage notes (CirCor site-finding fields, sample rates, devices)

### Takeaway
CirCor carries the richest per-patient site metadata: "Murmur locations" (all sites where audible), "Most audible location" (a single site), plus systolic and diastolic timing, shape, Levine grade, pitch and quality, and S1/S2 segmentation. These can drive case answers and feedback text directly.

### Cited Findings
- CirCor fields: Murmur (Present/Absent/Unknown; 119 Unknown); Murmur locations (PV/TV/AV/MV/Phc joined by "+"); Most audible location; Systolic timing (Early/Mid/Late/Holosystolic); shape (Crescendo/Decrescendo/Diamond/Plateau); grading I–III/VI (III includes higher); pitch Low/Medium/High; quality Blowing/Harsh/Musical; Diastolic timing (Early/Mid/Holodiastolic), shape (Decrescendo/Plateau), grading I–III/IV, pitch, quality (Blowing/Harsh); also Age group, Sex, Height, Weight, Pregnancy, Campaign — [PhysioNet CirCor](https://physionet.org/content/circor-heart-sound/1.0.3/)
- CirCor .tsv segmentation: 1=S1, 2=systole, 3=S2, 4=diastole, 0=unannotated; produced by automated voting plus manual review — [PhysioNet CirCor](https://physionet.org/content/circor-heart-sound/1.0.3/)
- CirCor recordings run 4.8–80.4 s (mean 22.9 s); only 60% (training) is public — [PhysioNet CirCor](https://physionet.org/content/circor-heart-sound/1.0.3/)
- Devices: BMD-HS used Littmann 3200 at 4 kHz (diaphragm mode) — [arXiv](https://arxiv.org/html/2409.00724v1); HLS-CMDS used Littmann CORE at 22,050 Hz, 15-s clips — [UCI](https://archive.ics.uci.edu/dataset/1202); PhysioNet 2016 resampled to 2 kHz — [PhysioNet 2016](https://physionet.org/content/challenge-2016/1.0.0/)

### Inferences
- A CirCor case could be built by filtering for Murmur=Present with all four site files present, using "Most audible location" as the answer key and "Murmur locations" for partial credit. Grade, pitch and quality support descriptive feedback, though not a diagnosis.
- PhysioNet 2016's 2 kHz rate cuts off content above 1 kHz, which can make it sound duller than the 4 kHz sets.

### Gaps
- The CirCor stethoscope model isn't named on the PhysioNet page. Other sources call it a Littmann 3200, but that wasn't verified here.
- EPHNOGRAM sample rate inferred as 8 kHz from a 4 kHz Nyquist mention, not confirmed — [AWS registry](https://registry.opendata.aws/ephnogram/)
- Kaggle: no Kaggle listing was confirmed. Kaggle "heart murmur" and "heartbeat sounds" uploads appear to repackage Yaseen or PASCAL data and inherit those uncertain terms (inference, not verified).
