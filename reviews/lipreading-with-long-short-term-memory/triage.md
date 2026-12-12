# Triage: lipreading-with-long-short-term-memory

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Chung et al. Sec. 5.4: "The evaluation follows the standard protocol of [39] and [2]" with 255 test utterances per speaker; the target's test sets are 255 word clips per speaker (Sec. 3). The split is not shown to be the target's. | Verdict, State of the art, cross-task bullet, M04 next-step item, verdict.json standing, reference note, audit state_of_the_art (slug key), linkedin.txt |
| 2 | accept | Audit studies: 84 HMM-family, 82 with hand-crafted or shape features (Noda 2014 and 2015 learn CNN features). slots.json and the JSON topics held an older 117/83 state. | Verdict, Usual approach, Appendix, slots.json (n 120, matched 84), table cell, extra.json and the row JSON, audit usual_approach and design_counts (slug keys) |
| 3 | accept | The Tsunekawa et al. 2004 abstract gives no front end. | Verdict, M06 evidence, Appendix ("0 of 119 with a stated front end"; gated recurrent 0 of 120), audit note, linkedin.txt |
| 4 | accept | The r3 quote does not contain the HMM comparison. | "level with an HMM" removed |
| 5 | accept | Wand et al. 2018 Table 3, evaluation speakers: 83.0% ± 4.5% video only (notes w7, w8). | Verdict, State of the art, short, standing.today, audit, linkedin.txt |
| 6 | accept | Abdelaziz and Kolossa 2014 Sec. 5: "The single-modality word HMMs are speaker-dependent, linear models." (notes a6) | Open item removed; Usual approach and Missing-HMM bullet now say speaker-dependent word HMMs |
| 7 | accept | Target Sec. 3: "values in the complete dataset were standardized" (notes t63). | Question removed; Preprocessing bullet restored |
| 8 | accept | (a) Sec. 6, "not described in this paper" (t42); (b) the MS-TDNN is not cited by the target (t61) and Sec. 1 claims removal of manual features; (c) five test clips per word and no seeds (t15, t46). | CNN bullet; MS-TDNN clause in M06; Speakers bullet and M12 table cell |
| 9 | accept | Duchnowski et al.: one male speaker, spelled letters, audio-visual system (u6, u7). | M06 evidence sentence |

Counts: 9 accepted, 0 accepted in part, 0 rejected.
