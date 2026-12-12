# Triage: linguistic-representation-of-vowels-in-speech-imagery-eeg

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | §2.4 and Author contributions name the labellers but never state whether they knew the cued syllable. The M11 verdict stays behind because the condition it fails (segment fixed by the protocol, not by inspecting the EEG) holds whatever the labellers knew; blinding is now an unreported item. | short, Verdict, M11 text, M11 slot note, standing basis |
| 2 | accepted | Sarmiento 2021 Abstract/Sec. 4.1: "65.62% for BD1 database and 85.66% for BD2 database" (within participants, random window split); prior and on fixed windows of the cued period. | M06 State of the art, M06 slot cell, M06 audit slug keys, notes p10 |
| 3 | accepted | Carvalho 2024 Methods: "training and validation are implemented with all but one participant" (leave-one-participant-out, not pooled). The today field now keeps 62.76% as the best held-out-participant result. | Verdict, standing.today, notes s1/s4, M12 audit today key |
| 4 | accepted | §2.5 "from all samples" does not say whether this was done per fold; the labelling of every participant is established (§2.4). | Verdict, M12 text now conditional |
| 5 | accepted | Table 2 gives no chance level; /a/ is 65 of 285 samples (§3.2), so the majority class is 22.8%. | Verdict (calc), notes t28 |
| 6 | accepted in part | Removed "three read"; the M12 verdict line now names what the priors do. Naming the yardstick as best comparable work is a skill requirement; the line was rewritten to name the priors instead. | M11 and M12 verdict lines |
| 7 | accepted | §3.2 "1425 × 1 = 1425 samples for testing" against 285 per participant. | M12 text, Questions |
| 8 | accepted | SOTA cells now state the condition "fixed cued-period windows". | slots M06, M12 |
| 9 | accepted | 9 + 1 pooled (Simistira Liwicki 2022) + 1 held out = 11; counting rule (strictest split) added to the Appendix and the audit. | M12 Usual approach, Appendix, M12 audit |
| 10 | accepted | arXiv 1911.04255 is Singh and Gumaste (paper header). | Appendix |

Counts: 9 accepted, 1 accepted in part, 0 rejected.
