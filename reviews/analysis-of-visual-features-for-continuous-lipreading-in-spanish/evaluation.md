Evaluator: a language model separate from the writer

# Evaluation: analysis-of-visual-features-for-continuous-lipreading-in-spanish (arxiv-2311.12468)

Points checked first:
- **Headline:** the 23.7 ± 6.4% WER cell is in Table 2 (eigenLips+deepFeats, per-speaker z-score, ΔΔ2). It used "a Language Model estimated only from the text included in the test partition" (Sec. 5). The test partition is 120 samples from 13 speakers. The open-model runs gave "error rates greater than 90%" (Sec. 5). Both are correct.
- **Other numbers, all correct:**
  - 3.1-point margin; the winner's interval runs 17.3 to 30.1.
  - Configurations within the margin: 26.1, 26.6, 26.8.
  - 56 cells (7 × 8).
  - 57 speakers against a 43 + 13 split.
  - 46.6 and 72.4.
  - 95.9 ± 0.2 (SI TEST, SAT, Table 4 of arXiv:2311.12457).
  - 58.4 ± 1.0 (arXiv:2407.06606, using the character LM released by Ma et al.).
  - AV@CAR 23% and VLRF 20%.
- **Lan et al. 2010:** it compares seven feature sets (AAM vs DCT, z-score, Hi-LDA) in one HMM recogniser. It uses 12 held-out-speaker folds on RM sentences and a bigram estimated from the training data. "Same kind of comparison" holds, but Lan reports viseme accuracy only (see finding 2).
- **Later LIP-RTVE results:** no speaker-independent video-only LIP-RTVE result in the collection beats 58.4. The others are 59.5 (arXiv:2502.00464) and 95.9 (LREC 2022). Stronger later Spanish VSR results exist on other corpora (finding 5).

## Findings

1. **Major. Wrong DOI for ref [8].**
   - Text at fault: "Thangthai, K., Harvey, R. … *Proc. Interspeech 2017*, 2017. doi:10.21437/Interspeech.2017-1550". The same DOI is in the `.bib` (line 90), `.json` and `.refs.json`.
   - Evidence: that DOI resolves to "Phoneme State Posteriorgram Features for Speech Based Automatic Classification of Speakers in Cold and Healthy Condition" (Suresh et al.). The ISCA page gives "Proc. Interspeech 2017, 3657-3661, doi: 10.21437/Interspeech.2017-106". The error comes from the source manifest.
   - Fix: use 10.21437/Interspeech.2017-106 with pp. 3657-3661 everywhere.

2. **Major. The M07 population breaks its own inclusion rule.**
   - Text at fault: the rule says "report a word-level result … viseme- or phone-level results do not count", yet the Appendix lists "text that excludes the test sentences 3 ([6], [7], [8])". The same "3 of 12" appears in the Verdict, the M07 section and slots.json (n=12).
   - Evidence: Lan 2010 reports only "viseme accuracy rate" (Eq. 7, Fig. 11, "0.44 vs. 0.78 viseme accuracy"). It has no word result.
   - Fix: drop [6] from the count, keep it as a design example, and recount.

3. **Major. The M07 population misses prior recognisers in the collection.**
   - Text at fault: "of 12 earlier visual-only recognisers … 3 state text that excludes the test sentences".
   - Evidence: none of the following is among the 181 decided candidates:
     - Afouras 2018, Deep AVSR (arXiv:1809.02108). Its LM uses "a text corpus containing the full subtitles of the videos from which the dataset's training set was generated", so it excludes the test sentences.
     - Petridis 2018 (arXiv:1810.00108). Its LM is trained on LibriSpeech plus the LRS2 pre-train text, so it excludes the test sentences.
     - Afouras 2018, Deep Lip Reading (arXiv:1806.06053). It uses an external character LM.
     - Shillingford 2018, LSVSR (arXiv:1807.05162). It uses a 5-gram LM and also has a no-LM arm.
     - Ma 2021 (arXiv:2102.06657, Feb 2021). It uses an external transformer LM; this is [concurrent].
   - The denominator and the "excludes" count both grow. `behind` stands and is stronger, but "3 of 12" is wrong, and the known-item recall of 1.0 hides this gap.
   - Fix: decide these candidates, recount, and update the Verdict, M07 section, table and slots.json.

4. **Minor. "Excludes the test sentences" is an inference for [6] and [8].**
   - Text at fault: "Two works the target cites kept the test text out … 'only text provided in the training set' [8]".
   - Evidence: TCD-TIMIT shares prompts across speakers, including the common SA sentences. The LiLIR speakers read RM sentences with no statement that the sets are disjoint. Only [7] (5000 RM sentences "held-out from RM-3000") is explicit.
   - Fix: describe [6] and [8] as "training-set text (test overlap not stated)", and keep "excludes" for [7] only.

5. **Minor. Standing anchors are inconsistent in scope.**
   - Text at fault: "the best later result from the same broadcast source is 58.4 ± 1.0%". The prior anchors come from other corpora, but "today" is restricted to the same source.
   - Evidence: Ma et al. 2022 (arXiv:2202.13084) reports CMU-MOSEAS-es 44.6 ± 0.6% and mTEDx-es 56.3%. Gimeno-Gómez & Martínez-Hinarejos 2025 (arXiv:2502.00464) reports VLRF 24.8 ± 3.4% and LIP-RTVE speaker-dependent 34.5%. The VLRF figure supersedes the VLRF prior anchor.
   - Fix: keep 58.4 as the matched figure, and add the best Spanish VSR on other corpora, labelled [later].

6. **Minor. Prior anchors omit the deciding conditions.**
   - Text at fault: "recognised 23% of words on AV@CAR [2] and 20% on VLRF [3]".
   - Evidence: AV@CAR was speaker-dependent: "380 sentences (19 users × 20 sentences/user) for training and 95 sentences (19 users × 5 sentences/user) to test" (arXiv:1704.08035, Sec. 3.1). The VLRF system "does not include higher-level constraints (e.g. at the word- or phrase-level)" (arXiv:1704.08028). verdict.json says "decoding constraints not described", which is wrong for VLRF.
   - Fix: add these conditions in the Verdict and in `standing.prior_best`.

7. **Minor. The test-speaker normalisation point is presented without its precedent.**
   - Text at fault: "so test utterances are normalised with the test speaker's own test data."
   - Evidence: the target takes this from Lan, and Lan's scheme also assumes that "during testing the identity of the speaker is known" (Lan 2010, Sec. 4.1).
   - Fix: add "as in Lan et al. [6]". This also supports the M06 `standard` verdict.

8. **Minor. Body length is over the cap.** The text from Verdict to Appendix, without comments, is 7,077 characters against a 7,000 cap. Fix: trim, for example the M06 sentence that repeats the Verdict's eigenlip-baseline point.

9. **Minor. Banned word in the Appendix.** "33 folders from the main-text keyword scan" uses "folders". Fix: write "33 further records".

10. **Minor. The JSON `en` block is wrong or empty.** It has `"speaker": "Not stated"` and empty `task` and `key_result`, but the split is speaker-independent (43 training, 13 held-out test speakers; Sec. 5). Fix: fill in the speaker setting, the task, and the key result (23.7% with the test-sentence LM; above 90% with the open LM).

11. **Minor. Unverified pages for ref [6].** "AVSP 2010, 142-147": the ISCA archive cites it as "paper S7-3" with no page range. Fix: use "paper S7-3", or drop the pages.

Count: 11 findings (3 major, 8 minor).

Sources: [ISCA thangthai17_interspeech](https://www.isca-archive.org/interspeech_2017/thangthai17_interspeech.html), [ISCA lan10_avsp](https://www.isca-archive.org/avsp_2010/lan10_avsp.html), [EUSIPCO 2019 LDNet](https://www.eurasip.org/Proceedings/Eusipco/eusipco2019/Proceedings/papers/1570532622.pdf) (checked; it covers OuluVS2, not Spanish, so it is not a stronger Spanish prior).
