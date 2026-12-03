# Clinical vignettes (draft for clinician review)

Generated from [`v2/vignettes.json`](../v2/vignettes.json) by `python build_v2.py --docs`. Edit the JSON, not this file.

Clinical vignettes (docs/ROADMAP.md R6). DRAFT for clinician review. Each vignette is tied to one real recorded patient ('patient', a clip patient id in clips.json) whose sex, age band and diagnosis match the story; build_v2.py checks that. The story itself (complaint, history, exam, vitals) is fictional and written to fit the recorded diagnosis. Heart rate and rhythm are deliberately left out of the vitals: the student counts them from the recording, so the story can never contradict what they hear. Stories should not describe lung findings, because Case mode fills the lung sites with normal recordings. 'loudest' and 'findings' are the answer key; for the BMD-HS adults they follow clinical expectation for the echo lesion (cases.json), for CirCor children they are what the examining clinician recorded. Referral questions use three tiers: urgent (within about 2 weeks, following NICE NG208 for severe symptoms), soon (about 4 to 6 weeks) and routine (a few months). Same-day referral is for emergencies, and no vignette here needs it. The soon and routine timeframes are our working convention, and they and the pre-referral steps (ECG, rhythm monitoring) need clinician confirmation, as do local referral pathways, which differ between settings. Lung vignettes (kind "lung"): one so far, COPD. ICBHI logs only the side of the chest, so only COPD patients, whose wheeze and crackles are diffuse, can play across it. 'use' names the recording for each side and view, and 'where' the sites it plays at; the build checks both. Only one ICBHI patient has asthma, with no usable wheeze.

## 1. Aortic stenosis: exertional near-syncope

**Recording:** `bmdhs:015` (Aortic stenosis). **Findings:** Ejection (mid-)systolic murmur.

**A 57-year-old man.** Chest tightness and light-headedness when climbing stairs for three months. He nearly fainted once while carrying heavy shopping. Told he had a murmur at a work medical ten years ago, never followed up. Hypertension on amlodipine. Ex-smoker.

**Exam.** Slow-rising, low-volume carotid pulse. Heaving, non-displaced apex beat. BP 124/96 mmHg; RR 16/min; SpO2 97% on air; Temp 36.8 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** A harsh crescendo-decrescendo (ejection) systolic murmur, loudest at the aortic area and heard across the precordium, radiating to the carotids. S2 may be soft.

**Loudest:** Aortic area. **Diagnosis:** Aortic stenosis (echo-confirmed).

- *Which feature most strongly suggests the stenosis is severe?* **Exertional chest tightness and near-fainting** / How loud the murmur is / His hypertension / His age
- *Where does this murmur classically radiate?* **The carotid arteries** / The left axilla / Between the shoulder blades / It does not radiate
- *What is the right next step?* **Refer urgently, within about 2 weeks, for an echocardiogram and cardiology review: he has exertional symptoms** / Reassure him and review in a year / Refer routinely: it can wait months / No referral: he has had the murmur for ten years

**Teaching point.** Angina, syncope and breathlessness on exertion mark severe aortic stenosis and the need for valve replacement. Loudness tracks severity poorly: a failing ventricle can make the murmur quieter. A narrow pulse pressure and a slow-rising pulse support the diagnosis.

## 2. Aortic regurgitation: a pounding heart at night

**Recording:** `bmdhs:074` (Aortic regurgitation). **Findings:** Early diastolic murmur.

**A 24-year-old man.** Breathless on exertion for six months, and aware of his heart pounding when he lies on his left side at night. Rheumatic fever at age 11 with painful, swollen knees and ankles. Had monthly penicillin injections for a few years, then stopped.

**Exam.** Collapsing (water-hammer) pulse. Visible pulsation in the neck. Apex beat displaced laterally. BP 150/50 mmHg; RR 18/min; SpO2 98% on air; Temp 36.7 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** A soft, high-pitched early diastolic decrescendo murmur beginning immediately after S2, best heard at the left sternal border with the patient sitting forward in held expiration.

**Loudest:** Erb's point, Aortic area. **Diagnosis:** Aortic regurgitation (echo-confirmed).

- *Why is his pulse pressure so wide?* **Regurgitation in diastole lowers diastolic pressure and raises stroke volume** / The aortic valve is narrowed / The mitral valve leaks / He is anxious
- *In which position is this murmur easiest to hear?* **Sitting forward in held expiration** / Turned onto the left side / Standing / Lying flat
- *What is the right next step?* **Refer soon, within about 4 to 6 weeks, for an echocardiogram and cardiology review: he has symptoms and a rheumatic history** / Reassure him: the murmur is soft and probably innocent / Review in a year with no tests / Treat his breathlessness as anxiety

**Teaching point.** The early diastolic murmur of aortic regurgitation is soft and easy to miss. Sit the patient forward and listen at the left sternal border in held expiration. Wide pulse pressure and a collapsing pulse are clues before you listen.

> Clinician check: Loudest at Erb's point, which has no recording on the poster yet. The BMD-HS recording was made lying flat, not sitting forward, so the murmur may be fainter than in the classic position.

## 3. Mitral regurgitation: tired and breathless

**Recording:** `bmdhs:086` (Mitral regurgitation). **Findings:** Holosystolic murmur.

**A 46-year-old man.** More tired than usual and breathless walking uphill over the past year. Rheumatic fever as a child. No chest pain. Takes no medicines.

**Exam.** Apex beat displaced to the anterior axillary line. No ankle swelling. BP 118/74 mmHg; RR 18/min; SpO2 96% on air; Temp 36.9 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** A blowing holosystolic murmur, loudest at the apex, running from S1 right up to S2 and radiating to the left axilla. S1 may be soft.

**Loudest:** Mitral area (apex). **Diagnosis:** Mitral regurgitation (echo-confirmed).

- *Where does this murmur radiate?* **The left axilla** / The carotid arteries / The right upper sternal border / It does not radiate
- *Which other lesion also gives a holosystolic murmur?* **Ventricular septal defect** / Aortic stenosis / Aortic regurgitation / Mitral stenosis
- *What is the right next step?* **Refer soon, within about 4 to 6 weeks, for an echocardiogram and cardiology review: a holosystolic murmur, breathlessness and a displaced apex beat** / Reassure him: tiredness is common at his age / No referral: the murmur is too quiet to matter / Repeat the exam in a year

**Teaching point.** Holosystolic murmurs (mitral regurgitation, tricuspid regurgitation, VSD) keep the same loudness from S1 to S2. Where it is loudest and where it radiates tell them apart: apex to axilla for mitral regurgitation, left lower sternal border for VSD and tricuspid regurgitation.

## 4. Mitral stenosis: breathless after pregnancy

**Recording:** `bmdhs:024` (Mitral stenosis). **Findings:** Mid-diastolic murmur.

**A 26-year-old woman.** Breathless on exertion and bouts of palpitations. One episode of blood-streaked sputum last week. Frequent sore throats and painful joints as a child. Her breathlessness got much worse during her pregnancy two years ago.

**Exam.** Malar flush. Tapping, non-displaced apex beat. BP 110/70 mmHg; RR 20/min; SpO2 95% on air; Temp 36.8 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** A low-pitched mid-diastolic rumble localized to the apex, after a loud S1 and possibly an opening snap. Best with the bell, with the patient turned onto her left side.

**Loudest:** Mitral area (apex). **Diagnosis:** Mitral stenosis (echo-confirmed).

- *How do you make this murmur easiest to hear?* **Turn her onto her left side and use the bell at the apex** / Sit her forward in held expiration / Stand her up / Listen at the aortic area with the diaphragm
- *What is the commonest cause worldwide?* **Rheumatic heart disease** / A congenital valve defect / Age-related calcification / Infective endocarditis
- *What is the right next step?* **Do an ECG to look for atrial fibrillation and refer urgently, within about 2 weeks: breathlessness, palpitations and blood in the sputum point to significant stenosis** / Reassure her: this is normal after pregnancy / Treat as a chest infection and review / Routine referral, no rush

**Teaching point.** Mitral stenosis is quiet, low-pitched and stays at the apex, so it is the murmur most often missed. Pregnancy raises cardiac output and often unmasks it. Listen for the loud S1 and opening snap as well.

> Clinician check: The recording was made lying flat with the diaphragm (Littmann 3200), not with the bell in the left lateral position, so the low-pitched rumble may be faint. A clinician should confirm it is audible.

## 5. Mitral valve prolapse: palpitations and sharp chest pain

**Recording:** `bmdhs:022` (Mitral valve prolapse). **Findings:** Mid-systolic click, Late systolic murmur.

**A 33-year-old man.** Intermittent fluttering palpitations and occasional brief, sharp chest pains at rest, never on exertion. Otherwise well. No family history of heart disease or sudden death.

**Exam.** Slender build, long limbs. BP 116/72 mmHg; RR 14/min; SpO2 99% on air; Temp 36.6 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** A mid-systolic click at the apex, followed by a late systolic murmur. Standing makes the click come earlier and the murmur longer; squatting does the opposite.

**Loudest:** Mitral area (apex). **Diagnosis:** Mitral valve prolapse (echo-confirmed).

- *What happens to the click when he stands up?* **It moves earlier in systole** / It moves later in systole / It disappears / It moves into diastole
- *What is the right next step?* **Do an ECG, arrange a routine echocardiogram (within a few months) and reassure him. Monitor his heart rhythm if the palpitations continue** / Send him to emergency for chest pain / No follow-up is ever needed / Refer urgently for valve surgery

**Teaching point.** Standing reduces left ventricular volume, so the valve prolapses sooner: the click moves earlier and the murmur gets longer. Squatting does the reverse.

> Clinician check: Only one MVP patient is in our BMD-HS set. A clinician should check that the click and murmur are audible in this recording.

## 6. Aortic stenosis and regurgitation: a murmur at a sports physical

**Recording:** `bmdhs:003` (Aortic stenosis and regurgitation). **Findings:** Ejection (mid-)systolic murmur, Early diastolic murmur.

**A 17-year-old boy.** No symptoms. A murmur was heard at his pre-participation sports physical. Plays football. Gets more breathless than his teammates in sprints. His father had valve surgery in his forties.

**Exam.** Brisk carotid upstroke. BP 134/56 mmHg; RR 14/min; SpO2 99% on air; Temp 36.7 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** Two murmurs with a gap at S2: an ejection systolic murmur loudest at the aortic area and radiating to the carotids, and an early diastolic murmur along the left sternal border. An ejection click may be heard.

**Loudest:** Aortic area, Erb's point. **Diagnosis:** Aortic stenosis and regurgitation (echo-confirmed), likely from a bicuspid aortic valve.

- *How do you tell this from a continuous murmur?* **There is a gap at S2 between the two murmurs** / It is louder in systole / It radiates to the carotids / It is heard at the apex
- *What is the most likely cause at his age?* **Bicuspid aortic valve** / Age-related calcification / Mitral valve prolapse / An innocent flow murmur
- *What is the right next step?* **Refer soon, within about 4 to 6 weeks, for an echocardiogram, and hold him from competitive sport until it is done** / Clear him for sport: he has no symptoms / Send him to emergency today / Reassure and recheck in five years

**Teaching point.** A bicuspid aortic valve is the commonest congenital heart lesion in adults and often both narrows and leaks. A to-and-fro murmur has a pause at S2; a continuous murmur (such as a PDA) runs through it.

## 7. Mitral stenosis and regurgitation: known rheumatic heart disease

**Recording:** `bmdhs:029` (Mitral stenosis and regurgitation). **Findings:** Holosystolic murmur, Mid-diastolic murmur.

**A 55-year-old woman.** Breathless climbing one flight of stairs, worse over the past six months, with occasional palpitations. Told she had rheumatic heart disease in her twenties. Stopped going to follow-up appointments years ago.

**Exam.** Jugular venous pressure not raised. No ankle swelling. BP 108/70 mmHg; RR 18/min; SpO2 96% on air; Temp 36.8 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** Both murmurs are loudest at the apex: a blowing holosystolic murmur radiating to the axilla, and a low-pitched mid-diastolic rumble that stays at the apex.

**Loudest:** Mitral area (apex). **Diagnosis:** Mitral stenosis and regurgitation (echo-confirmed).

- *Which lesion makes the low-pitched rumble?* **Mitral stenosis** / Mitral regurgitation / Aortic stenosis / Aortic regurgitation
- *What is the right next step?* **Do an ECG to look for atrial fibrillation and refer soon, within about 4 to 6 weeks: her symptoms are worsening on known rheumatic disease** / Continue the routine yearly review / Send her to emergency tonight / No change: this is expected with age

**Teaching point.** Rheumatic disease often leaves the mitral valve both narrowed and leaking. Time each murmur against S1 and S2: the blowing one fills systole, the rumble sits in diastole.

> Clinician check: Recorded lying flat with the diaphragm, so the diastolic rumble may be faint.

## 8. Normal heart: a pre-employment check

**Recording:** `bmdhs:106` (Normal). **Findings:** Normal heart sounds.

**A 22-year-old woman.** None. Pre-employment health check before starting work as a nurse. Fit and well. Takes no medicines. Runs twice a week.

**Exam.** Normal pulse character. Apex beat not displaced. BP 112/70 mmHg; RR 14/min; SpO2 99% on air; Temp 36.6 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** Normal S1 and S2 with no added sounds or murmurs. S1 is louder at the apex and S2 louder at the base.

**Loudest:** nowhere (no murmur). **Diagnosis:** Normal heart (no valve disease on echo).

- *Which heart sound is louder at the aortic area?* **S2** / S1 / They are equal / Neither is heard there
- *What is the right next step?* **No referral: normal heart sounds and no symptoms, so reassure her** / Refer for echocardiography to be safe / Refer urgently / Recheck in six months

**Teaching point.** Learn the normal pattern first: S1 (mitral and tricuspid closure) is loudest at the apex, S2 (aortic and pulmonic closure) at the base. Calling a heart normal still means listening at every site.

## 9. Multiple valve disease: rheumatic, never followed up

**Recording:** `bmdhs:001` (Multiple valve disease). **Findings:** Ejection (mid-)systolic murmur, Early diastolic murmur, Holosystolic murmur, Mid-diastolic murmur.

**A 38-year-old man.** Breathless on climbing stairs and tiring easily for two years. Rheumatic fever at age 9. Lives in a rural area and has never had cardiac follow-up.

**Exam.** Apex beat displaced laterally. BP 112/62 mmHg; RR 18/min; SpO2 96% on air; Temp 36.8 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** Murmurs at several areas: an ejection systolic murmur at the aortic area and an early diastolic murmur at the left sternal border; at the apex, a holosystolic murmur radiating to the axilla and a mid-diastolic rumble.

**Loudest:** Aortic area, Erb's point, Mitral area (apex). **Diagnosis:** Aortic and mitral stenosis and regurgitation (echo-confirmed).

- *Which disease most often damages several valves at once?* **Rheumatic heart disease** / Bicuspid aortic valve / Mitral valve prolapse / Age-related calcification
- *What is the right next step?* **Refer soon, within about 4 to 6 weeks, to cardiology with access to a heart valve team: symptomatic multi-valve disease needs an echocardiogram and specialist planning** / Manage in primary care and review yearly / Reassure him: tiredness is common / Refer only if he faints

**Teaching point.** With several lesions, work site by site: what is in systole and diastole at the aortic area, the left sternal border and the apex. Each lesion is loudest at its own area.

> Clinician check: An advanced case: four overlapping murmurs. Consider using it only after the single-lesion vignettes.

## 10. Child with a murmur at school screening

**Recording:** `circor:57706` (Holosystolic murmur). **Findings:** Holosystolic murmur.

**A 7-year-old boy.** None. A murmur was heard at a school health screening. Born at term. Growing well (height 126 cm, weight 24.7 kg). Plays normally, with no breathlessness, poor feeding or blue spells.

**Exam.** Well, pink, not breathless. BP 98/60 mmHg; RR 20/min; SpO2 99% on air; Temp 36.7 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** A grade 2/6, medium-pitched, blowing holosystolic (plateau) murmur, loudest at the mitral area, also heard at the pulmonic and tricuspid areas, and not heard at the aortic area.

**Loudest:** Mitral area (apex). **Diagnosis:** Abnormal on screening; no diagnosis recorded. Refer for echocardiography to look for mitral regurgitation or a ventricular septal defect.

- *Could this be an innocent murmur?* **No: a holosystolic murmur is never innocent; refer for echocardiography** / Yes: soft murmurs in children are innocent / Yes, if it disappears when he lies down / Only if he is under 5

**Teaching point.** Innocent murmurs are soft, short, systolic (never holosystolic or diastolic), change with position and have normal heart sounds. A holosystolic murmur in a child needs an echo whatever its grade.

> Clinician check: The site-by-site answer (heard, not heard, loudest), grade, pitch and quality come from the CirCor annotation. Height and weight are the patient's own; the rest of the story is invented.

## 11. Normal child heart: worried parent

**Recording:** `circor:85212` (Normal). **Findings:** Normal heart sounds.

**An 8-year-old girl.** Seen for a cold. Her parent asks you to check her heart because a cousin has a heart condition. Born at term. Growing well (height 126 cm, weight 27.1 kg). Active, no fainting or chest pain.

**Exam.** Mild runny nose. BP 100/62 mmHg; RR 20/min; SpO2 99% on air; Temp 37.4 °C. Heart rate and rhythm: count from the recording.

**On auscultation (answer).** Normal S1 and S2, no murmur. S2 splits on inspiration and closes on expiration at the pulmonic area. The rate is faster than in an adult.

**Loudest:** nowhere (no murmur). **Diagnosis:** Normal heart (normal on screening).

- *Which finding at the pulmonic area is normal in a child?* **S2 that splits on inspiration and closes on expiration** / A fixed split S2 / A diastolic murmur / An ejection click
- *What is the right next step?* **No referral: normal heart sounds, so reassure the parent. A cousin's condition alone is not a reason, but a parent or sibling with inherited or congenital heart disease would be** / Refer for echocardiography because of the family history / Refer urgently / Recheck in six months

**Teaching point.** Physiological splitting of S2 is normal and easiest to hear in children. A split that stays fixed through the breathing cycle suggests an atrial septal defect.

> Clinician check: Height and weight are the patient's own; the rest of the story is invented.

## 12. COPD: morning cough and breathless on stairs

**Recording:** `icbhi:198` (COPD). **Findings:** Crackles, Wheeze.

**A 71-year-old man.** A cough most mornings and breathlessness on stairs, worse over two winters. Smokes 20 a day for 50 years. Brings up a little white sputum on waking. No fever, chest pain, coughing up blood or weight loss. No ankle swelling or breathlessness lying flat. No regular medicines.

**Exam.** Comfortable at rest, speaking in full sentences. No ankle swelling or finger clubbing. BP 138/82 mmHg; RR 20/min; SpO2 94% on air; Temp 36.8 °C.

**On auscultation (answer).** Crackles at the right front and right side, wheeze at the left side, and a quiet left front. Each recording is one side of the chest at one moment, and COPD sounds vary from breath to breath.

**Added sounds at:** Right upper chest, Right mid-chest (middle lobe), Right axilla, Left axilla. **Diagnosis:** COPD (the recorded patient's diagnosis in ICBHI). Spirometry confirms it.

- *Which diagnosis fits the history and the sounds best?* **COPD** / Left ventricular failure / Community-acquired pneumonia / Asthma
- *Which test confirms the diagnosis?* **Spirometry after a bronchodilator, showing airflow obstruction (FEV1/FVC below 0.7)** / A chest X-ray on its own / Listening to the chest again after he coughs / A single peak flow reading
- *What is the right next step?* **No specialist referral yet. Arrange spirometry and a chest X-ray (within about 2 weeks, as for any smoker over 40 with a cough and breathlessness), and offer help to stop smoking. Refer to a respiratory clinic if the result is unclear or he is severely affected** / Refer urgently, within about 2 weeks, to a lung cancer clinic without any tests first / Treat with antibiotics and review in a month: the crackles mean infection / Reassure him: a smoker's cough is normal

**Teaching point.** Wheeze and coarse crackles occur in COPD, but breath sounds vary and are often just quiet, so they neither diagnose it nor grade it. The history and spirometry do. Crackles that stay at the bases and don't clear with a cough point more towards heart failure or fibrosis. Stopping smoking is the most effective way to slow the decline.

> Clinician check: Age, sex and sounds are the real patient's (ICBHI 198); the story is invented. Clinician check: crackles are less typical of stable COPD than wheeze, so check the mix suits the story. Also check the chest X-ray timing against current NICE NG12, and the local referral pathway.

