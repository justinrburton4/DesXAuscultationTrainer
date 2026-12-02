# Web and mobile auscultation trainer UX conventions (as of Dec 2026)

Scope note: Pages were fetched directly where possible. Several sites blocked automated fetches (blaufuss.org connection reset; Geeky Medics, Hopkins MurmurQuiz, U-Michigan Deep Blue, PMC returned 403 or CAPTCHA). Quiz screens on Easy Auscultation / Practical Clinical Skills sit behind sign-in, so the pages describe them only in prose. App Store listings give feature text but no screenshot captions. Visual details (colors, exact button placement) were mostly **not** obtainable and are flagged as gaps, not guessed.

## Layout: chest diagram, site markers, bell/diaphragm, position toggles

### Takeaway
The dominant web trainers (Easy Auscultation / Practical Clinical Skills) use **one front-view (anterior) torso image** with **five named valve areas**: Aortic, Pulmonic, Erb's Point, Tricuspid, Mitral, each with an ICS and landmark description. Bell/diaphragm and patient position are **shown per recording as fixed metadata (an image plus a caption), not as user toggles**. Older academic libraries (UW, Michigan) have no diagram at all, just lists of audio links. Newer apps (2024–2026) add interactive chest-wall maps, back views and lung fields.

### Cited Findings
- Easy Auscultation's heart overview shows an anterior torso diagram of "heart murmur locations", each site with an icon and short label. The labels are **Aortic Valve Area** (2nd right ICS, right sternal border), **Pulmonic Valve Area** (2nd left ICS, left sternal border), **Erb's Point** (3rd left ICS, LSB), **Tricuspid Valve Area** (4th left ICS, LSB) and **Mitral Valve Area** (5th ICS, left mid-clavicular line). — [Easy Auscultation, Heart Sounds](https://www.easyauscultation.com/heart-sounds)
- Practical Clinical Skills uses the same five labels and the same ICS wording ("Second right intercostal space (ICS), right sternal border" for aortic) on an anterior torso image. — [Practical Clinical Skills, Heart Sounds & Murmurs](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- Letter markers (A, P, E, T, M) appear only in Easy Auscultation's image filenames. The page text never states them, so the on-image marker style is unconfirmed. — [Easy Auscultation](https://www.easyauscultation.com/heart-sounds)
- Each Easy Auscultation lesson has a "Playback" area showing a "virtual auscultation torso" image and a patient-position image, captioned for example "The patient's position is sitting." Lessons cover supine, left lateral decubitus, squatting and sitting. No position selector is described. — [Easy Auscultation](https://www.easyauscultation.com/heart-sounds)
- Practical Clinical Skills: each lesson includes a sketch of the patient's position (supine, left lateral decubitus, squatting, sitting). The reference guide lists "chestpiece location, patient position" as fields for each sound. Bell versus diaphragm appears only as written guidance (diaphragm for medium and high pitch, bell for low), with no toggle. — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- UW "Advanced Physical Diagnosis" Demonstrations page: a two-column table ("Description" | "Sounds") of image buttons that each open an MP3. It has no anatomical diagram and no valve-area positions. Categories are Normal heart sounds, Murmurs, Extra heart sounds and Rubs, each headed "Audio examples". Alt text reads like "Click to hear S3 extra heart sound." The site has a 2000s-era layout: left sidebar menu and breadcrumb "Skill Modules >> Heart Sounds & Murmurs >> Demonstrations". — [UW Demonstrations](https://depts.washington.edu/physdx/heart/demo.html)
- UW's technique page describes examining patients supine, in left lateral decubitus, and sitting leaning forward. — [UW Technique](https://depts.washington.edu/physdx/heart/tech.html)
- Michigan Heart Sound and Murmur Library: four sections of heart sounds and murmurs meant for listening with a stethoscope, licensed CC BY-SA 4.0. It is used for "comparative listening" in Michigan's Clinical Foundations course. Site and position track details could not be fetched. — [Deep Blue record](https://deepblue.lib.umich.edu/items/d9d03331-12f5-414e-9c19-3c5985bedb49); [search summary of PMC article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10895079)
- Murmur Master (Medsphinx, iOS) lets users "auscultate all conventional areas of the chest and back". Later versions add a "thrill" function that simulates palpable murmurs. — [App Store: Murmur Master](https://apps.apple.com/app/id6501984609)
- Auscultify (iOS, 2026, v1.1.1, requires iOS 26) has recordings mapped to **12 auscultation sites**: aortic, pulmonic, apex, and six anterior lung fields, among others. Its Anatomy tab shows a 3D body: **press and hold a site to hear it, slide to neighboring sites, drag to rotate**. A Pro "Landmarks" mode places a sound on "an interactive chest-wall map". — [App Store: Auscultify](https://apps.apple.com/app/id6787730841)
- Littmann Learning (3M/CSD Labs, eMurmur partnership launched Dec 2020) pairs heart and lung sound libraries with visual displays. The listing does not mention a chest diagram. — [App Store: Littmann Learning](https://apps.apple.com/app/id1324485260); [3M news 2020](https://news.3m.com/2020-12-18-3M-TM-Littmann-R-Stethoscopes-and-eMurmur-R-Partner-to-Launch-New-Educational-Apps)

### Inferences
- The baseline med students expect is **anterior view, five classic areas named in full** ("Aortic", "Pulmonic", "Erb's point", "Tricuspid", "Mitral"), with the landmark (e.g. "2nd R ICS, RSB") nearby. "Apex" is used interchangeably with mitral in newer apps (Auscultify). A four-site layout without Erb's point is also common in teaching ("all 4 cardiac auscultation spots", per an SDN forum post: [SDN](https://forums.studentdoctor.net/threads/suck-at-cardiac-auscultation-how-to-suck-less.836558)).
- Position and chestpiece are conventionally **shown as fixed facts of the recording** ("Patient sitting · diaphragm"), not toggles. A case app can show them as a caption under the playing site without building a toggle.
- Easy Auscultation and Practical Clinical Skills share identical nav ("Home, Heart, Lungs, BP/Blood Pressure, ... Join, Sign in"), course lists, ICS wording and a "Rejoining the server... Retry / Resume" banner. They look like the same platform under two brands; this was not verified from an ownership statement.
- Lung views in newer apps add anterior lung fields and the back. A posterior view is becoming expected for lung cases, but front view alone is standard for heart.

### Gaps
- Exact marker visuals (dot vs labelled zone vs letter) on Easy Auscultation's torso: image only, text did not reveal it.
- Blaufuss site could not be fetched (connection reset), so its layout is undescribed here.
- Littmann Learning's in-app screens (whether a torso is used) were not described in the listing.

## Playback: tap behavior, looping, waveform, heart rate

### Takeaway
Web trainers pair each sound with a **waveform/phonocardiogram** and often a **cardiac animation**, with long **looping playback** in drill modes. Heart rate is shown in **titles** ("Exercise - Heart Rate 120") rather than as a live readout. Newer apps add spectrograms, slow-down (0.75×/0.5×), side-by-side compare, and press-and-hold-to-listen on a body map.

### Cited Findings
- Easy Auscultation lessons include a "Phonocardiogram" subsection (an amplitude waveform). The "Auscultation Repetition Training" page offers "looping playback for about two minutes". — [Easy Auscultation](https://www.easyauscultation.com/heart-sounds)
- Practical Clinical Skills lessons include "audio recording, dynamic waveform video, and a cardiac animation". Waveform images illustrate murmur shapes such as diamond (crescendo-decrescendo) and decrescendo. — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- Heart rate appears only in lesson titles, e.g. "Exercise - Heart Rate 120" and "Summation Gallop at 120 beats per minute". No rate display or control was found. — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs); [Easy Auscultation](https://www.easyauscultation.com/heart-sounds)
- UW: clicking an image button opens the raw MP3, so playback depends on the browser's native player. There is no in-page play/pause/volume. — [UW Demonstrations](https://depts.washington.edu/physdx/heart/demo.html)
- Littmann Learning shows "phonocardiograms and sound displays" and side-by-side comparison of healthy and abnormal findings. — [App Store: Littmann Learning](https://apps.apple.com/app/id1324485260)
- Auscultify: press-and-hold a site to hear its recording. v1.1 adds slow playback at 0.75× and 0.5× without changing pitch, plus a "Compare" mode for easily confused sounds side by side. Pro adds a Spectrogram mode. — [App Store: Auscultify](https://apps.apple.com/app/id6787730841)
- Murmur Master animates murmurs and lung sounds, including cardiac-cycle animations of valve motion. — [App Store: Murmur Master](https://apps.apple.com/app/id6501984609)
- Auscultation – Heart Sounds (RER MedApps, 2024–2025): a reviewer mentions "animated phonocardiograms". — [App Store](https://apps.apple.com/us/app/-/id6475718718)
- AccessMedicine's Auscultation Classroom lets students hear an abnormal sound while watching a graphic of the intracardiac abnormality. — [search summary via MedStudy/SDN results](https://explore.medstudy.com/blog/heart-auscultation)

### Inferences
- Students expect **continuous looping** while listening, because real auscultation means listening to many cycles. A forum tip recommends 10–15 beats per site ([SDN](https://forums.studentdoctor.net/threads/suck-at-cardiac-auscultation-how-to-suck-less.836558)). A single non-looping 3-second clip would feel odd.
- A phonocardiogram is expected **in the reveal/learning view**. Showing it during a blind quiz would give away timing (systolic vs diastolic), so hiding it until reveal fits convention.
- Tap-to-play (or press-and-hold) on the site itself, with no separate play button, is the newest convention (Auscultify). Older web trainers use a player per lesson.

### Gaps
- Whether Easy Auscultation auto-plays on load or needs a play button, and whether it shows a volume control: not stated in fetched text.
- No source showed an on-screen live BPM readout in any trainer.

## Case/quiz flow

### Takeaway
The standard quiz is **one sound per question, played "from an indicated thoracic location", then pick an answer, then immediate feedback, then next**. Quizzes run 8–25 questions, and scores are saved to a dashboard. Answers are mostly **diagnosis or sound names** (e.g. "Aortic stenosis", "S3"). Asking the student to locate the sound is rarer; it appears only in the newest apps ("Landmarks": place the sound on the correct site). No mainstream trainer found uses a multi-part case (finding, then location, then meaning).

### Cited Findings
- Easy Auscultation quizzes: "you will be presented with a sound from an indicated thoracic location", "select an answer and feedback will be displayed". Quizzes have "varying length from 8 to 25 questions". Quiz list: Fundamentals of Heart Sounds, Heart Sounds in Primary Care, S1–S4 Heart Sounds, Systolic and Diastolic Murmurs, Fundamentals of Lung Sounds, Intermediate Lung Sounds, Complex Conditions, Congenital Abnormalities. Course quizzes can be retaken and are best done after the course content. — [Easy Auscultation quiz start](https://www.easyauscultation.com/auscultation-quiz-start); [practice drill](https://easyauscultation.com/auscultation-practice-drill/250)
- Practical Clinical Skills: "Auscultation Quizzes" of graded difficulty, scores saved to a personal dashboard, certificates for enrolled users. One module (Carotid Bruit) uses a "Cases List" instead of a "Lesson List". — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- Blaufuss "Heart Sounds and Cardiac Arrhythmias" tutorial (per a MERLOT review): an interactive quiz tests identification of S1/S2, extra sounds, and systolic/diastolic murmurs in real patient recordings, with a carotid pulse animation. A separate Blaufuss 50-question exam uses video vignettes. — [MERLOT review](https://www.merlot.org/merlot/viewCompositeReview.htm?id=363317); [PMC6653769 (search summary)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6653769)
- Blaufuss Sound Builder (iOS) gives a differential diagnosis with each generated heart sound. — [ACOFP article](https://www.acofp.org/news-and-publications/journal/article-detail/vol-5-no-5-(2013)/apps-improving-cardiac-auscultation) (2013, older)
- Murmur Master has a **Quiz mode** (points, badges) and a **Test mode** (100+ questions, exam simulation, own pace, "detailed feedback"). It also suggests what to study based on performance. — [App Store: Murmur Master](https://apps.apple.com/app/id6501984609)
- Auscultify modes: Heart Sounds (identify murmurs/rhythms/extra sounds), Lung Sounds, **Screening** (normal vs abnormal triage), **Source Check** (heart, lung or both), Own Plan, and Pro-only **Landmarks** (place a sound on the correct site) and Decomposition. Short sessions with "instant feedback". — [App Store: Auscultify](https://apps.apple.com/app/id6787730841)
- Auscultation – Heart Sounds (RER MedApps): "randomized quizzes" with "instant feedback" and progress tracking. — [App Store](https://apps.apple.com/us/app/-/id6475718718)
- Littmann Learning: "self-paced learning and testing", with graduated modules from novice to advanced. The listing gives no question format. — [App Store: Littmann Learning](https://apps.apple.com/app/id1324485260)

### Inferences
- **Showing the site, then asking for the sound** is the norm ("sound from an indicated thoracic location"). **Asking where it is loudest** is uncommon and new, so the project's "where is it loudest" question is a differentiator. Tapping the diagram, as in Auscultify's Landmarks chest-wall map, is the newest precedent and fits better than a text list.
- Answers are usually named diagnoses or sound labels. Asking for descriptors (timing, shape, pitch) as a separate step is unusual in apps but matches how clinical teaching structures a murmur description. If used, it should be framed with familiar terms: systolic/diastolic, crescendo-decrescendo ("diamond"), holosystolic, early diastolic decrescendo.
- Multiple choice is near-certain as the answer format, but the number of options was not found in any source. Four or five options is a reasonable default, but unverified.

### Gaps
- Exact number of answer options and their visual layout in Easy Auscultation, Littmann, and Murmur Master quizzes.
- MurmurQuiz (Johns Hopkins) page returned 403, so its game structure is undescribed.
- Geeky Medics (403) could not be checked for a heart-sounds quiz format.

## Feedback/reveal

### Takeaway
Every trainer found gives **immediate feedback after each answer**, and the apps add points, badges, streaks and mastery maps. The exact reveal contents (explanation, phonocardiogram, best-heard-at site, radiation) could not be confirmed on any quiz screen. The lesson pages, which double as the reference reveal, show text, chestpiece location, patient position, waveform and animation.

### Cited Findings
- Easy Auscultation: "feedback will be displayed" after selecting an answer. Signed-in users' scores are saved to a dashboard, and a certificate requires completing lessons and the drill. — [Easy Auscultation quiz start](https://www.easyauscultation.com/auscultation-quiz-start); [search summary](https://www.easyauscultation.com)
- The Practical Clinical Skills reference guide entry for each sound lists text, sounds, chestpiece location, patient position, waveforms and cardiac animations. This is the "full answer" content set students see after study. — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- Murmur Master Test mode gives "detailed feedback". Quiz mode gives points and badges, and condition summaries cover signs, symptoms, pathophysiology, investigations and management. — [App Store: Murmur Master](https://apps.apple.com/app/id6501984609)
- Auscultify: instant feedback, plus a mastery map, accuracy trends, a daily goal ring (10/20/40 questions), streaks, recognition rate and "Sound of the Day". — [App Store: Auscultify](https://apps.apple.com/app/id6787730841)

### Inferences
- A reveal screen that matches student expectations would show: correct/incorrect for each answer, the named finding, **best heard at** (highlight the site on the diagram), radiation (e.g. AS to carotids, MR to axilla), position/manoeuvre that accentuates it, a phonocardiogram/shape sketch, and a one-line pathophysiology note ("what it means"). This mirrors the reference-guide fields above plus standard teaching (Merck notes mitral sounds accentuated in left lateral position: [Merck](https://merckmanuals.com/professional/cardiovascular-disorders/approach-to-the-cardiac-patient/cardiac-auscultation)).

### Gaps
- No exact feedback wording ("Correct!", "Incorrect – the answer is...") could be retrieved from any trainer.

## Visual style and terminology

### Takeaway
The legacy web trainers are **plain and clinical**: text-heavy course cards, numbered lesson lists, top nav, ads (PCS), and academic sidebars (UW). The 2024–2026 apps are **gamified** (badges, streaks, daily goals, mastery maps) and subscription-based.

### Cited Findings
- Easy Auscultation nav: "Home, Heart, Lungs, BP, Quiz, Terminology, Join, Sign in, Dashboard". Links include "Auscultation Quizzes", "Heart Sounds Reference Guide", "Heart Murmur Introduction" and "Auscultation Repetition Training". Course titles: Normal Heart Sounds, First Heart Sounds, Second Heart Sounds, Extra Heart Sounds (S3/S4), Systolic Murmurs, Diastolic Murmurs, Pediatric Referrals, Complex Conditions, Congenital Abnormalities, Sudden Death, Auscultation in Primary Care. — [Easy Auscultation](https://www.easyauscultation.com/heart-sounds)
- Practical Clinical Skills: course cards with title, description and a "Free" label; numbered "Lesson List"; ad blocks between sections; nav "Home, ECG, Heart, Lungs, Blood Pressure, ES, Join, Sign in". — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- UW uses headings "Description" / "Sounds" and item labels such as "Aortic stenosis (early)", "Split S2", "Pericardial rub (2 component)". "Benign murmur" is in bold. — [UW Demonstrations](https://depts.washington.edu/physdx/heart/demo.html)
- Littmann Learning: 4.9/5 (858 ratings). Subscriptions: Basic Monthly $8.99, Semester Pass $29.99, Annual Pass $49.99. Latest version 7.2.2. — [App Store](https://apps.apple.com/app/id1324485260)
- Forum consensus (SDN, not Reddit) recommends Blaufuss (free) and Easy Auscultation as go-to free sites, and "Heart Songs" (ACC, paid audio) for volume of examples. — [SDN thread](https://forums.studentdoctor.net/threads/heart-sounds-website.815641/); [ACC Heart Songs](https://www.acc.org/education-and-meetings/products-and-resources/heart-songs-5)

### Inferences
- Labels students find familiar: "Aortic area / Pulmonic area / Erb's point / Tricuspid area / Mitral area (apex)"; "Systolic murmurs / Diastolic murmurs / Extra heart sounds (S3/S4) / Rubs"; "Normal"; "Quiz"; "Reference guide". "Pulmonic" (not "pulmonary") is the US-trainer convention for the valve area.
- For a group-play phone app, a clinical look (white or neutral ground, plain sans-serif, colour used only for correct/incorrect and the active site) matches the trusted web trainers. Light gamification (score, streak) matches the newer apps without seeming unserious.

### Gaps
- Typography and colour palettes of the trainers could not be read from text fetches.
- Reddit r/medicalschool threads did not surface in search, so student preference data comes from SDN forums only.

## What students would expect and find odd if missing

### Takeaway
From the convergent features above: named valve areas with landmarks, looping playback, the recording's position and chestpiece stated, a waveform/phonocardiogram in the explanation, immediate per-question feedback, a "best heard at" location, and a way to replay or compare.

### Cited Findings
- Looping/repetition training is a dedicated feature on Easy Auscultation. — [Easy Auscultation](https://www.easyauscultation.com/heart-sounds)
- Position and chestpiece are recorded for every sound. — [Practical Clinical Skills](https://www.practicalclinicalskills.com/heart-sounds-murmurs)
- Side-by-side compare is in both Littmann Learning and Auscultify. — [Littmann](https://apps.apple.com/app/id1324485260); [Auscultify](https://apps.apple.com/app/id6787730841)
- Normal-vs-abnormal screening is offered as a quick mode in Auscultify. — [Auscultify](https://apps.apple.com/app/id6787730841)

### Inferences
- Likely to feel odd if missing: no replay/loop; no indication of patient position or chestpiece; no named sites (dots only, with no labels on reveal); no phonocardiogram or shape in the explanation; no "normal" option among the answers; no comparison with a normal heart at the same site.
- Probably fine to omit: an interactive bell/diaphragm toggle and a live heart-rate readout, since no mainstream trainer found offers them as controls.

### Gaps
- No usability study comparing these trainers' UIs head-to-head was retrievable (PMC articles were behind CAPTCHA).
