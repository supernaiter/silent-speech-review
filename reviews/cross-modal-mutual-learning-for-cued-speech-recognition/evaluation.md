Evaluator: a language model separate from the writer

# Evaluation: cross-modal-mutual-learning-for-cued-speech-recognition (arxiv-2212.01083-cmlcsr)

Sources checked: target sc_text.txt (arXiv v2; v1 first public 2022-12-02 per arXiv API); Wang et al. 2021 KD (arxiv-2106.13686-cmkdcs); Wang et al. 2021 hand shape (arxiv-2106.14016); Sankar et al. 2022 (arxiv-2204.04965); Liu et al. TMM (arxiv-2001.00854); Liu & Feng 2019 (arxiv-2001.00731); FedCSR (arxiv-2308.03432); EcoCued (arxiv-2401.17604); STF-ACSR (arxiv-2503.21785); Papadimitriou & Potamianos 2025 (isca-papadimitriou25_interspeech); Gao et al. 2023 (arxiv-2306.02596); Sankar et al. 2023 (arxiv-2306.08290); Aboutabit 2006/2007/2008. All 10 DOIs checked against Crossref: titles, venues, years and pages match. check_review.py: 0 FAIL, 0 WARN, body 6,925 characters.

## Findings

1. **Major: the French and British standing uses the wrong prior best. A stronger and better-matched earlier result is in the review's own population and reference list.**
   Text at fault: verdict.json `standing.prior_best` "21.0% (79% phoneme accuracy, cos+CTC student) [@wang2021cmkd]"; Verdict "the comparator paper it quotes had already reported 21.0% ..."; M06 "State of the art: ... on French, 21.0% for a concatenation system trained with CTC [[2]]"; claims section "the same paper's sequence-level CTC results, 21.0%, 28.6% and 21.4% ... are all lower".
   Evidence: Wang, Gu et al. 2021 [6] (arXiv 2106.14016, Interspeech 2021, June 2021), Table 4, phoneme error Te (%): French LM 20.37, British CA 26.16; multi-speaker British per cuer 19.93, 17.64, 14.59, 20.77, 26.38. Sec. 4.2: "we randomly select 80% of the dataset as the training set and 20% of the dataset as the test set. Five groups of data are randomly generated for cross validation." That random 80/20 split is the same ratio as the target's random 4:1 split and is averaged over five random splits. So it matches the target better than Wang KD's 80/10/10. The target cites this paper as its ref. [8] but leaves it out of Table 3. This also settles the split question in the brief: "below the best" holds, and more firmly, but against [6]: 24.9% against 20.37% (4.5 points<!--calc-->) on French and 33.6% against 26.16% (7.4 points<!--calc-->) on British English.
   Fix: set `prior_best` to "20.37% phoneme error [@wang2021handshape], random 80/20 split, five random splits", and keep Wang KD 21.0% as the comparator the paper quotes. Rewrite the first Verdict sentence and the M06 State-of-the-art line on [6]. Add [6]'s 20.37 and 26.16 to the claims bullet as the lower prior values that Table 3 omits, noting that [6] shares the split ratio.

2. **Major: the "today" figures are wrong. A later system in the review's own later list reports far lower values on all three corpora.**
   Text at fault: verdict.json `standing.today` "21.0% [@wang2021cmkd]; no later system in the population reports a lower value on this corpus"; Verdict "no later system in the Appendix reports lower"; Appendix "none reports a French result below 21.0% on the corpus used here"; M04 "on four cuers, 14.8% CER with sentence-disjoint splits (2023) [[10]]"; What the field needs next "M04: a held-out-cuer test on the four-cuer Mandarin set".
   Evidence: Papadimitriou & Potamianos, Interspeech 2025 (isca-papadimitriou25_interspeech, doi:10.21437/Interspeech.2025-1287), listed by the review as later. Its Table 2 reports "the lowest PER of 8.35% on the French and 16.23% on the British CS datasets" (French "official split, with 979 training videos ... 108 videos for validation, and 108 test videos"; British 5-fold cross-validation). Its Table 3 reports 3.50% PER on the four-cuer Mandarin set (MC split, 4-fold cross-validation over videos), against CB+VLA 24.5, and 28.63% on a held-out-cuer split ("the first such result in the literature").
   Fix: set today to "8.35% PER (2025) [Papadimitriou 2025], official split, upper-body input with 3D pose", and name the split differences. In M04 give 3.50% (4-fold, video-level split) and 28.63% (held-out cuer), keeping FedCSR 14.8% as the best sentence-disjoint value. Rewrite or drop the M04 next-step item, since a held-out-cuer test exists (it is not sentence-disjoint; say so). Correct the Appendix sentence.

3. **Major: the STF-ACSR "today" figures leave out the conditions that decide them, and its re-run is not independent.**
   Text at fault: M04 "the STF-ACSR authors re-ran this model on the same set at 9.81% ... repeated across two cuer settings and that independent re-run"; Verdict and M04/M06 "has since fallen to 1.82% [[3]]"; table cell M06 State of the art "1.82% CER [[3]]".
   Evidence: STF-ACSR (arXiv 2503.21785, 2025-03-11). Its numbers check out: 1.82% CER on the 1-H set of 1,000 sentences (800/200, "no overlapping sentences"), and CMML 9.81. Its Sec. 5.1, however, says "we use the pretrained VSR model from [Ma et al., 2023]" and "gpt-4o-2024-08-06 ... as the MLLM" for hand coding. Its Table 3 gives 3.64% CER for lip reading alone, so most of the gain over 9.7% comes from external audio-visual pretraining, not from lip-hand fusion. Li Liu, the target's corresponding author, is an author of STF-ACSR, so the re-run comes from the same group.
   Fix: state the conditions wherever 1.82% appears ("with a lip-reading model pretrained on external audio-visual data and a commercial multimodal LLM for hand cues; lip-only 3.64%"). Replace "independent re-run" with "a re-run by a later paper from the same group". Set the M06 State-of-the-art cell to "–", or give a fusion-matched value, because the 1.82% does not measure the fusion step.

4. **Minor: the review applies the confidence interval to one side only.**
   Text at fault: "with a 95% interval of about 4 points [[8]], wider than any of the three leads", next to a 3.9-point deficit that is still called "below the best".
   Evidence: Sankar Table 1 gives "∆95% confidence interval is around 4%". Under the review's own logic, the 3.9-point gap to Wang KD is also inside the interval.
   Fix: anchor the standing on [6] (finding 1). There the gap is 4.5 points under a matching split ratio averaged over five splits. State the gap relative to the interval in the same sentence.

5. **Minor: the concurrent labels are wrong.**
   Text at fault: Appendix "Concurrent (2023-06): a Mandarin vowel recogniser and Sankar et al. 2023 on a newer French corpus."
   Evidence (arXiv API): the target was first public on 2022-12-02, so the window closes on 2023-06-02. arXiv 2306.02596 was first public on 2023-06-05 and 2306.08290 on 2023-06-14, so both are later. 2306.02596 (Gao et al.) predicts hand-preceding time on a Mandarin multi-cuer corpus. It is not a vowel recogniser.
   Fix: "Later: Gao et al. 2023 (hand-preceding-time model, Mandarin multi-cuer corpus) and Sankar et al. 2023 ...".

6. **Minor: counts and citations of the British subset and the excluded references.**
   Text at fault: "All 9 earlier recognisers were tested on French cued speech, three also on British English [[7]], [[2]]".
   Evidence: the audit's third British member is arxiv-2106.14016 = [6], which the sentence does not cite. The Appendix also drops Heracleous 2010 and 2012 and Papadimitriou & Potamianos 2021 because no source text exists. The target describes them (Sec. 1, Table 3), and the writer lessons say to count such studies as having no source text instead of dropping them. Counted that way, M04 is 0 of 12 on Mandarin (Papadimitriou 2021 also tested British English, making 4), and M06 is 0 of 9 with three classified only through the target's description. Neither verdict changes. [6], the one earlier system with self-attention layers (after concatenation), is not among the read deciding priors for M06, although it is the closest design.
   Fix: cite [6] in that sentence. Report the denominators with the three no-source-text systems counted and labelled. Add [6] to the M06 deciding priors read.

7. **Minor: population and the closest prior for the first demonstration.**
   Text at fault: M04 "Verdict: ahead as a first demonstration, 0 of 9 earlier recognisers on Mandarin".
   Evidence: isca-aboutabit06_interspeech characterises vowels from the inner lip contour. It is an analysis study, not a recogniser, so it should be excluded under the decoder-only rule. Rule (c) also requires naming the closest prior. That is Liu & Feng 2019, "A Pilot Study on Mandarin Chinese Cued Speech" (target ref. 3, arXiv 2001.00731), which defines the Mandarin system and tests hand-position separability with a Gaussian classifier but has no recogniser. The Mandarin-zero claim itself holds: none of the earlier cued-speech papers in the collection recognises Mandarin.
   Fix: drop Aboutabit 2006 from the denominator, or justify keeping it. Name Liu & Feng 2019 as the closest prior and give the reason it is excluded.

8. **Minor: M12 table row.**
   Text at fault: M12 State-of-the-art cell "21.0% French [[2]]" with verdict "not reported".
   Evidence: the format allows a state-of-the-art cell only for the same task and condition. A recognition result is not an evaluation-protocol state of the art. The SKILL checklist also forbids `not_reported` beside a filled cell, and the paper does report its split.
   Fix: set the cell to "–". Either keep `not_reported` and confine the cell to what is missing ("no repeated runs; sentence overlap unstated"), or justify `behind` against at least 3 earlier works with stated splits or folds (Sankar 2022 k-fold, [6] five random splits, Wang KD 80/10/10).

9. **Minor: one question for the authors is partly answered by later papers.**
   Text at fault: "Do the four Mandarin cuers cue the same 1,000 sentences, and does the 4:1 split keep all recordings of a sentence on one side?"
   Evidence: Papadimitriou 2025 describes the set as "4,000 videos (1,000 sentences) from 4 cuers". EcoCued (same group, same corpus table) states that "training and test sentences are randomly split as 4 : 1 without repeated sentences", and FedCSR says "There is no sentence level overlapping between training and testing sets".
   Fix: keep the question only for this paper's own split, and cite the later statements.

## Checked and correct

- Wang KD values: 79% / 71.4% / 78.6% accuracy (Table 2), giving 21.0 / 28.6 / 21.4 error; JLF3 25.8 / 35.1 / 30.3. The leads of 0.9 / 1.5 / 1.1 are right. JLF+COS+CTC goes 33.5 → 68.2 (target Table 2). The source gives 71.4 → 77.5 for five cuers.
- Sankar 2022: 77.1 (22.9) shuffled CSF18, 79.2 (20.8) on CSF18V2, about 4-point interval, and the "time lag" quote. The target's Table 4 ablation numbers. EcoCued 9.0 / 22.2 / 24.8. FedCSR 14.8, sentence-disjoint. All quotes from the target match.
- 0 of 6 lip-plus-hand systems with codebook cross-attention holds. [4], [5], [2] and [6] concatenate, [7] re-synchronises, and [8] uses joint Bi-GRUs. No earlier counterexample was found. The later Sankar 2023 (attention) and Papadimitriou 2025 do not affect the `ahead`.
- None of the 9 earlier recognisers tested Mandarin. This holds, apart from the population quibble in finding 7.
- The format is English only, with no banned or pipeline words before the Appendix or in the JSON. `short` has no slot codes. The DOIs and arXiv ids match their titles.

Count: 9 findings (3 major, 6 minor).
