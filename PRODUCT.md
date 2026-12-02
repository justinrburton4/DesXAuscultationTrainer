# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Medical and nursing students learning heart and lung auscultation, and the clinicians who teach them. They use it in three
settings, and every mode must work in all of them (confirmed 2026-12-01):
- **Group at the poster:** 2–6 students share one phone at a printed torso poster with NFC stickers, tap stickers to listen,
  and discuss. A facilitator is optional.
- **Solo self-study:** one student on their own phone, with or without the poster.
- **Instructor-led class:** an instructor drives from a phone or projector while the class listens and answers aloud.

## Product Purpose

Teach students to recognize auscultation findings, localize them (where a finding is loudest), and interpret them, using
**real recordings only**. Modes: Explore (hear any finding at any site), Case (an unnamed patient to examine), Quiz (planned),
and clinical vignettes (a patient story, then examine, answer and reveal). Success: students can name the finding, say where
it is best heard, and say what it means, as in an OSCE.

## Positioning

Every sound at every site is a real recording made at or near that site, and the app says so. Nothing is simulated, so a faded
site is better than an invented sound. Commercial trainers and manikins assign sounds to sites by convention. Asking "where is
it loudest?" is rare among apps.

## Operating Context

- A static website (`/v2/`) opened from NFC stickers. iPhone opens a new tab per tag, so state lives in `localStorage`.
- Shared phones are passed around, so the screen must hide answers until Reveal: no case names, waveforms or diagnosis-dependent dimming.
- Teaching follows manikin labs and OSCEs: history first, predict, listen, localize, interpret, reveal
  (`reports/Auscultation trainer UX conventions.md`).

## Capabilities and Constraints

- Plain static HTML/CSS/JS, no build step or framework. Data in JSON (`v2/clips.json`, `sites.json`, `cases.json`,
  `findings.json`, `vignettes.json`), built by `build_v2.py`.
- 5 heart sites (Aortic, Pulmonic, Erb's point, Tricuspid, Mitral) and 11 anterior lung sites. Erb's point has no recordings.
- Vignettes are tied to one real recorded patient. The stories are fictional and drafted for clinician review. Heart rate and
  rhythm come from the recording, not the story.
- Terminology: timing-based murmur names, "best heard at", with UK/US dual labels where they differ.
- Undecided: scoring beyond a light counter, lung vignettes (waiting for data), and the native-app wrapper.

## Brand Commitments

DesX / BYU context: DesX orange accent (`#E26314`) and BYU navy, Proxima Nova with Figtree as the free fallback, as in
`v2/index.html`.

## Evidence on Hand

Datasets credited on `v2/attributions.html` (BMD-HS, CirCor, HF_Lung_V1, ICBHI 2017, HLS-CMDS). 11 draft vignettes in
`v2/vignettes.json`. Tester feedback in `docs/FEEDBACK.md`. No outcome data or testimonials exist yet: don't fabricate any.

## Product Principles

1. Real recordings only. A gap is shown as a gap.
2. Never leak the answer before Reveal.
3. The same patient sounds the same every time you come back to a site.
4. Works for a group, a solo learner, and a class, with answers optional and Reveal always available.
5. Clinical, calm and legible. Color marks state, not decoration.

## Accessibility & Inclusion

Used on phones in bright rooms and on projectors: large tap targets, high contrast, readable at a distance, light and dark themes.
Audio is the core content, so every audio state must also be shown visually.
