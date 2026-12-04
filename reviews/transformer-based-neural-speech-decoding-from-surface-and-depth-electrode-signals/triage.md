# Triage of the evaluation (2026-12-04)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | MiSTR Sec. 2.1.3: "we extract a proxy for the pitch (F0) using the Harvest algorithm"; "per-participant" not in its text. | M05 State of the art now marks MiSTR as not like-for-like; MiSTR removed from M06; notes s1 condition corrected, s5 added; M05 audit state_of_the_art removed (state_of_the_art_note); slots M05/M06 sota "–". |
| 2 | applied | [2] and [3] carry no surface-plus-depth design. | verdict.short rewritten; Verdict now limits MEG/fMRI precedent to M06 and M03 and gives the M05 reason separately. |
| 3 | applied | M03 audit: 370 = string_match_unique of a mention regex; usual design per_subject_model 90 of 379. | Body sentence removed; Appendix states "370 unique studies match its mention pattern (pattern match, all years, upper bound); usual design per-subject models, 90 of 379". |
| 4 | applied | pmc-11053081-als-ecog-synth: "previously available preprint posted on medRxiv on July 1, 2023"; Martin 2014 abstract "reconstruct spectrotemporal auditory features of self-generated overt speech"; Shigemi ICASSP 2023 in the target's reference list (Crossref 2023-06). | Population 15 -> 17 (surface ECoG 10, online 3); Shigemi named by citation, not classified; slots n/matched, audits and extra.json updated. 0-counts unchanged. |
| 5 | applied | M06 table usual_approach pids are 2026 papers. | All-years counts removed from body arguments; M06 Appendix gives period split (27 / 5 / 55 / 11); M05 85/55/46 removed. |
| 6 | applied | Brain2Word (fMRI, 2020-09) "all subjects except one". | M12 verdict now rests on the same any-signal boundary as M03/M06 (design matches a prior design); the synthesizer and shared words are stated as the limits; Brain2Word added to M12 read_fulltext. Verdict unchanged (standard). |
| 7 | applied | Berezutskaya 2022 is a listening study, excluded from the population. | Labelled as outside the population; M05 verdict now cites the clause "difference not supported well enough to call". Verdict unchanged. |
| 8 | applied | Sec. 3.4 (n3), Sec. 4 (t27). | Both caveats now credited to the authors in M05; removed from the Verdict as reviewer findings. |
| 9 | applied | Abstract "yielded comparable results (PCC = 0.837)", Sec. 3.5 "no statistically significant differences". | Parity claim reported first in M03; reviewer point limited to no equivalence test and no bearing on unseen users; Pooling bullet removed from "claims outrun". |
| 10 | applied | Full-text search of 106 later or undated intracranial-synthesis candidates: position-coding pattern 0; held-out-participant pattern 12, all read (reviews, EEG/MEG/whisper decoders, eLife 2026 with participant-specific adaptors). | M06 and M12 State-of-the-art lines now cite these counts (Appendix); stored as later_search in the M06 and M12 audits. |
| 11 | applied (a, b); rejected (c) | (a) Abstract "leave-one-out" vs Sec. 3.6 5-fold; (b) Sec. 3.3 39-participant grid 0.825/0.318/2.341 vs Sec. 3.2 0.825/0.309/2.341. (c) "43 unseen participants" is correct for the multi-subject model (20 + 23); the 22 + 19 applies only to the single-subject baseline. | Protocol and Numbers bullets; question on the Sec. 3.3 cohort. |
| 12 | applied | Sec. 4 full sentence (n12) and "these other prior works embed subject-specific layers" (n13); Défossez is the target's ref 11. | M03 quotes the claim in full, credits the acknowledgement with [2], and states the scope (within intracranial speech). |
| 13 | applied | Published M12/M06 state_of_the_art is the target's own preprint. | state_of_the_art_<slug> added to M12 and M06 (null with reason); published fields kept unchanged (append-only); published tally/ledger_tally restored where earlier runs had overwritten them. |
| 14 | applied | — | M06 text and table both without MiSTR ("–"). |
| 15 | applied | Folders isca-alradhi25_interspeech, pmc-12488916-* exist. | refs.json pid lists. |
| 16 | applied | c1–c21 belong to uncited 2025 papers. | Removed from notes.json; s1 corrected. |
| 17 | applied | — | "designs checked" and "published table, reused" removed from text and this review's audit fields ("published topic table, appended"; "design counts"). |
| 18 | applied | t39: seeds absent in Sec. 2.3, 3.5–3.6. | "no seeds are reported (Sec. 2.3)"; spread question removed (figures show per-participant points). |
| 19 | applied | Guenther 2009, Angrick 2021 closed loop, Angrick 2023 online. | M12 usual approach: 14 offline within-participant, 3 online. |
| 20 | applied | — | Sentence moved to "What the field needs next" (M03) as a design. |
| 21 | applied | — | M13 usual cell: "Clinical intracranial monitoring implants". |
| 22 | applied | bioRxiv posted 2024-03-14. | Cut-off 2023-09-14 in Appendix, audits, extra.json window. |
