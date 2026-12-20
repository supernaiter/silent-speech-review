## lipdiffuser (2026-11-23, prep.done)
- Reader read Table "Input" column dash as a minus sign (DNSMOS -3.56); value/unit merges ("15; -10").
- Plan needed target quotes the reader never extracted (metric definitions, enrollment/reference protocol, training-data enhancement, missing ablations).
- Selection left every sota_proposal null and missed the closest uncited prior (Kefalas 2023) for the changed M02 design.
- M02 topic pattern weak (4 matches, recall 0) even after widen; M11 topic irrelevant; M13 usual approach from n=1.
## naturall2s (2026-11-23, prep.done; plan made before the slot-boundary prompt fix)
- Slots wrong: joint end-to-end training put in M01 (is M06); use-time speaker reference put in M04 (is M07).
- M11 topic population spanned all signal types (413) against a lip-to-speech inclusion rule: pattern not restricted to the task population.
- Baseline rows in notes used system names as paper ids, so verify_quotes skipped them.
- Selection missed deciding priors for a "first" claim (earlier jointly trained waveform systems); proposed a [concurrent] paper as SOTA.
- A read comparator was not a deciding prior (budget waste).
## lta-l2s (2026-11-23, prep.done)
- An audit listed in plan.draft.json was never built (M02); prep.done warnings were empty despite 3 broken topics.
- Pattern matched the keyword across every modality (42 studies, "cross-lingual"): topics need the task population (e.g. video-to-speech, non-English visual speech) as the base, then design patterns.
- Sparse-slot warning (needs --design-regex) appeared in tallies.txt but was not acted on or surfaced.
- Selected a later, different-task comparator (FlowW2N, 2026-03); missed the only other same-dataset study (FA-GAN) and the closest prior design (V2SFlow, only in already_read); left a deciding ablation row out of notes.
- Target's own baseline values labelled role "sota"; sota_proposal all null again.
- slot_candidates sota labels can carry Japanese ledger text: scrub.
