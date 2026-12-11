# Triage: An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech

Evaluation: an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech.eval.md (9 findings). Result: 7 accepted, 2 accepted in part, 0 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv 2411.18266 v1 published 2024-11-27 (arXiv API); the collection holds it; the abstract reports five stroke patients with dysarthria | refs.json first_public 2024-11-27 and arXiv id (no [concurrent] label); Aphasia bullet reworded as an earlier system that the scarf neither cites nor matches with patients; notes c1 role prior |
| 2 | accepted | arXiv 2311.15683 Abstract: "maintaining a high accuracy of 95.25% for a lexicon of 20 words from 3 participants"; first public 2023-11; production mode and split are not stated in that paper | Verdict sentence 1, verdict.json standing (task, prior_best, today, basis) and short; label kept "no shared measure" with a basis naming the neck-worn textile prior; ref tang2024textile added; notes p11, p12; audit read_fulltext prior |
| 3 | accepted | Jellyman et al., EUSIPCO 2008 (publisher PDF, sha256 4b2d98cf...): "The sensors are pointed toward the throat"; "word accuracies of 77% are achieved using GEMS signals alone" (speaker-dependent, voiced digits) | Verdict sentence 2 and M05 section: ahead rests only on the guided surface wave along a garment; population 17 with 1 aimed at the throat (audit slug-suffixed keys, Appendix, slots M05, extra.json); ref jellyman2008gems; notes p14 |
| 4 | accepted | Supplementary Table 2: per-subject anti-EMI means 36.50, 35.80, 35.71, 36.77, 37.13 dB; per-EMI-level means 46.05 to 26.49 dB | Verdict sentence 4 replaced; claims bullet keeps the 2.63 factor; notes s15 |
| 5 | accepted in part | The stated bound is valid: per class F1 <= 2R/(1+R) when precision <= 1, and by concavity mean F1 <= 2A/(1+A) = 94.7% at accuracy A = 0.90 with balanced classes, so "cannot exceed 94.7%" holds (a tighter bound may exist; the conclusion is the same). The point that Supplementary Fig. 26b does not name its task is correct | "task unnamed" added to the bullet and to the question; notes s16; the 94.7% bound kept |
| 6 | accepted | Methods: "The person photographed in Supplementary Figs. 21, 22, and 29 is one of the authors"; the paper discloses this itself | Verdict sentence 5 reworded without scare quotes, crediting Methods |
| 7 | accepted | Ferreira 2022 Methods: "speakers were asked to speak at a normal rhythm" | M05 State of the art: "13 words spoken aloud"; Ferreira removed from the standing (its task is silent); notes p13 |
| 8 | accepted | The section itself says the gap has no sign | slots M05 sota set to "–" |
| 9 | accepted in part | 7,329 is the whole-collection sensor-slot total; the gate requires a slot-filled count in the Appendix | Appendix labels it "papers with any sensor entry, not topic-specific" |

Gates after triage: check_review 0 FAIL, 1 WARN (read budget: 9 papers besides the target, including the reused topic table's reads); verify_quotes 42 found, 0 missing; audit_tally passes (run without --write). Body 6,871 characters.
