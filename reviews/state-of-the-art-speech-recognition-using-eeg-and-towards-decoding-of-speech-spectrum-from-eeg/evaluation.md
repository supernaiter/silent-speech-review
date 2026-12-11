Evaluator: a language model separate from the writer

# Evaluation: State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG (arxiv-1908.05743-eegasr)

Date: 2026-12-11. Work dir: /home/user/lw/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg/ (local fallback).
Sources checked: wiki source text (v5, sc_text.txt); arXiv 1908.05743v1 and v3 PDFs; arXiv 1906.08871 v1, v3, v9 PDFs and its arXiv version history; Kim et al. 2025 (wiki text.txt); Herff 2015 and Suppes 1999 (wiki); Akbari 2019 and Angrick 2019 (wiki manifests); Crossref for the four DOIs; arXiv abstract pages for the seven arXiv ids.

Checked and correct: Table 1 values (64.4% WER and 67.5% CER at 7 sentences; 60% and 69% at 9) are the same in v1 and v5. arXiv 1906.08871v3 (27 Jul 2019) Table II gives 52.8% WER and Table IV gives 66% CER at 7 sentences for data set B. v1 has CTC CER 1.8% at 7 sentences. Kim 2025 Sec. IV-A gives 36.83% phoneme accuracy and MCD 4.18 with EEG alone during overt speech on unseen sentences. DMF2Mel Table 1 gives r = 0.074 / 0.048. All four DOIs and all seven arXiv ids match their titles, venues and years. The arithmetic checks out: 64.4 - 52.8 = 11.6, which is 22% relative; 0.0291 / 0.126 = 0.23. The body is 6,998 characters. No banned or pipeline words appear before the Appendix.

## Findings

1. **Major: standing. The comparator is [concurrent], from another population, and only one corpus size is used.**
   Text at fault: Verdict sentence 1, "worse than the 52.8% WER and level with the 66% CER of the group's own report two months earlier, which tested a held-out subject [2] [concurrent]". Also `standing.at_publication` = "below the best", the `basis` "Same lab, sentence set, noise level, feature set and decoders; the earlier report used a harder held-out-subject split and still had lower WER", and `short` "trailed the group's own earlier 52.8%".
   Evidence:
   (a) arXiv 1906.08871v1 appeared on 17 Jun 2019, two months before the target, so the review itself labels it [concurrent]. SKILL step 4 says `prior_best` is the "best earlier comparable value" and that [concurrent] work does not count as prior work. "Below the best" is therefore measured against a non-prior result. The only prior report from the group, ICASSP 2019 [1 in the target], is on isolated words and vowels.
   (b) The populations differ in exactly the way the authors name as the cause of their errors. 1906.08871v3 Sec. III says "Except two subjects, rest all were native English speakers for both the databases": data set B had 8 subjects, at least 6 of them native. The target's database A had 20 subjects with "Only five out of the 20 subjects ... native" (Sec. 3). The data sets also differ in size and in the number of sentences read (30 versus 9). So "same sentence set" and "harder" do not establish a matched condition, and the 11.6-point gap may come from the speaker pool rather than the split.
   (c) The result depends on corpus size. At the largest sizes the target is better: 60% WER at 9 sentences (55 words, Table 1) against 68% at 10 sentences (59 words, 1906.08871v3 Table II). The CTC result is also better at 5 sentences: 54% CER against 68.7%. On a held-out-subject split like the earlier report's, the target's RNN transducer gives 66.22% CER at 7 sentences (Table 2), level with the 66% CER.
   (d) The earlier report's test set is one held-out subject. Neither paper gives repeated runs, so an 11.6-point lead is not shown to be beyond the run spread.
   Fix: set `at_publication` to "no shared measure", or to "first of its kind" for continuous sentence recognition from scalp EEG before Feb 2019. Name [2] as the [concurrent] comparison and do not call it "the best". Rewrite Verdict sentence 1, `basis` and `short` to say: "Against the group's [concurrent] report on a smaller, mostly native speaker pool, attention WER was higher at 5 and 7 sentences (64.4% vs 52.8%) but lower at the largest corpus (60% at 9 vs 68% at 10)". Name the native-speaker difference (Sec. 3; 1906.08871 Sec. III). Delete "harder test ... yet" in M12, or say that the native-speaker difference confounds it.

2. **Major: the MCD claim misreads a uniform rescaling as an unstable result, then compares the rescaled value with Kim 2025 in dB.**
   Text at fault: Verdict, "The spectrum result is weaker still: ... the LSTM's MCD changed from 239.41 in v1 to 1.413 in v5 while its normalized RMSE stayed 0.0291 (Table 8)". Also "MCD values in Tables 8-11 changed from v1 to v5 without a note", the Question "Why did MCD values change between v1 and v5", and M06 State of the art, "Kim et al. (2025) reach MCD 4.18 on unseen sentences [3] [later], against the paper's 5.737 ... (Table 11)".
   Evidence: the change first appears in v3 (22 Oct 2019), not v5. In 11 of the 12 MCD cells of Tables 8-11, the v1 value divided by the v3/v5 value is 169.4-169.5. Examples: 1851.62/10.926; 239.41/1.413; 972.347/5.737 = 169.49. The one exception is Table 10 GAN (166.5). A single constant across models, feature sets and tables is a change in how the metric is scaled or normalised. The model outputs did not change. RMSE and normalized RMSE are identical, and the ranking is unchanged. The paper gives no unit or formula for MCD (notes t83). Kim's MCD is in dB and is computed after DTW alignment (Kim Sec. III). So 5.737 and 4.18 are not on a shared scale. Under the first-public rule the target's own v1 value would be 972.347.
   Fix: drop the version change as evidence that the spectrum result is "weaker". Write it instead as: "all MCD values were divided by about 169 in v3 (22 Oct 2019) without a stated definition, so the MCD scale is undefined" <!--calc-->. Replace the 5.737-versus-4.18 comparison with "no shared measure (MCD undefined in the paper)", and set the M06 State of the art line to Kim's conditions only. Change the Question to ask for the MCD formula and the reason for the v3 rescaling.

3. **Major: the M12 population is too narrow. "7 of 7" counts the target and has 0 prior studies, all from one group.**
   Text at fault: M12 Usual approach, "all 7 scalp-EEG continuous sentence recognizers first public up to February 2020 test on repeats of training sentences, all from this group"; table cell "of 7 up to Feb 2020 (7)"; `matched: 7`; and "Verdict: standard for its time".
   Evidence: the audit's `usual_approach_<slug>.pids` includes arxiv-1908.05743-eegasr itself. The Appendix says "0 prior, 6 [concurrent] besides the target". A usual approach "at the time" cannot be built from the target plus concurrent work from the same lab. rules.txt says novelty and usual-practice counts take precedents from any signal. Narrower boundaries must be justified, and the Appendix gives no justification. A prior neural text decoder from another signal tested on phrases held out of training: Herff et al. 2015 (Brain-to-Text, ECoG, in the wiki as pmc-4464168-brain2text), which used "leave-one-phrase-out validation ... the test data remains completely unseen". It also estimated chance by shifting the training data. The target itself cites Anumanchipalli 2019 [3 in the target]; it is [concurrent], and its test sentences were held out.
   Fix: exclude the target from the count (6 of 6, all [concurrent], 0 prior). Widen the population to neural sentence decoders from any signal first public before Feb 2019, with Herff 2015 read. Either restate the M12 verdict on that population, or write that no prior scalp-EEG population exists and set the cell to the cross-signal count. Name Herff 2015's held-out-phrase test and chance-level control as the prior that met the condition this paper misses.

4. **Major: the M06 population (1 of 1) defines away the deciding priors. The "MFCC target is new" statement and the M06 verdict rest on it.**
   Text at fault: "the one earlier neural regressor of a heard-speech feature from scalp EEG used fully connected layers to predict the envelope [4] (1 of 1, Appendix)"; "the MFCC target is new against the envelope regressor (Appendix)"; and the Verdict, "the one earlier neural regressor from listening EEG regressed the envelope [4]".
   Evidence: the inclusion rule excludes linear decoders, intracranial recordings and production tasks. Linear backward decoding of the envelope or spectrogram was the field's default at the time, so excluding it removes the usual approach. Excluding production removes the spoken-EEG half of the paper's own M06 change (Sec. 7, Table 11). Excluding intracranial work removes Akbari et al. 2019 (Sci. Rep. 9:874, published Jan 2019, prior; wiki doi-10.1038-s41598-018-37359-z). That paper used a deep network to regress auditory spectrogram and vocoder parameters from listening cortical activity, so neural regression of a spectral speech target existed before this paper. Angrick et al. 2019 (J. Neural Eng., ab0c59; [concurrent]) regressed spectrograms from speaking ECoG, and the target names its ECoG inspiration [3]. A usual approach drawn from n = 1 does not support "usual", and it does not support "new" for MFCC.
   Fix: widen M06 to neural (and linear) regressors of acoustic features from any brain signal, both listening and production, first public before Feb 2019, or justify the scalp-only listening boundary in the Appendix. Read Akbari 2019 as the deciding prior. State that a spectral target from a deep regressor had a prior in intracranial work, and that the scalp-EEG listening priors (n = 1) were envelope-only. Keep `standard` only if the widened count supports it.

5. **Major: changed slots M04 and M08 have no component sections, and M04's "standard" rests only on the [concurrent] report.**
   Text at fault: the Verdict, "The changed components, listening and combined EEG (M04), ... and MFCC output (M08), are all standard: CTC and attention come from [2]". Table M04 "Overt speech in the group's earlier report", `matched: null`.
   Evidence: review-format.md and SKILL step 5 require one `###` per changed component. M04 is the paper's main new condition (Sec. 1: "provide EEG based speech recognition results for additional conditions like listen, listen and spoken"). The only comparator named is [2], which is [concurrent], and SKILL step 4 says concurrent work never takes `ahead` away. The real priors for recognising heard sentences from scalp EEG were not considered: Suppes et al. 1997-1999 (wiki pmc-25146-brainwave, pmc-23179-invariance; 24 auditorily presented sentences recognised from EEG). The target's task, a closed set of 9 sentences that all appear in training, is functionally sentence identification.
   Fix: add a short M04 section that compares listening-EEG sentence recognition with the Suppes priors and names the task difference (classification versus sequence decoding). Base the verdict on prior work only. Give M08 one sentence or a table row with a reason.

6. **Minor: the title-claim reasoning conflicts with the review's own reading of the title.**
   Text at fault: Verdict, "The title's 'state-of-the-art' claim does not hold, because the paper beats no earlier number". Compare "Where the claims outrun": "'State-of-the-art' (title) names the model families (Abstract)".
   Evidence: the Abstract says "using different types of state of the art end-to-end automatic speech recognition (ASR) models". There was no earlier comparable number to beat (finding 1).
   Fix: say that the title implies a best result that the paper never tests against any baseline. Drop "beats no earlier number".

7. **Minor: an inference is stated as fact.**
   Text at fault: "encoder length equals feature rate times utterance length (Sec. 2), so duration alone separates prompts".
   Evidence: Sec. 2 gives the encoder length. No duration-only result exists. That duration could separate the prompts is the reviewer's inference.
   Fix: write "so utterance duration alone could separate the nine prompts, and no duration-only baseline is reported" <!--calc-->.

8. **Minor: the normalized-RMSE comparison crosses databases.**
   Text at fault: "Listening normalized RMSE (0.0291) is under a quarter of speaking normalized RMSE (0.126; Tables 8, 11), the pattern expected when targets are fixed recordings".
   Evidence: listening is database B (9 sentences, 50 dB). Speaking is database C (30 sentences, clean, Sec. 7). Normalisation is by each test set's range (Sec. 6). Corpus size alone could explain the ratio.
   Fix: add "on a different database with 30 rather than 9 sentences", and soften the sentence to "consistent with".

9. **Minor: the RNN-transducer point can be stronger.**
   Text at fault: "'Attention and CTC beat the RNN transducer' (Sec. 10) compares a random split with one held-out test subject (Sec. 8)".
   Evidence: the quotation marks enclose a paraphrase. Sec. 10 reads "attention model and CTC model demonstrated better performance than RNN transducer model". On data set A, the held-out-subject RNN-T CER is lower than the random-split CTC CER at 7 and 9 sentences: 66.22 vs 67.5 and 64.26 vs 69 (Tables 1, 2).
   Fix: quote the sentence exactly, and add that on data set A the RNN-T is better at 7 and 9 sentences despite the harder split.

10. **Minor: the Kim 2025 state-of-the-art line omits the conditions that decide the result.**
    Text at fault: "from EEG alone during overt speech the best such result is 36.83% phoneme accuracy (2025) [3] [later]" (M12 and Verdict).
    Evidence: Kim Sec. II-IV report 15 participants, 128-channel EEG, per-subject models, one trial per sentence, 444/30 sentence split, and a chance level of 11% (the most frequent phoneme).
    Fix: add "per-subject models, 128 channels, chance 11%".

11. **Minor: version dating of the comparator.**
    Text at fault: Ref [2], "Numbers from arXiv:1906.08871v3 (27 Jul 2019), the version current when the target appeared".
    Evidence: this is correct (v4 is dated 17 Aug 2019). However, the report went through nine versions up to 15 Mar 2020, and v1 gave 1.8% CER at 7 sentences. That instability bears on using it as a yardstick and is recorded only in `verification_status`.
    Fix: one clause in the standing text: "the earlier report's tables were revised between versions (CTC 1.8% CER in v1, 66% in v3)".

12. **Minor: the body is at the cap, and the Appendix has a process note.**
    Text at fault: the body is 6,998 of 7,000 characters. The Appendix says "[10] missed by the keyword step".
    Evidence: rule 11 says the cap is not a target. Findings 1-5 need room.
    Fix: trim the restated table values in "Where the claims outrun". Replace "missed by the keyword step" with "not among the keyword matches".

Count: 12 findings (5 major, 7 minor).
