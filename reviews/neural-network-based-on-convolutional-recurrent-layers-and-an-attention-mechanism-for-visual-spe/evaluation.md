Evaluator: a language model separate from the writer

# Evaluation: Makar and Vashkevich 2026 (bguir-2026-makarvsr)

Checked against: the target's source text (Doklady BGUIR PDF, v1); Petridis et al. arXiv 1904.01954v4 (Sec. 5.1, 5.2, Table 4, Sec. 6); Cox et al. AVSP 2008 (Sec. 3, Table 2); Hu, Li, Lu CVPR 2016 (CVF open-access PDF, Sec. 4.1, 4.3, 4.4, Table 2); Bear et al. FAAVSP 2015 (arXiv 1710.01122); a keyword scan over every source text in the collection, also covering the spaced spelling "A VLetters2"; Crossref and the arXiv API for the identifiers; a web search for later AVLetters2 speaker-independent results.

## Results of the checks the caller asked for

- **Standing, metric direction:** every figure involved (14.3, 36.8, 31.2, 25.9, 8.3, 0.21, 0.083) is classification accuracy, so higher is better. "Below" is used correctly.
- **Is Petridis still the best?** Yes. No later AVLetters2 speaker-held-out result is in the collection or turned up in the web search. The 36.8% mean (42.6% max) still stands.
- **Hu 2016, Frisky 2015 and Cox 2008 values:** the values are correct as listed (31.2, 25.9, 8.3 in Petridis Table 4, all in the "Max" column; Cox Sec. 3 gives 0.21). They are **not** on the identical split, however (finding 1).
- **Cox misquote:** "8.0" matches no figure in Cox et al., so calling it a misquote is fair. The Verdict's conclusion goes further than the evidence supports (finding 2).
- **Difference-frame rebuttal:** correct. Petridis Table 4 reads: Raw Image 36.8 (2.9); Diff Image 28.9 (2.0); Raw + Diff 35.0 (1.6). The target attributes the 36.8% to a model fed "both the current frame and the difference frame" (Experiments). That is wrong.
- **M06 `behind`:** fair. The matched comparator, Petridis, was read; the gap is 22.5 points, against an s.d. of 2.9 over ten runs. Cox (read) and Hu 2016 also score higher, even though both train on more speakers. The wording of the comparability statement needs fixing (finding 1).
- **First public date 2026-03:** correct. Crossref gives published-online 2026-03-04. The paper was received 12.10.2025 and accepted 23.12.2025. There is no preprint, so the prior/concurrent/later windows are right.
- **Other numbers:** 22.5, 22.5/2.9 ≈ 7.8, 36.8/14.3 ≈ 2.6, 6.3/8.0 ≈ 79%, and the Table 2 mean (0.0669, 0.0495, 0.132, 0.044, 0.121) = 0.083 all check out. Fold range 3.9–31.9, chance ≈3.85%, the Conclusion items 3–4 attributions, and the mean-image subtraction and z-normalization in Sec. 5.2 all match the sources.
- **Format:** body (Verdict to Appendix) is 6,936 characters. No pipeline wording appears before the Appendix. `short` has no slot codes. M12 is not raised. Only M06 carries a state-of-the-art cell.
- **Citations:** all DOIs and arXiv ids match their titles, venues and years (Petridis 2020 PRL 131:421-427; Chung CVPR 2017 3444-3453; Pei ICCV 2013 129-136; Frisky ICCST 2015 315-319; Hu CVPR 2016 3574-3582; Ait Khayi MMC 2025 12:90-100; arXiv 1810.03414, 1611.05358, 1904.01954).

## Findings

1. **major — the protocol is mislabelled as identical for all four earlier results.**
   - **Text at fault:**
     - Verdict: "all four earlier systems evaluated on this protocol score higher".
     - M06: "Four earlier results on the five-fold speaker-held-out protocol exceed 14.3%".
     - verdict.json `standing.basis`: "Petridis et al. Table 4, which uses the same split and lists 31.2% [@hu2016temporal] and 25.9% [@frisky2015lip]".
     - Appendix: "On the five-fold speaker-held-out protocol 4 of 12".
   - **Evidence:**
     - Only Petridis uses three training speakers, one validation speaker and one test speaker (Sec. 5.1).
     - Cox et al. train on four speakers and test on the fifth. They have no validation speaker, and they report "the best performing classifier settings" across folds (Sec. 3).
     - Hu et al. 2016, Sec. 4.1: "Similar with [6], letters spoken by four people are for training and the rest one is for testing." Their visual encoder is also initialised from a multimodal audio-visual autoencoder (Sec. 4.3: "initialized ... from MDAE"). That is audio used in pretraining. The review excludes Hu 2018 [5] from the standing for exactly this reason ("audio in training"), so it applies its own standing definition inconsistently.
     - Frisky 2015's split is known only from Petridis's listing.
     - Petridis puts all three older figures in the "Max" column, not the mean.
   - **Fix:**
     - Name the same-split comparator as Petridis alone.
     - Describe Cox (0.21) and Hu 2016 (31.2) as the same five-speaker, leave-one-speaker-out design with four training speakers. Name Hu's audio-visual initialisation.
     - Say Frisky's 25.9 is "as listed by Petridis et al.".
     - Note that the three older values are maxima.
     - Keep `behind`. The rule is still met: one matched comparator (read) with a gap of about 8 s.d., plus Cox and Hu, which both had more training data and still score higher. State this in the text.
     - Update `standing.basis` and the Appendix label "4 of 12" to say "1 on the identical split, 3 on the leave-one-speaker-out design".

2. **major — the Verdict's Cox conclusion overstates the case.**
   - **Text at fault:** "The claimed gain over the corpus authors does not hold: the paper credits them with 8.0%, while their own text gives 0.21 speaker-independent [[4]]."
   - **Evidence:** Cox et al. give two speaker-independent visual figures:
     - Sec. 3: 0.21 (s.e. 0.05). This is the "maximum mean accuracy" for "the best performing classifier settings", chosen across configurations.
     - Table 2: a held-out-speaker column averaging 0.083 (MLLR row aside). Petridis lists this as 8.3.

     The target's 14.3% beats the second figure and loses to the first. The body ("Where the claims outrun the evidence") states both figures correctly. The Verdict cites only the figure that reverses the claim.
   - **Fix:** "The claimed gain over the corpus authors rests on a figure, 8.0%, that appears nowhere in their paper. Against their best speaker-independent mean (0.21) the gain reverses; only against the held-out column of their Table 2 (0.083) does it survive." Mirror this in `verdict.json` `position`. `short` ("rests on a misquoted baseline") can stay.

3. **minor — the behind/standing judgement partly rests on two papers the writer did not read.**
   - **Text at fault:**
     - M06: "25.9% ... [[8]], 31.2% ... [[9]] ... as listed in Table 4 of [[2]]".
     - Appendix: "Read: [[2]], [[4]], [[5]], [[3]], [[7]]".
   - **Evidence:** Hu 2016 is open access at CVF and readable. Reading it changes the protocol description (finding 1). Frisky 2015 remains second-hand.
   - **Fix:** Read Hu 2016 (CVF open-access PDF, Sec. 4.1, Table 2), add it to "Read", and label Frisky as listed by Petridis et al.

4. **minor — an AVLetters2 speaker-independent figure is missed.**
   - **Text at fault:** the audit labels Bear et al. 2015 (isca-bear15b_avsp / arXiv 1710.01122) as "speaker-dependent classifiers"; the review cites no other cross-speaker figure.
   - **Evidence:** Hu et al. 2016, Table 2 lists "AAM [2] V 15.2" on AVLetters2 as a speaker-independent visual baseline. Their [2] is Bear, Cox and Harvey 2015, which tests single-speaker-trained HMMs on the other speakers and reports word correctness.
   - **Fix:** In the Appendix, list Bear 2015 as excluded from the standing for metric (correctness) and training regime (one training speaker), noting Hu's 15.2. Do not use it as an anchor.

5. **minor — the Appendix keyword set misses the spaced spelling of the corpus name.**
   - **Text at fault:** "Keyword scan over every source text ... avletters 2, avletters-2, avl2" and "28 candidate studies ... each decided".
   - **Evidence:** PDF extraction often yields "A VLetters2" (Petridis, Hu 2016, arXiv 1701.04224, 1810.03414). A scan with `a ?v ?letters ?-?2|avl2` matches 25 records. The following are not among the 28 decided candidates:
     - arXiv 1611.01599
     - doi 10.1109/ACCESS.2020.3036865
     - doi 10.1109/ACCESS.2021.3107946
     - doi 10.1609/aaai.v33i01.33019211
     - doi 10.3390/ai6090222
     - doi 10.5194/isprs-archives-XLIV-2-W1-2021-85-2021

     All of them only mention the corpus, so the counts of included studies do not change.
   - **Fix:** Add the spaced variant to the pattern. Record these six as excluded (mention only or survey). Update the candidate total.

6. **minor — the claim about the cited attention design slightly overstates the match.**
   - **Text at fault:** "the design is the deep lip-reading recipe the paper itself cites [[3]]" (Verdict) and "a CNN encoder, LSTM and attention over the visual sequence were the core of [[3]]".
   - **Evidence:** In Chung et al. 2017, attention is an encoder-decoder attention for character-sequence decoding. The target uses intra-attention pooling taken from its reference [5] (Cheng et al. 2016, cited at Eq. 7–10) for single-label classification. The target cites [4] (Chung) for end-to-end training and for the remark that attention prevents forgetting.
   - **Fix:** Write "the CNN-recurrent-attention combination of [[3]], with attention used for pooling rather than decoding".

Count: 6 findings (2 major, 4 minor).
