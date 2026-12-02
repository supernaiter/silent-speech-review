# Triage of the evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | arXiv:1907.04975 Abstract "introducing artiﬁcial occlusions around the mouth region"; Fig. 3 caption, training and evaluation; absent from target references (af1, af2) | Verdict, M03 usual approach, M12 usual approach, Appendix M03/M12, verdict.short ("new for AVSR"), slots M03/M12 notes, refs afouras2019lips |
| 2 | applied | arXiv:2204.01725 Sec. 4 "random erasing" (kh1); LRWR CutOut (lw1); SVTS random erasing (sv1) | Verdict, M03 usual approach, Appendix same-group and M03 counterexamples, audit counts, refs egorov2021lrwr, mira2022svts |
| 3 | applied, in part | DPC-Net Table VI: occlusion -5 dB, AV-RelScore 11.3 / re-trained 10.8, DPC-Net 9.1 (dp1, dp2). The five-run row in Table VII is LRS2 -5 dB acoustic noise only (matches Table V, AD-AVSR 9.4), not occlusion, so it is not used as repetition for the occlusion result | M06 state of the art and table cell, M06 audit and extra.json; Appendix M06 notes the Table VII scope; AD-AVSR kept only in the Appendix, labelled as copying target numbers |
| 4 | applied | arXiv:2412.17129 Sec. IV-A: gain against audio-only WER at 0 dB, no occlusion; AVEC 6.1/4.4 dB (l6, l7) | M12 state of the art, table cell, audit, extra.json; l4 location corrected to Sec. IV-A |
| 5 | applied | arXiv:2504.18539 Sec. 1 and Table 1: unseen hands 6.1 vs CAV2vec 5.2; seen 5.9; pixelated 5.8 vs 5.1; LRS3 433 h; no LM; N-WER over four noise types (cv1-cv3) | M03 state of the art, table cell, M03 paragraph (relative-rise comparison with Auto-AVSR removed), audit, extra.json, refs kim2025cav2vec |
| 6 | applied | Seymour 2005 Sec. 5 "in either the audio or video streams" (se1); Yoshida 2010 Sec. 5.1: one-third/one-fifth resolution video with music noise to -5 dB at ASR test (yo1); its face-occlusion clip is shown for VAD only (Fig. 4, yo2), so lip occlusion in recognition tests stays 0 | M12 counts 7 degraded / 127 clean / 5 joint, slot M12 matched 127, citations, Appendix, refs note for Seymour 2005, refs yoshida2010two |
| 7 | applied | notes t33: no run count stated; train.py seeds by rank (k9) | Verdict, M06 paragraph, slots M06 note, verdict.json |
| 8 | applied | README "may be different" and "Please request us" (k1, k11); LRS2_audio_gen.py fixes a seed (k10) | Verdict cut to "never isolated" clause; M12 paragraph; verdict.short; slot M12 note |
| 9 | applied | github.com/ms-dot-k/AVSR commit 2a287f5: visual_corruption.py:9 draws from object_image_sr (k8); transforms.py:189 snr_levels -5..15 (k7) | M12 paragraph ("released code"), occluder question replaced by the 15/20 dB question, extra.json code and verification_status, notes k3 and target.read.code |
| 10 | applied | Eq. 1 with s in [0,1] gives weights 1..2; modality attention uses softmax (h2) | M06 paragraph |
| 11 | applied | target Sec. 4.2 LRW front-end init (t7); Ma 2021 LM 16.2 M words (m3) vs target six-corpus LM (t30) | Claims bullet 2 |
| 12 | superseded | AD-AVSR no longer used as state of the art (Finding 3) | Appendix M03 note on AD-AVSR |
| 13 | applied | audit hand check lists temporal modality masking | M03 usual approach, audit usual_approach design |
| 14 | applied | target Sec. 2.2 (t44) | M03 usual approach |
| 15 | rejected | optional; clause added then cut for the body limit; MWSP is not learned, so the five-design count is unchanged | none |
| 16 | applied | variability count is a pattern match | M12 paragraph, Appendix M12, audit counts |
| 17 | applied | arXiv:2001.01656 Abstract "modality fusion gates" (yg1); arXiv:2109.04894 Abstract reliability measures (yl1) | Appendix M06 design list |
| 18 | applied | notes l1 condition: pink noise 0 dB, a third of each word | M03 paragraph |
| 19 | applied | target Sec. 4.1 test sets; offline | row.json en fields via fill_row --en |

Counts: 17 applied (one in part), 1 superseded, 1 rejected. Verdicts unchanged: M03, M06, M12 standard.
