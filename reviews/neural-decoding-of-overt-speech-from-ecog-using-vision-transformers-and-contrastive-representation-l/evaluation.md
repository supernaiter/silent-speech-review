Evaluator: a language model separate from the writer

# Evaluation: Ben Ticha et al., arXiv:2512.04618 (wiki pid arxiv-2512.04618)

Sources checked: the wiki source text (arXiv v1, 2025-12-04); arXiv v2 (2025-12-22), where Table 2, §III.A, the Fig. 4 legend and the Conclusion read the same as v1; the source texts in the collection of Le Godais 2023, Berezutskaya 2023, Chen 2024 (NMI), Metzger 2023 and the Ben Ticha 2025 thesis; the PubMed abstract of Ben Ticha et al. EMBC 2024 (PMID 40039596); Crossref records for all 17 DOIs; a keyword hunt over the collection for epidural speech decoders and for contrastive intracranial synthesis decoders.

Checks that passed: all Table 2 values and the percentage arithmetic (+12.4%/+2.6%, +8.1%/+2.0%, +6.6%/+1.2%) are correct. The §III.A "0.4119 ± 0.726" against Table 2 "4.119 ± 0.526" and the rank-sum versus signed-rank inconsistencies are real. Chen 2024 0.806/0.792 is correct. The quotes from Berezutskaya, Metzger, Défossez and the target match their sources. The [concurrent] label on the thesis (2025-08) is correct, and the other prior labels are right. The 16 DOIs other than Komeiji match their titles, venues and years. The state-of-the-art cells are "–" throughout, which is right because no comparator shares the task and measure. `short` has no slot codes. The M12 slot is not raised as a seeds objection. The collection hunt turned up no epidural human speech decoder other than the own-group paper in finding 1. The contrastive hunt turned up no intracranial acoustic decoder with a contrastive term before 2025-06 (Yuan & Makin 2024 is text decoding).

## Findings

1. **Major: an own-group prior on very likely the same two datasets is counted as non-epidural without its text. This undermines the only `ahead`, the "0 of 29" count and the standing.**
   Text at fault: Verdict, "The recording site is ahead: 0 of 29 earlier intracranial acoustic decoders record epidurally (Appendix), and above-chance vowel decoding from a chronic wireless epidural implant is a first demonstration"; M05, "Verdict: ahead (first demonstration)"; standing, "No earlier result shares the paper's measure"; audit entry `cited:10.1109/EMBC53108.2024.10781877` with `"electrodes": "surface ECoG", "text_in_collection": false, "epidural_recording": false`.
   Evidence: the EMBC 2024 paper [4] (published July 2024, 17 months before the target, so prior) has this abstract: "On two ECoG datasets obtained in participants performing an overt speech task, we found that ViT-encoding outperforms CNN-encoding … and that DTW-based data augmentation also improves decoding performance." Its authors include the Clinatec WIMAGINE team (Costecalde, Struber, Charvet) and the same Grenoble P5 authors (Roussel, Bocquelet, Le Godais, Aubert, Kahane, Chabardès). This target, the thesis and the abstract all describe the same ViT/CNN-plus-DTW pipeline on "two participants datasets P5 and CLIN". That makes it very likely that EMBC 2024 already decoded CLIN's epidural WIMAGINE data and reported correlations on both participants. The review classified the paper without any text, against the rule that no verdict may rest on a paper that was not consulted.
   Fix: get the EMBC 2024 text (an author manuscript or HAL deposit, or the corresponding thesis chapter) and confirm which datasets and measures it uses. If CLIN is included:
   - M05 becomes `standard`, because the first epidural demonstration belongs to [4], same group, July 2024.
   - The epidural count becomes 1 of 29.
   - The standing compares the target's 0.564/0.570 with the EMBC 2024 ViT values on the same participants, so it is no longer "no shared measure".
   - The Conclusion's "first attempt" claim then has an own-group counterexample, which the review should name.
   - `short`, the Verdict and linkedin.txt change to match.
   If [4] turns out to use other data, state its datasets in the Appendix.

2. **Major: the repetition offered for the `ahead` is not repetition of the result, and the review contradicts it itself.**
   Text at fault: "repeated over two sessions a year apart and ten shuffled-target trainings (§II.A, §III.E)".
   Evidence: §II.A says only that CLIN data were "recorded across two different sessions. One in 2021 and the other in 2022". The sessions are pooled into one 1,332-trial set, and no per-session result is reported, so "a year apart" is not in the paper. The ten shuffled-target trainings (§III.E) repeat the chance model, not the decoder. The review's own question "Does a CLIN decoder trained on the 2021 session hold on the 2022 session?" concedes that cross-session holding was not tested.
   Fix: if M05 stays `ahead` after finding 1, name the actual repetition, which is the 10 cross-validation test folds pooled over both sessions (§II.K), and present the shuffled runs as the chance comparison. Drop "repeated over two sessions a year apart".

3. **Minor: the prior best number on P5 is understated.**
   Text at fault: Verdict "a median Mel-cepstrum correlation of 0.46 from linear decoders"; claims section "median 0.45–0.46"; verdict.json `prior_best` "0.45-0.46".
   Evidence: Le Godais 2023 §3.2: "Best decoding was found for −100 ms of delay (median = 0.47 ± 0.09)" (PLS, 12 components). The same paper reports median F0 correlation 0.63 ± 0.12.
   Fix: write "best median Mel-cepstrum correlation 0.47 (PLS, −100 ms delay)" and keep the note that the feature set and aggregation differ.

4. **Minor: the counter-evidence for the intelligibility overreach is stated more strongly than its source supports.**
   Text at fault: "with 92%–100% word decoding against 8% chance [7]".
   Evidence: in Berezutskaya 2023, the 92–100% comes from a logistic-regression classifier that was trained on target spectrograms and tested on reconstructions of 12 isolated words. Human listeners reached 58%–66% (chance 50%), and the authors themselves say the result "should be interpreted with some caution" because of the 12-word set. The quote "produces intelligible speech" is accurate.
   Fix: keep the quote and add "on 12 words; listeners identified 58%–66% against 50% chance". The point still stands. Herff et al. 2019 ("Generating Natural, Intelligible Speech…", the target's own ref. [10]) is a further cited counterexample if the wording is "direct decoding" rather than "regression".

5. **Minor: the Metzger transfer is not "as here".**
   Text at fault: "Metzger et al. (2023) 'initialized the decoder using weights from our previous work' with a new first layer for the electrode count [6], as here".
   Evidence: in Metzger 2023 Methods the transfer applies to the classifier of 26 NATO code words and 4 hand-motor targets ("replaced the first and last layers to account for differences in the number of electrodes and number of classes"). It is not the acoustic synthesis decoder.
   Fix: write "for an isolated-word classifier" and keep [11] as the only acoustic-decoder precedent.

6. **Minor: two confounds that bear on the headline numbers are missing from "Where the claims outrun the evidence".**
   (a) Vowel F1 is computed on only four fixed vowel sequences, repeated 28 (P5) and 63 (CLIN) times (§II.B), with a trial-level split (§II.K). Each decoded vowel is then labelled by its nearest-MCD vowel in the corpus (§II.L). Test sequences are therefore identical to training sequences, so the F1 measures template recall rather than generalisation.
   (b) For P5 the saliency maps put strong weight on STG (§III.F, Discussion), which during overt reading carries auditory feedback of the participant's own voice. The P5 transfer gain (F1 0.29 → 0.43) and the P5 headline therefore partly rest on a signal that a paralysed user would not produce.
   Fix: add one bullet for each, citing the sections above.

7. **Minor: the gap between the offline design and the paper's framing is not raised.**
   Evidence: the Abstract frames "to reconstruct speech in a streaming mode by directly regressing" as the current challenge. The decoder is a three-layer bidirectional LSTM that decodes "all sentences one by one globally (sentence-by-sentence decoding)" (§II.E, §II.G), which is non-causal. The Discussion concedes that a BCI "would ideally use a causal decoder", citing Chen 2024's causal result.
   Fix: add a bullet crediting the authors' own caveat and noting that no causal variant is tested. Chen 2024 [3] gives a causal ResNet at 0.797.

8. **Minor: Appendix and JSON wording.**
   Text at fault: Appendix "180 unique studies (pattern match)", "180 pattern-match unique studies", "55 pattern-match unique studies", "Topic table: 7,329 slot-filled"; extra.json and `<slug>.json` `"tier": "pattern match, designs assigned per study"`.
   Evidence: the writer lessons reserve "pattern match" for the rendered `matched_tier` label and ask for "keyword matches" elsewhere. The 7,329 figure is the whole-collection slot total, not a count for this topic.
   Fix: write "keyword matches" in the Appendix and JSON tiers, and drop the 7,329 figure or replace it with the topic's own count.

9. **Minor: citation details.**
   (a) Ref. 10 title: Crossref gives "Speech Synthesis from Electrocorticography during Imagined Speech Using a Transformer-Based Decoder and Pretrained Vocoder". The review has "Electrocorticogram During".
   (b) Ref. 4 author list "Ben Ticha, M. B., others": PubMed lists Ben Ticha MB, Ran X, Roussel P, Bocquelet F, Le Godais G, Aubert M, Costecalde T, Struber L, Zhang S, Charvet G, Kahane P, Chabardes S, Yvert B. Fill this in, since the overlap with the target's Clinatec coauthors bears on finding 1.
   Fix: correct both entries in refs.json and the .bib.

10. **Minor: linkedin.txt.**
    Text at fault: "None of 29 earlier intracranial speech-synthesis decoders recorded epidurally, and above-chance vowel decoding from a chronic wireless epidural implant is a first demonstration". This depends on finding 1 and must follow its outcome. "it measures no intelligibility itself or compares with any earlier decoder on its data" is ungrammatical; it should read "and does not compare with" or "nor compares with". "Our position: the recording site is the real advance" also falls if M05 becomes `standard`. The other numbers (0.564, 0.570, F1 0.29) match Table 2.
    Fix: revise after finding 1 and correct the grammar.

Count: 10 findings (2 major, 8 minor).
