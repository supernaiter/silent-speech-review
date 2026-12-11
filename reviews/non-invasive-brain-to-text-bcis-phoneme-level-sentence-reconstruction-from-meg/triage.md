# Triage: non-invasive-brain-to-text-bcis-phoneme-level-sentence-reconstruction-from-meg

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Brain-free controls confirmed at the passage in NeuSpeech 2024 (Sec. 3.3), MAD 2024 (Sec. 4), Wang 2023 (Methods, LM-only null sequences) and Unlocking 2025 (Table 3 noise inputs); none in the other 8 of the 12 prior language-output studies. The missing control bears on "well above chance" (Sec. 3) and the abstract's "recoverable phoneme-level information". | New M12 audit (8 of 12 none, 4 with control); M12 verdict behind; new M12 section; Verdict sentence 4; slots M12; short; Appendix |
| 2 | accept | Methods say only "random phoneme decoding"; Fig. 3C legend says "Random phoneme permutations". | "uniform" removed from Verdict and text; question on null generation added; verification_status |
| 3 | accept | Table 1 low beta vs alpha: 3.3, 1.6, 1.9, 0.6 PER points. | Claims bullet now "0.6 to 3.3 ... across the four cells" |
| 4 | accept | Rule: ahead by design not withheld for a missing ablation; standard rests on the cross-signal precedents [Willett 2023, Moses 2016]. | M06 verdict sentence rewritten |
| 5 | accept | Unlocking Table 3, LibriBrain: real +fill CER .69, noise-input +fill .75, random selection .87. | Standing comparator (Verdict, verdict.json basis), M06 state of the art, M12 state of the art, audits |
| 6 | accept | Sec. 1: "do not produce continuous, verbatim sentence transcriptions"; MAD and Unlocking produce sentence text and are not in the reference list. | First claims bullet |
| 7 | accept | Fig. 4 caption WER 0.804 "across all sentences" vs Table 2 84.6/81.3 (all) and 80.4 (short, LM-only). | Question for the authors |
| 8 | accept in part | 6412 all and 3045 short per participant (Table 1); the 9,204 question is left out for length. | M06 text |
| 9 | accept | The paper's "LM-only decoder" is the 5-gram output. | M07 text: "no run of the language stage without brain input" |
| 10 | accept | Krishna 2020 Table 2: 75.24, 74.83, 73.71, 77.17 WER, random splits of 9 unique sentences. | Verdict and verdict.json basis: "73.7% to 77.2% WER on nine EEG sentences repeated across training and test" |
| 11 | accept | Counts are main decoder designs; CTC appears as a baseline in Krishna 2020a, NeuGPT and MAD. | Appendix and audit tier_detail |

Counts: 10 accepted, 1 accepted in part, 0 rejected. The SNR-generalization and empirical-operating-point remarks were removed to keep the body under 7,000 characters.
