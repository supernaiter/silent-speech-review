# Triage: a-brain-to-text-framework-of-decoding-natural-tonal-sentences

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Feng et al. bioRxiv v1 2023-11-05 decodes Mandarin sentences from sEEG; it is [concurrent] and posted before the target. | Verdict first sentence, M07 verdict ("shared with the [concurrent]"), verdict.json short/standing, Feng reference note, M07 audit concurrent_decisions key, Appendix, linkedin.txt |
| 2 | accept | Qian 2025 Methods: "a fixed set of five sentences"; onsets from audio; task-trained 3-gram. Feng: 100 sentences, 407-monosyllable training, Common Crawl language model, 71.00% best participant. | Verdict, M07 State of the art, claims bullet on the language model, M07 next step, standing.today, linkedin.txt |
| 3 | accept | The preprint gives only per-participant WERs 25/21/21/14/18; the 21% mean is in the journal version. | Verdict now gives the 20% mean (reviewer calculation); standing.paper attributes 21% to the journal version |
| 4 | accept | 56% is on detected onsets (Fig. 3g); the paired comparison is 58% to 93% (Fig. 4c). | Verdict, M06 State of the art, linkedin.txt |
| 5 | accept | The text lists 93%/95% and 58%/51% for PA5 and the speaking participants without saying which is which. | Claims bullet no longer assigns the pairs; question to the authors added; verification_status |
| 6 | accept | Qian 2025: models "fine-tuned using the sentence task and applied for real-time sentence decoding"; tone accuracy reported only for single characters. | M06 State of the art |
| 7 | accept | The paper describes no configuration for the Liu baseline; the baseline is reported at 35% and 32%. | M06 evidence sentence |
| 8 | accept | Paper's words: "hyperparameter-optimization-free"; searches run on optimization blocks. | Verdict last sentence, claims bullet heading and text |
| 9 | accept in part | The gate counts 6,804 characters (under the cap), but the revisions add text, so the body was trimmed. | Body now 6,853 characters |
| 10 | accept | "intracranial 1" is a cross-cut. | Appendix M06: "of the six, intracranial 1" |
| 11 | accept | Follows from 1-5. | linkedin.txt rewritten |

Counts: 10 accepted, 1 accepted in part, 0 rejected.
