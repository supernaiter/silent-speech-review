# Triage: lip-reading-model-convert-silent-video-to-text (evaluation of 2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LipSyncNet's article is not in the collection and the publisher PDF is not retrievable; the 8.2% rests only on LipSyncLite Table VI ("LipSyncNet [11] 2 307,595,340 46.8h — 0.082"). The alternative 2.525% figure could not be confirmed either way, so the review now states a coincidence of values and makes no claim about LipSyncNet's own result. | Verdict s2; M12 heading and evidence; claims bullet renamed "Untraced result"; slots M12 choice; `short`; `prior_best`; verification_status |
| 2 | accept | SIFLip (arXiv 2506.07572, 2025-06, [concurrent]) Table 1: "SIFLip 20.55 32.16 0.79 6.23"; LipNet division (Sec. 4.1.1). Its published review reads the 6.23 as WER per the text. | Verdict s1; M06 and M12 State of the art; Appendix; slots M12 sota; `today`; refs (li2025siflip); M12 audit read entry and slug state_of_the_art |
| 3 | accept in part | Both values exceed 1.011% and 5.059%, so the outcome is decidable; the standing vocabulary has no "behind" label, so `at_publication` is "below the best" with the basis rewritten. | verdict.json standing; Verdict s1 |
| 4 | accept | LipSyncLite is [concurrent] and 8.2% is not a best prior value. | `prior_best` |
| 5 | accept | Renderer appends `matched`; field strings held the count too. | slots M06/M12 field |
| 6 | accept | Only "states the test partition or speaker condition" was labelled. | slots M12 field |
| 7 | accept | Target text: "(Bi-LSTM) or Transformer network", "(CTC) or Attention mechanisms". | M06 Usual approach |
| 8 | accept | Table 1 names Model-A to Model-E incl. "Ensemble Hybrid Model"; no row identified as the proposed network; none carries 96.7%. | M12 Usual approach |
| 9 | accept | LipNet Table 2 "Baseline-NoLM 6.7% 13 .6% 2.0% 5 .6%". | Verdict s5; M12 evidence |
| 10 | accept | "with source text" is a collection qualifier. | Verdict s4; M12 Usual approach (kept in Appendix) |
| 11 | accept | Sec. II: "detected using MTCNN or MediaPipe" vs "Dlib library". | slots M05; Internal consistency bullet |
| 12 | accept | Target reference [4] is Li et al. 2023 with LipSyncNet's page header attached. | M06 audit candidate detail; M12 audit decision basis; refs note |

Counts: 11 accepted, 1 accepted in part, 0 rejected.
