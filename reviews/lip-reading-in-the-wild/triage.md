# Triage: Lip Reading in the Wild (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Koller et al. 2015 Sec. 4: "190 TV broadcasts of weather forecast recorded on German public TV", 7 interpreters; Sec. 5: 12 reduced viseme classes (author PDF). | M11 Usual approach (130 of 131), Verdict, slots M11 note and n, M11 audit design and counts, Appendix |
| 2 | accepted in part | Koller Sec. 1 uses spoken-language transcripts supplied with the corpus (manually corrected), not subtitles; Pfister et al. 2013 abstract uses BBC subtitles as weak supervision for sign language (same group). No earlier lip reader used subtitle-aligned labels, so "ahead" stays as a first demonstration for lip reading, with the same-group sign-language prior named. Buehler 2009 noted in the audit, not cited. | M02 section, Verdict wording, M02 audit notes and design counts, refs |
| 3 | accepted | Slot n set to the design denominators (131, 131, 120) and to null where matched is null; M06 count labelled as the complement of 19 keyword matches. | slots.json, Appendix |
| 4 | accepted | WAS Sec. 5.3 fine-tunes a sentence model to the 500 classes. | Verdict, standing.today |
| 5 | accepted | SwinLip Table 9 marks SyncVSR as using audio data. | Verdict, M11 state of the art, standing.today and basis (90.67% without audio added) |
| 6 | accepted | SwinLip replaces the ResNet-18 encoder. | M06 state of the art |
| 7 | accepted | Vocabulary is in the Sec. 2.1 text. | M11 location; notes p1b |
| 8 | accepted | Koller fine-tunes a deep CNN on mouth images across signers. | M06 Usual approach, M06 audit |
| 9 | accepted | Minimum 40 and fixed 50 conflict only if some words fall below 50. | Bullet removed; turned into a question for the authors |
