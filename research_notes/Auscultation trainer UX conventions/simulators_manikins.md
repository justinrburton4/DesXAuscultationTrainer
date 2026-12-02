# UX conventions of physical auscultation simulators and manikin trainers

Scope: Harvey (Gordon Center / Laerdal), Cardionics SAM II / 3G / SAM4 / SAM Basic (now sold by 3B Scientific), Cardionics SimScope (RFID), Kyoto Kagaku LSAT ver.2 (MW28, successor to "Mr. Lung"), Kyoto Kagaku Cardiology Patient Simulator "K" (MW10), Laerdal SimMan 3G and SimPad Sounds Trainer, Nasco Life/form Auscultation Trainer with SmartScope, Lecat's Ventriloscope. Research date: December 2026. Primary sources were the Harvey Premier User Guide (file dated 2026-11), the Kyoto Kagaku MW28 manual (rev 23/02), a Cardionics SAM II brochure (08/2010), vendor product pages, and two MedEdPORTAL curriculum papers. Several manuals (SAM II/3G operator manual, Nasco manual, Ventriloscope manual, SimMan/LLEAP manual, Springer/BMC papers) could not be retrieved (404/403). Those gaps are listed below.

## 1. How sites are marked and named (on the manikin and in software)

### Takeaway
Every system uses a small fixed set of named anatomical sites. Heart uses the four classic valve areas (aortic, pulmonic/pulmonary, tricuspid, mitral/apex), sometimes plus Erb's point, carotid and radiation areas. Lungs use left/right x upper/lower (sometimes middle) on the anterior and posterior chest. Sites are named in words, not numbers, except in Kyoto Kagaku's lung trainer, which numbers anterior and posterior points separately. The manikin skin is usually unmarked (students must palpate landmarks). The software or tablet shows a chest avatar that highlights the active zone or shows where the sound sits.

### Cited Findings
**Harvey Premier (current, 2025-2026)**
- The test checklist names heart sites as "aortic area", "pulmonary area", "tricuspid area", "mitral area", plus "mitral radiation area", "aortic and pulmonary radiation areas", "right and left carotid areas" and an "upper left carotid area" for bruit — [Harvey Premier User Guide, 2026-11](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Harvey's six lung sites are "right upper", "right inferoposterior", "right inferoanterior", "left upper", "left inferoposterior", "left inferoanterior" — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- The teaching table uses "Heart - 4 classic areas" and refers to findings by area with short names like "Aortic -", "Apex -", "Tricuspid -", "Pulmonic -". Heart sites are called "Pulmonic" in teaching text and "pulmonary area" in the checklist, and "Apex" and "mitral" are used for the same place — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- When the stethoscope is placed, "the active zone will highlight on the Harvey avatar" on the tablet — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Site counts conflict between sources. Laerdal lists 9 cardiac auscultation areas and 6 breath sound areas for Premier, while a Gordon Center page cites 17 cardiovascular and 6 pulmonary areas. This is likely a difference in counting or model — [Laerdal Harvey](https://laerdal.com/us/harvey/); [Gordon Center](https://gordoncenter.miami.edu/?p=334) (both via search snippets)

**Cardionics SAM II / 3G / SAM4**
- SAM II heart sounds are placed at "aortic, pulmonic, tricuspid and mitral areas". Breath sounds are at "upper and lower right and left chest and four posterior sites", bowel sounds in the upper right and left quadrants, and one carotid bruit site in the neck. Instructors control the volume at each listening site — [Cardionics SAM II brochure, 2010](https://www.mdc.edu/medical/documents/sam_student_simulator.pdf)
- SAM II supports diminished lower-lung sounds with normal upper-chest volume, to present a regional finding — [SAM II brochure](https://www.mdc.edu/medical/documents/sam_student_simulator.pdf)
- SAM 3G sounds are "heard in the correct anatomical location (anterior and posterior)". The software shows "correct anatomical locations" with each sound — [SAM 3G distributor sheet (Spanish)](https://www.uv.es/hospitalv/files/sam3g.pdf)
- SAM4 has 4 heart sites, 8 lung sites, 2 bowel sites and 1 bruit site, with "LED lights at each auscultation point", a rotating base and a palpable carotid pulse — [3B Scientific SAM4](https://www.3bscientific.com/,p_148_33216.html)

**Cardionics SimScope (RFID patches)**
- The 15-patch kit is labelled: Aortic, Pulmonic, Tricuspid, Mitral, Bruit, Right Lung Upper (anterior + posterior), Right Lung Lower (ant + post), Left Lung Upper (ant + post), Left Lung Lower (ant + post), Bowel (2). Each patch carries a printed label of its anatomical location — [3B Scientific SimScope RFID patches](https://3bscientific.com/gb/simscope-rfid-tag-patches-1020103-cardionics-317-3400,p_148_28124.html)

**Kyoto Kagaku LSAT ver.2 (MW28)**
- Anterior points are numbered 1-7: 1 trachea, 2 upper right lung field, 3 upper left lung field, 4 middle left lung field, 5 middle right lung field, 6 lower right lung field, 7 lower left lung field. Posterior points are numbered 0-7: 0 upper left, 1 upper right, 2 middle right, 3 middle left, 4 lower left, 5 lower right, 6 right costophrenic angle, 7 left costophrenic angle — [Kyoto Kagaku MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Posterior points are numbered from the examiner's view of the back, so left/right ordering flips compared with anterior. Anterior and posterior sounds can play at the same time. The set includes a "lung T-shirt" — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- The distributor describes it as 7 anterior plus 7 posterior sites. The pediatric LSAT (MW57) has 5 anterior and 6 posterior — [Erler-Zimmer / Kyoto via search](https://erler-zimmer.de/en/LSAT-Ver.2-Lung-auscultation-trainer/R16688)

**Kyoto Kagaku Cardiology Patient Simulator "K" (MW10)**
- The "K" has 5 basic heart-sound auscultation sites, 3 breath-sound sites, 8 arterial pulse sites, 2 jugular sites and 3 apex beat sites, placed precisely on a life-size body molded from a real person — [Kyoto Kagaku MW10 catalog via search](https://www.kyotokagaku.com/products_introduction/catalog_en/mw10_catalog_en.pdf); [MW10 page](https://www.kyotokagaku.com/en/products_introduction/mw10/)

**Laerdal SimMan 3G and SimPad Sounds Trainer**
- SimMan 3G has 5 anterior and 6 posterior lung auscultation sites, and heart sounds at 4 anterior locations — [SimMan 3G spec sheet via search](https://cdn.laerdal.com/downloads/f4941/17-16092_SimMan3G_LLEAP_SS_final.pdf)
- SimPad Sounds Trainer (now discontinued) is 4 loose external speakers wired to the SimPad Link Box. Students auscultate by placing a stethoscope on the top of a speaker, so the "site" is wherever the speaker is placed — [Laerdal Sounds Trainer DFU, 2015](https://cdn.laerdal.com/downloads/f3739/Directions_for_Use,_Sounds_Trainer_-_English.pdf); [Laerdal discontinued notice](https://laerdal.com/doc/250/SimPad-Sounds-Trainer-Discontinued)

**Nasco Life/form Auscultation Trainer + SmartScope**
- The manikin has "Invisible Auscultation Sites". Students must palpate to find the correct locations, and sounds change as the SmartScope moves. A retailer lists 6 anterior heart sites. The manual excerpt names pulmonic, 3rd left intercostal space (Erb's point), 4th left intercostal space and apex — [Nasco LF01142](https://shop.nascohealthcare.com/products/lf01142) (via search)
- A Life/form trainer lists 5 anterior, 10 posterior and 2 midaxillary lung locations — search snippet citing [Nasco LF01220 PDF](https://www.anatomystuff.co.uk/pdf/LF01220-1.pdf)

### Inferences
- The shared convention is word labels: Aortic, Pulmonic, Tricuspid, Mitral (Apex), with lungs as side + level + anterior/posterior ("Right Lung Upper, Anterior"). The SimScope patch labels are the closest analogue to a printed poster with stickers, and they are a good naming template.
- A poster can mark the dots. Most manikins hide sites to force landmark palpation, but tag-based systems (SimScope) label every patch, so visible labeled dots are an accepted convention for tag systems.
- If the app numbers sites, number anterior and posterior separately, as Kyoto does. Words are the more common primary label.

### Gaps
- Exact on-screen site labels in SAM 3G/SAM4, LLEAP (SimMan) and Harvey's tablet avatar. No screenshots or text could be retrieved.
- The full Nasco site map. The manual returned 403.

## 2. Instructor vs student mode: who picks the case, is the diagnosis hidden, how is a case started or changed

### Takeaway
These are instructor-driven devices. A facilitator picks a condition from a named list on a tablet or PC, often out of the students' sight, and the students listen. The manikin hides the diagnosis only because students cannot see the controller. None of the controller apps describes a formal "hidden diagnosis" student mode. Hiding is achieved through physical separation (wireless tablet out of view), switching off the projected main monitor, playlists, or password-protected preprogrammed lectures. Self-study and testing live in separate companion software (UMedic, SAM On-Line, Harvey Slide Curriculum).

### Cited Findings
- Harvey Premier "Condition Selection Screen": scroll the list and tap a condition to load it, or search by name. Legacy users can type a numeric code ("Normal" = "46"), then return to the main page. The Home screen shows a device connection indicator, an active condition indicator, the Harvey avatar, condition vital signs, volume and pulse amplitude controls, and Connection, Condition selection and Settings buttons — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Harvey "Demo Mode" is a toggle in Settings that lets users explore the tablet screens without the manikin connected. It is not a student quiz mode — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Laerdal describes a Harvey "self-learning mode" in which small groups may learn without an instructor, using UMedic with Harvey — [Laerdal Harvey via search](https://laerdal.com/us/harvey/); [Harvey Premier User Guide appendix](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Kyoto MW28 top menu: "LSAT2 Simulation" or "Playlist Maker". Instructors select units (unit buttons are gray when unselected, blue when selected by this PC, green when taken by another PC). One control PC drives up to 5 manikins. The operation screen includes a "Main monitor switch (ON/OFF)" and "Switch to display on main monitor screen", which decide what the projected screen shows — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Kyoto playlists: select cases, set the order and a running time for each, then name and save. A live session can also be saved as a playlist ("Save to playlist") — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Kyoto "K": wireless tablet control lets the instructor operate out of the trainees' sight and change case settings mid-session. Play List Maker sequences up to 10 of the 88 cases to show findings changing over time — [Kyoto MW10 page](https://www.kyotokagaku.com/en/products_introduction/mw10/)
- SAM II: instructors preprogram lectures that can be edited, saved and recalled. SAM 3G adds "password-protected" custom lectures and scenarios — [SAM II brochure](https://www.mdc.edu/medical/documents/sam_student_simulator.pdf); [SAM 3G sheet](https://www.uv.es/hospitalv/files/sam3g.pdf)
- SAM4 is controlled from an iOS/Android app on a phone or tablet (device not included) — [3B Scientific SAM4](https://www.3bscientific.com/,p_148_33216.html)
- SimScope WiFi: an instructor on a controller tablet can change sounds during a scenario. One tablet drives up to 5 stethoscopes, and instructors can build custom libraries per scenario — [3B SimScope WiFi](https://3bscientific.com/dk/simscope-auscultation-training-stethoscope-wifi-1020104-cardionics-718-3410,p_148_28125.html)
- SimMan 3G Mystic instructor mode has a "Sounds" tab with a heart sound dropdown (e.g. Normal, Aortic Stenosis, Mitral valve Prolapse) and separate Left and Right Lung Sounds controls — [SimMan 3G Mystic manual p.48 via search](https://www.manualsdir.com/manuals/738880/laerdal-simman-3g-mystic.html?page=48)
- Ventriloscope: a standardized patient or instructor uses a wireless remote to start or stop sounds when they feel the stethoscope touch them, or changes the sound if placement is wrong. Ventriloscope LIVE is tablet-based, putting the instructor or SP in control from the control room, and lets the scope work as a normal stethoscope too — [MedCity News 2013](https://medcitynews.com/2013/02/simulation-ventriloscope-puts-a-modern-day-spin-on-teaching-students-to-use-a-stethoscope/); [HealthySimulation](https://www.healthysimulation.com/lecats-ventriloscope-2/) (via search snippets)

### Inferences
- Phone-in-the-group's-hand is a departure: on real trainers the person holding the controller knows the answer. The app must provide the concealment that physical separation gives manikins, e.g. an unnamed "Patient" label and a deliberate Reveal step.
- "Condition list → tap to load → active condition indicator" is the standard instructor pattern. Playlists (ordered cases with a timer) are the standard way to run a sequence of unknowns.

### Gaps
- No source showed a built-in student "unknown" mode with answer entry on Harvey, SAM 3G/SAM4 or LSAT. The SAM 3G "test sounds" exist, but their UI was not retrieved.

## 3. Case/quiz flow: question formats, answering "location", scoring, debrief

### Takeaway
On the devices themselves, the "quiz" is usually run by a facilitator talking with the group. The device plays the sound, the facilitator asks probing questions (what do you expect, what is it, where is it best heard, what diagnosis, what pathophysiology), and the software then shows the location diagram, phonocardiogram and explanation as the reveal. Formal scored testing lives in companion software (UMedic Self-testing, SAM lessons with Q&A) or in OSCEs and MCQs. Location is answered by naming the area or placing the stethoscope correctly, not by choosing from a widget.

### Cited Findings
- SAM II curriculum (NYU, MedEdPORTAL 2019): 8 unknown vignettes, 1 manikin per 12 students. Before playing, the facilitator asks what sounds students expect. After playing, the facilitator asks where to best auscultate, which diagnoses fit, and the pathophysiology. The laptop projects the surface location and phonocardiogram. Answers were released a week later in self-quiz format. Assessment was an OSCE (identify and interpret heart sounds) plus 4 MCQs — [Quinn et al., MedEdPORTAL 2019](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6974355/fullTextXML)
- SAM II respiratory lab (MedEdPORTAL 2021): 8 short vignettes "similar to question stems". Students predict, then hear sounds through external speakers, then answer probing questions on site, diagnosis and pathophysiology, alternating normal and pathologic cases. Students valued "surface-anatomy localization". A 5-minute debrief followed — [Kaminsky et al., MedEdPORTAL 2021](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7970645/fullTextXML)
- SAM II "Lessons on Every Sound": opened with one keystroke, each with discussion, a chest schematic, phonocardiograms, and questions and answers. "Test sounds included for assessment" — [SAM II brochure](https://www.mdc.edu/medical/documents/sam_student_simulator.pdf)
- UMedic Essential Cardiac Auscultation (Harvey companion) has 4 sections: Orientation, Learning, Practice (repeat findings at different heart rates), and Self-testing ("immediate feedback and a summary of findings to review"). It covers the "Big 12" findings — [Harvey Premier User Guide appendix](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Harvey Slide Curriculum: a menu-driven presentation for each of the 50 scenarios (history, physical findings, ECG, angiography, hemodynamics, therapy, pathology, epidemiology), ending with a summary of the condition. Harvey also ships 10 Standardized Patient cases, each with an SP History, Rater Checklist and SP Checklist — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Harvey's Learner Manual teaches by condition and lists findings by site ("Aortic - long murmur with radiation to neck; Apex - …"). This site-by-site answer key is the reveal format — [Harvey Premier User Guide, "Demonstrating Harvey's Findings by Condition"](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Mr. Lung (2001-2002 study): fifth-year students in small groups listened to lung cases with their own stethoscopes, then were given the answers — [J UOEH 2002 via search](https://www.jstage.jst.go.jp/article/juoeh/24/3/24_KJ00001658415/_article/-char/en)
- Kyoto LSAT ver.2 cases are grouped by ATS lung sound classification (Normal; Fine Crackles; Coarse Crackles; Wheezes; Rhonchi; Miscellaneous continuous sounds; Miscellaneous) with codes and location-in-the-name, e.g. "A01 standard", "C01 right lower area", "D05 whole area (IPF)", "F01 trachea and upper area 150-250Hz", "B07 absent: right middle and lower areas", "H01 pleural friction rubs: right lower and middle area". There are 34 lung cases plus vocal fremitus — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)

### Inferences
- The "predict → listen → identify → localize → interpret → reveal" loop the app plans matches how these manikins are used in curricula. The reveal pattern to copy is to name the finding, show the chest diagram with where it lives, show the waveform or phonocardiogram, and give a short explanation.
- Kyoto's case names put the location in the name (e.g. "right lower area", "whole area"). This suggests a "Where" answer might take values like single site, region (bases, upper zones) or "throughout / whole area", not only one dot.
- Scoring is rare on the hardware. A light-touch, group-discussion reveal without points matches convention, and a scored mode would be an addition.

### Gaps
- Exact question wording and answer options in SAM's test sounds, SAM On-Line, and UMedic Self-testing (multiple choice vs free text) were not found.

## 4. What a scenario shows: vignette, vitals, heart rate, position, bell/diaphragm

### Takeaway
Controller screens show the condition name plus vitals (HR, BP, RR; Kyoto adds temperature), volume controls (heart and lung separately), and a waveform (phonocardiogram, ECG, pulse tracings). Vignettes (history) live in companion materials, SP cases or case videos, not on the main control screen. Heart rate is often baked into the case name (Harvey "Normal at 60 bpm" vs "Normal at 90 bpm"; Kyoto "S2 split (-) HR: 60"). Bell/diaphragm and position changes are rarely simulated and are known weak spots.

### Cited Findings
- Harvey Home shows "Condition vital signs". Tabs include "Pulse Profile" and "Auscultation", each with a graphic and a "Tap for description" icon. Settings has separate heart and lung volume, pulse amplitudes (neck, torso, arms), BP calibration, Language, Server and Demo Mode — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Harvey syncs S2 splitting with inspiration (abdomen rising). The teaching table includes BP per condition (e.g. 120/70; aortic regurgitation 160/35) and findings that "increase with inspiration" — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Kyoto LSAT operation screen: Unit number, Classification of lung sounds, Cases, Case name, Control buttons, Save to playlist, Home, Help menu, Case information, Heart rate, Blood pressure, Respiratory rate, Temperature, separate volumes for respiratory sound, heart sound and external speaker, Light switch, Time lapse, and Running time for manual setting — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Kyoto LSAT: 36 cases, posterior and anterior, "with and without heart sounds". Sounds were recorded from real patients — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Kyoto "K": real-time phonocardiogram, sphygmogram (CAP/JVP/ACG) and ECG with freeze-frame, plus "Explanation windows" for self-directed learning — [Kyoto MW10 page](https://www.kyotokagaku.com/en/products_introduction/mw10/)
- SAM II: phonocardiogram with every heart sound, two channels when heart and breath sounds play together, projected for the audience. A carotid pulse is timed to S1 so students can tell systole from diastole. Palpable thrills for severe AS and VSD let students grade murmurs — [SAM II brochure](https://www.mdc.edu/medical/documents/sam_student_simulator.pdf)
- SAM 3G enhanced package: 24 case videos (clinician-patient interactions), a "real sounds" library of 24 live-patient recordings, 12 echocardiogram videos, and an ECG waveform with heart sounds to identify S1. Users can create their own case videos — [SAM 3G sheet](https://www.uv.es/hospitalv/files/sam3g.pdf)
- Library sizes: SAM II has 27 heart, 21 breath, 20 bowel and 4 carotid bruits. SAM4 has 89 sounds (37 heart, 9-10 heart-lung combos, 26 lung, 11 bowel, 6 bruit), and SAM4 Plus has 127 — [SAM II brochure](https://www.mdc.edu/medical/documents/sam_student_simulator.pdf); [3B SAM4](https://www.3bscientific.com/,p_148_33216.html)
- Position-dependent sounds (e.g. S3) are poorly served by torsos, which researchers call a rather unrealistic model — [Advances in Physiology Education hybrid study via search](https://journals.physiology.org/doi/full/10.1152/advan.00039.2013)

### Inferences
- A minimal "patient card" that matches convention is a one-line vignette plus HR, BP, RR (optionally SpO2 and temp), with the diagnosis withheld. Putting HR on the card lets learners reason about timing without a waveform.
- A phonocardiogram or waveform on reveal is a near-universal teaching convention, a strong candidate for the reveal screen.
- Separate heart and lung volume and "with/without heart sounds" variants are common, and suggest offering a lung-only or heart-only toggle.

### Gaps
- No source showed a bell/diaphragm toggle on any manikin controller.
- No position changes (left lateral decubitus, sitting forward) were found on Harvey Premier, SAM or Kyoto controllers.

## 5. Exact UI labels and terminology found

### Takeaway
Labels are plain clinical words: "Condition", "Case", "Case name", "Case information", "Playlist", "Tap for description", with conditions named by diagnosis.

### Cited Findings
- Harvey Premier: "Condition Selection Screen", "Active condition indicator", "Connection", "Scan for Device", "Connect", "+ Add Manually", "Add Device", "Settings", "Language", "Audio", "Restore Default Volumes", "Pulses", "Adjust Pulse Strength", "Restore Default Amplitudes", "Blood Pressure", "Server", "Demo Mode", "Pulse Profile", "Auscultation", "Tap for description" — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Harvey condition naming, e.g. "Normal at 60 bpm", "Aortic Stenosis", "Aortic Regurgitation, chronic", "Mitral Regurgitation, mild/chronic/acute", "Mitral Valve Prolapse, isolated click & murmur", "Innocent Murmur", "Angina", "Hypertension", "Atrial Septal Defect", "Coarctation of the Aorta" — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf)
- Kyoto LSAT: "LSAT2 Simulation", "Playlist Maker", "Save to playlist", "Case information", "Case explanation", "Classification of lung sounds", "Home", "Help menu", "Do you want to exit?", and the playlist actions "Add cases to playlist", "Create a new playlist", "Open a playlist", "Overwrite and save", "Copy a case", "Delete a case" — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Kyoto "K": "Play List Maker", "Explanation windows", "Error Indicator". Case names such as "S3 gallop", "S2 split (-) HR: 60", "mitral stenosis", "ventricular premature contraction (1)" — [Kyoto MW10 page](https://www.kyotokagaku.com/en/products_introduction/mw10/)
- The ATS lung terms Kyoto uses: normal; adventitious → continuous (wheezes, rhonchi, stridor) vs discontinuous (fine and coarse crackles) — [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)

### Inferences
- "Case" or "Patient" and "Condition" are the standard nouns, and "Tap for description" or "Case explanation" is the standard reveal affordance. ATS lung categories are a ready-made answer-option taxonomy.

### Gaps
- SAM 3G/SAM4 and LLEAP button labels were not retrieved.

## 6. Known usability complaints and praise

### Takeaway
Praise centers on hearing abnormal sounds on demand at the correct site with your own stethoscope, surface-anatomy localization, and phonocardiogram support. Complaints center on too little hands-on time per student in groups, variable facilitator skill with the technology, lower realism for lung sounds than heart sounds, mechanical noise, and no position-dependent findings.

### Cited Findings
- SAM II heart lab: the main criticism was a rushed session and wanting more hands-on time, even after extending to 2 hours. The experience varied by facilitator. The manual was praised as well written. "Very effective" or "extremely effective" ratings rose from 61% to 85% over the years — [Quinn et al. 2019](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6974355/fullTextXML)
- SAM II lung lab: students repeatedly asked for more manikin time, some facilitators in 2019 were unfamiliar with the technology, and students valued localization. Effectiveness ratings were 25% (2016), then 79% (2018), then 68% (2019) — [Kaminsky et al. 2021](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7970645/fullTextXML)
- Experts judged SAM II lung sound authenticity lower than its heart sounds — [search summary of Advances in Physiology Education / related study](https://journals.physiology.org/doi/full/10.1152/advan.00039.2013)
- Internal mechanical noise in high-fidelity manikins can interfere with auscultation — [Technology for Enhancing Chest Auscultation in Clinical Simulation, Respir Care 2011](https://rc.rcjournal.com/content/respcare/56/6/834.full.pdf) (via search snippet)
- Hybrid SP + simulator models were rated better than torso alone — [Adv Physiol Educ hybrid study](https://journals.physiology.org/doi/full/10.1152/advan.00039.2013)
- Chiropractic pilot: cardiac auscultation was incorrect in 62.5% of cases on human subjects vs 40.6% on manikin — [PMC9536226 via search](https://pmc.ncbi.nlm.nih.gov/articles/PMC9536226)
- Harvey and Kyoto manuals stress group-listening infrastructure (infrared headphones for up to 30 people; external speakers), which shows that group listening is a core and costly need — [Harvey Premier User Guide](https://cdn.laerdal.com/downloads/f7890/HarveyPremierUserGuideandTechnicalServiceManual.202611.pdf); [MW28 manual](https://www.kyotokagaku.com/products_data/mw28_manual_en_01.pdf)
- Ventriloscope reported at about $8,000 and in 200 schools (2013 figure) — [MedCity News 2013](https://medcitynews.com/2013/02/simulation-ventriloscope-puts-a-modern-day-spin-on-teaching-students-to-use-a-stethoscope/)

### Inferences
- A phone-plus-poster tool directly addresses the top complaint, too little hands-on time per student, and the cost of group audio hardware.
- Built-in facilitator prompts (predict, then identify, where, meaning) would reduce the "depends on the facilitator" variance seen in the SAM labs.

### Gaps
- No systematic usability study of the controller UIs (Harvey tablet, SAM4 app, LLEAP) was found.
- No published UX detail was found on NFC/phone-based tag systems beyond SimScope's RFID patches. SimScope's page does not say what plays when the scope is off-tag.
- Lecat's Ventriloscope manual and remote button layout could not be retrieved (403).
