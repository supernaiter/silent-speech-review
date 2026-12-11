# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Cox et al. 2008 Sec. 3: results are for "mouth-only AAMs", best of 40 state/mixture configurations per speaker (Table 1, Fig. 3); the target tracks full faces (Sec. 2). Same corpus and seven-fold split only. | Verdict first sentence; standing.prior_best and basis; M08 table cell |
| 2 | accept in part | Goldschen et al. 1994 clustered one talker's 56 phone HMMs into 35 visemes by HMM similarity (Werda et al. 2007 Sec. 2; Fernandez-Lopez and Sukno 2017 Sec. 2). The difference from the target is narrow (mutual-confusion grouping, four talkers), and Hazen 2004 is characterised only from Cappelletta and Harte. M03 lowered from ahead to standard; Goldschen and Hazen named; absence bounded to the 112. | Verdict; M03 section; slots M03; Appendix M03 entry; audits |
| 3 | accept | Pei, Kim and Zha 2013 (ICCV, open-access PDF) Table 2: 91.8% subject-dependent on AVLetters2 (criterion I), 60% of trajectories for training; Table 4 lists Cox at 89.4%. | Verdict first sentence; standing; refs |
| 4 | accept in part | Lee vowels' Table 3 value is the mean over pairings. In Fig. 3 the best pairing (Lee vowels with Jeffers consonants) is about 42%, not 36-37% as suggested. | Verdict; standing.paper; short (about 42% vs 83-92%) |
| 5 | accept | Bear and Harvey 2018 Sec. 6.1.1 introduces Table 12 as differences, so its values are ambiguous. The 2018 numbers are dropped from the standing; "today" is now the best speaker-dependent AVLetters2 result, with the later AVLetters2 decoders given design labels in the Appendix. | Verdict; standing.today; Appendix |
| 6 | accept | Fernandez-Lopez and Sukno 2017 build a pooled vocabulary by minimising pair-wise confusion. | M03 State of the art; Appendix [Later] |
| 7 | accept | Sec. 4: "Lee[17] and Hazen [4] are the best consonants by a margin above the mean". Bear and Harvey 2017 keep Lee best for isolated words. | M08 section; Verdict ("on continuous speech" kept) |
| 8 | accept | Repeated phonemes found in 6 of 16 maps: tight mixed Talkers 3 and 4; loose mixed Talker 1; loose split Talkers 1, 3 and 4. | Claims bullet |
| 9 | accept | Checked design counts over 112 are now labelled as confirmed (checked design); 17 of 110 is stated as a main-text count. | slots M03/M08 matched_tier; M08 Usual approach line |
| 10 | accept | The M08 cell named a 2008 accuracy fraction as the state of the art. It is now "–", and the standing stays in the Verdict. | slots M08 sota |

Counts: 8 accepted, 2 accepted in part, 0 rejected.
