# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | The UEA thesis (eprint 69215, first public 2018-11, [concurrent]) states "a mean of 59.42% measured via three-fold cross-validation on the speaker independent setting" (Abstract). Sec. 8.4 and Table 8.6 show the gain over 53.83% comes from removing the sentence-end silence phone located "from the acoustic forced alignment", in training and test, so the result uses audio-derived trimming. It is not a video-only result under the target's condition and does not replace the official-split anchor. Table 8.6 also confirms word accuracy = 100 minus error (53.83 vs 46.17). The Appendix rule already excludes theses only when they report no new TCD-TIMIT recogniser; the thesis is now included. | Verdict; standing.today; Appendix population (17 studies, 4 concurrent); M06/M07 concurrent counts; audits (study labels, decision); refs; notes h1-h4; extra.json |
| 2 | accept | The fold-mismatch standard applies to the official-split comparison too. | Verdict ("level with the target on different folds", 55.14%); standing.today and basis |
| 3 | accept | 2017 Sec. 3: "Only the lowest word error rates after LM re-scoring are used", in addition to the best (eighth) sMBR iteration. | Verdict; M06 paragraph; standing.basis |
| 4 | accept | Audit: learned front end 0 of 6; LDA+fMLLR DNN-HMM 4 of 6. | Verdict wording |
| 5 | accept | 2017 Sec. 3: "we use only text provided in the training set". The bigram headline carries the same exposure; LipSound2's out-of-domain LM is not like-for-like; recall marked as the reviewer's reading. | M07 paragraph; M07 state-of-the-art line; Verdict ("more likely") |
| 6 | accept | Sterpu 2020: "This can likely be attributed to ..."; audio and audio-visual systems. | M07 paragraph; note q4 |
| 7 | accept | Table 1 lists 5,488 sentences = 98 x 56 volunteers (39 + 17). | M07 paragraph (calc marked); note t29 |
| 8 | accept | Slot denominator set to 2 word-level prior studies. | slots M07 (n 2, matched 2) |
| 9 | accept | LipSound2 adds external pretraining and an out-of-domain LM. | slots M07 sota now 44.86% [Koumparoulis 2020]; M07 audit state of the art for this review |
| 10 | accept | Ngiam Fig. 3: "the model learns to reconstruct both modalities given only video as the input"; target ref. 15 is Paleček 2014. | M06 paragraph; note n2 |
