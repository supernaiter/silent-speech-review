# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The target cites Almajai et al. 2016 in Sec. 2.2 ("have only recently been applied to visual speech recognition [2]"); Crossref confirms doi:10.1109/ICASSP.2016.7472172, pp. 2722-2726. | Verdict and M06 now cite it as a same-group prior cited by the target; new reference with that note. |
| 2 | applied | Companion Table 3 lists 28.79/24.57 (CD-GMM SAT fMLLR) and 48.74/42.97 (DNN fMLLR, 440 ±5), equal to the target's Eigenlips phoneme rows; the companion reports 10-fold means (Sec. 6.2), bigrams on training-set text only (Sec. 5) and all 56 speakers seen in SD (Sec. 6). | M08 paragraph states the repeat and the companion's conditions; M12 text, M12 table note and the row limitations say the basis is stated only in the companion; questions narrowed to the viseme arm. |
| 3 | applied | 53.83% is a three-fold mean with sMBR and DAE features; 44.86% WER on the official split exceeds it under the 100 minus WER inference, so "led by" and the 10.86-point subtraction across protocols were wrong. | M08 state-of-the-art line now gives 53.83% as an example with its protocol; subtraction removed. |
| 4 | applied | Table 3 gives 4-gram 68.45% and guessing near 2% under every LM; LMs are learnt from training text (Sec. 5.3). | Verdict, M07 state of the art, table cell and the appended M07 state-of-the-art entry now use 68.45% with these conditions. |
| 5 | applied | Eigenlips phoneme gap widens in points (4.22 to 5.77) and narrows relatively (14.7% to 11.8%). | Verdict now says "in relative terms"; the bullet gives both measures. |
| 6 | applied | Same-group earlier unit or viseme-map studies: Bear et al. 2014, Bear et al. 2015 (two papers), Bear and Harvey 2016, the last cited by the target (two-pass training from visemes). | M08 usual approach and Appendix give the count of 4; Bear and Harvey 2016 added as a reference; appended M08 entry records the list. |
| 7 | applied | Howell et al. vary the grammar scale factor from zero with synthetic perfect features (Sec. 4.1.1); the 0 is a pattern count. | M07 usual approach now says 0 texts match the pattern and names Howell's scale sweep. |
| 8 | applied | Sec. 5.3 attributes lower phoneme unit accuracy to three times more classes. | Bullet now credits the authors and keeps only the missing chance levels as the finding. |
| 9 | applied | Howell et al.: "The grammar-scale factor was optimised to give the best results." | M07 sentence now says Howell also tuned the scale; the contrast is limited to LM text. |
| 10 | rejected | The finding concerns a different published review; this review already gives pp. 3510-3514. | No change here. |
| 11 | applied | Koumparoulis et al. decode with a WFST and a bigram developed on the training set (Sec. 4.1). | M06 state-of-the-art line names the training-text bigram. |
| 12 | applied | A WER is not on the M12 step; three-fold means with standard errors are. | M12 table cell changed. |
| 13 | applied | The speaker-dependent pattern also matches "unseen speaker" wording. | M12 usual approach and Appendix label 54 as an upper bound that includes that wording; appended M12 entry notes it. |
| 14 | applied | Full clause ends "in a pronunciation dictionary"; the authors' evidence is the homophone counts in Sec. 3 and Fig. 4. | Bullet quotes the full clause and cites Sec. 3 and Fig. 4. |
| 15 | applied | Best SI viseme 44.61% is CD-GMM+SAT (Table 3). | Bullet now says CD-GMM+SAT. |
| 16 | applied | Sec. 2.4 keeps the scale with the lowest WER after rescoring. | Verdict says the scale was picked on the reported results. |
| 17 | partly applied | Bear and Harvey 2019 report word correctness (confirmed). The unlabelled-hours figure for the LRS3 result was not added. | M08 line now says "word correctness"; LRS3 clause shortened. |
| 18 | applied | Interspeech 2017 ran in August; no count changes. | Cutoff wording in the appended dated-count entries now says ISCA venues by event month where checked. |
| 19 | applied | Reference 5 title ended "?.". | Reference list now ends the title at the question mark. |
| 20 | applied | 150 appeared twice in the M06 cell. | M06 table cell shortened. |

Totals: 18 applied, 1 partly applied, 1 rejected.
