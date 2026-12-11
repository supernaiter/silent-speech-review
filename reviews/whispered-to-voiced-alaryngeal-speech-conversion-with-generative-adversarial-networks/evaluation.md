Evaluator: a language model separate from the writer

# Evaluation: whispered-to-voiced-alaryngeal-speech-conversion-with-generative-adversarial-networks (arxiv-1808.10687)

Sources checked: target `source/text.txt` (arXiv v2, 5 Nov 2018; v1 31 Aug 2018), Gonzalez et al. Interspeech 2017 (Table 2), Gonzalez et al. TASLP 2017 (Table II, Sec. V), Gonzalez-Lopez et al. Appl. Sci. 2022 (Table 2), Otani et al. Interspeech 2023, the two topic audits in the work dir, the collection index (titles with adversarial/GAN/whisper/NAM up to 2019), Crossref for all 16 DOIs, and web pages for GAN post-filter and whisper-GAN work. check_review.py rerun: 0 FAIL, 1 WARN (read budget), body 6,892 characters.

Confirmed correct: 23.77 Hz and 13.23% (RNN row, Table 2 of [2]); 67.69% versus 74.81% words correct and the "not statistically significant" caveat (Table II and Sec. V of [3]); 12 listeners (Sec. V of [3]); 10.49 Hz and 10.32% ([4], Table 1); 18.5% WER ([7], Abstract); the target's λ left unstated, the L1 term removed, the shuffled natural pair, the selection of M4 and F1 for the most intelligible whisper, "preliminary" (Abstract, Sec. 4), the voicing-error caveat (Sec. 4). The 44-study breakdown sums to 44. The ±6-month window (prior before 2018-02) is right. All 16 DOIs resolve to the stated titles, venues, years and pages. Prior/[concurrent]/[later] labels are right ([5], [6] prior through their 2017 arXiv versions; [4], [10] concurrent; [7], [15], [16] later).

## Findings

1. **Major. M02 says the target trains its mapping adversarially, but it does not.**
   Text at fault (Verdict): "none of 44 earlier decoders that synthesize speech from a non-acoustic signal trains its mapping adversarially (M02)". The Appendix inclusion rule says the same: "whether the mapping network is trained with an adversarial ... loss".
   Evidence: the mapping from PMA to speech in the target is the group's regression-trained RNN, taken unchanged from [13] of the target ("whispered speech was generated from the articulatory data by using the RNN-based articulatory-to-speech synthesiser described in [13]", Sec. 3.1). The GAN is an acoustic post-filter from whisper to voiced speech ("SEGAN, which acts as a post-filter enhancing the naturalness of the signals", Sec. 3.1; "a post-filter of whispered speech", Sec. 5). The audit itself excludes acoustic-input conversion from the population. The target counts as a member only because its input was decoded from PMA. So the 0-of-44 compares the target's acoustic post-filter with the sensor-to-speech mappings of the other 44 studies. Those are different design positions.
   Fix: rewrite the M02 design as "an adversarially trained post-filter on the decoded speech" and recount the 44 on that design: which of them post-filter their output, and how (MLPG, global variance, none). The 0 count probably still holds inside sensor-to-speech decoding. But the sentence must not say the mapping is adversarial. Also consider merging M02 and M08 into one `ahead`. As written they credit one design change (the SEGAN post-filter) twice, once as a loss and once as an output source.

2. **Major. The ahead-by-design calls do not name the prior adversarial post-filter design outside the population.**
   Text at fault: "Two components are ahead by design" (Verdict); "Adversarial voicing is new here." (`short`); "Verdict: ahead by design" (M02, M08).
   Evidence:
   - Adversarially trained post-filters on statistically generated speech predate the target. Kaneko, Kameoka et al., "Generative adversarial network-based postfilter for statistical parametric speech synthesis", ICASSP 2017, doi:10.1109/ICASSP.2017.7953090, and the Interspeech 2017 follow-up for STFT spectrograms both use one.
   - The target's own generator is the authors' acoustic enhancement GAN [8] (2017).
   - Concurrent GAN work on whisper and NAM input exists: Shah et al., "Effectiveness of Generative Adversarial Network for Non-Audible Murmur-to-Whisper Speech Conversion", Interspeech 2018 (in the collection as isca-shah18b_interspeech), and Parmar/Shah/Patil, "Novel MMSE DiscoGAN for cross-domain whisper-to-speech conversion", MLSLP, 7 Sep 2018, which scores log-F0 RMSE from whispered input.
   - I found no adversarial sensor-to-speech decoder before 2018-02 in the collection or on the web. The earliest is Vougioukas et al. 2019 [15]. So the claim survives inside the declared population, but only by its boundary.

   The concurrent items cannot remove `ahead`. Still, the bare "Adversarial voicing is new here" in `short` is false without that boundary, and "None of the 44 prior or 7 [concurrent] decoders generates voicing adversarially" reads as field-wide.
   Fix:
   - In `short`, write "new for speech decoded from articulator sensors".
   - In M02 or M08, add one sentence: the design transfers an adversarial post-filter already used in statistical speech synthesis (Kaneko et al. 2017, prior, as a new reference) and in the authors' enhancement GAN [8].
   - Label the whisper/NAM GANs [concurrent] where the boundary is stated.

3. **Major. The `ahead` verdicts do not state the repetition that supports them (rules.txt strict rule).**
   Text at fault: "Verdict: ahead by design; accuracy unmeasured." and "Verdict: ahead by design; each term's contribution is unmeasured."
   Evidence: rules.txt requires `ahead` to rest on repetition across seeds, subjects or datasets, and the text must say which. The target has two speaker-dependent models (M4, F1; Sec. 3.1). It shows two seeds for one test utterance (Fig. 4). It has no quantitative result at all. The review never says which repetition it relies on.
   Fix: state the basis in each section, e.g. "the design is shown on two speakers with separate models and two seeds (Sec. 3.1, Fig. 4), qualitatively only". If the writer holds that a design with no measured outcome cannot meet the repetition rule, downgrade to `standard` with the novelty stated as a finding.

4. **Major. The standing's "today" value ignores later results in the review's own audit and mixes corpora.**
   Text at fault (verdict.json `standing.today`): "10.49 Hz F0 RMSE and 10.32% voicing error for one EMA speaker [@taguchi2018articulatory] (concurrent, other corpus)". In the Verdict: "the lowest F0 error from articulography in the Appendix tally is 10.49 Hz with 10.32% voicing errors". M08 and M12 state-of-the-art lines say the same.
   Evidence:
   - A 2018 concurrent work is presented as today's best, but the Appendix population covers only prior and concurrent studies, so later work was never searched for this line.
   - The M08 audit's own candidates contain later results. The same group on PMA (Gonzalez-Lopez et al., Appl. Sci. 2022, doi:10.3390/app12031167, Table 2) reports 14.58-14.75 Hz F0 RMSE with 21-24% voicing error (4 speakers, Arctic). Otani et al. 2023 (rtMRI, inside the population definition) reports 3.6% voicing error, which beats 10.32%.
   - The F0 RMSE in Hz of one male mngu0 speaker is not comparable with a mixed-gender PMA average.
   Fix: set `today` to the latest PMA figure (Gonzalez-Lopez et al. 2022, [later], with its speaker count and alignment condition). Keep [4] as the [concurrent] value from a different corpus. Drop "lowest ... in the Appendix tally", or bound it to "prior and concurrent". "no shared measure" is the right `at_publication` category, because the paper reports no number.

5. **Minor. The M12 argument tests the wrong property, though the `behind` call stands.**
   Text at fault: "so agreement with each natural contour is untested. This undoes the conclusion of "more natural pitch contours" than regression (Sec. 1)."
   Evidence: the authors' claim is perceptual naturalness of a generative output. Per-contour RMSE against the recording would penalise a plausible but different contour, so it neither proves nor refutes "more natural". What undoes the conclusion is that neither a naturalness test nor any accuracy figure exists. [3] supplies a naturalness AB test with 12 listeners (Sec. V, Fig. 8) as well as F0 errors.
   The `behind` rule is met: [2], [3] and [9] are earlier, comparable and read, and [2] is the best on the same recordings. The count of three is the cited works, not a design count.
   Fix:
   - Rephrase: "a broader pooled histogram shows spread, not naturalness or accuracy; the paper reports neither a listener naturalness score, as in [3], nor F0 and voicing errors, as in [2]".
   - Give the yardstick as a design count, e.g. "of the 7 earlier decoders that predict F0, N score it against the recording".
   - Mark "Any random contour generator widens the pooled distribution" as the reviewer's inference, with <!--calc--> if kept.

6. **Minor. The standing pairs the best F0 error with a voicing error that is not the best.**
   Text at fault: "predicted F0 with a 23.77 Hz error and 13.23% voicing errors [2]".
   Evidence: in Table 2 of [2], the BiRNN has the lower U/V error rate (13.12%). 13.23% belongs to the fixed-lag RNN, which is the target's baseline. The text is correct for that system but is presented as "the best earlier result".
   Fix: write "the fixed-lag RNN that the target uses as its baseline (23.77 Hz, 13.23%; BiRNN 13.12%)".

7. **Minor. The novelty claims rest on keyword matches only, with no recall sample.**
   Text at fault (Appendix): "40 by keyword matches for adversarial, GAN or discriminator in the main text, none found".
   Evidence: both audits have `fulltext_pattern: null` and `recall_sample: []`. rules.txt asks for the full-text step in its usual form for absence claims.
   Fix: run the full-text pattern with a recall sample on both topics, or state in the Appendix the recall sample used for the 40-text check.

8. **Minor. Pipeline wording and process notes remain.**
   Text at fault: "in the Appendix tally" (Verdict, before the Appendix). verification_status in the review JSON: "has no record in the collection" and "has no source text".
   Evidence: writer_lessons asks for no process notes in JSON values. "tally" is pipeline vocabulary in the reader-facing Verdict.
   Fix: write "among the prior and concurrent decoders (Appendix)". Rewrite the JSON notes as plain classifications, e.g. "Toda et al. 2008: F0 handling not stated; predates adversarial training".

9. **Minor. The Verdict does not say that the target's baseline differs in input.**
   Text at fault: the Verdict says the claim of "more natural contours than the regression baseline (Sec. 1) is unsupported". The missing-control point (baseline from articulation, GAN from whisper; Sec. 3.3) appears only under "claims outrun".
   Evidence: this confound is the strongest one against the headline comparison. review-format puts the strongest confound in the Verdict.
   Fix: fold one clause into the Verdict's third sentence: "and the regression baseline maps articulation, not whisper (Sec. 3.3)".

Count: 9 findings (4 major, 5 minor).
