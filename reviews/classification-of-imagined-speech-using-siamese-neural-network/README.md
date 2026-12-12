# Classification of Imagined Speech Using Siamese Neural Network

Dong-Yeon Lee, Minji Lee, Seong-Whan Lee. 2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC), 2020, pp. 2979-2984 (first public August 2020). [doi:10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982) [arXiv:2008.12487](https://arxiv.org/abs/2008.12487)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined words (public dataset) | Cued imagery trials |  | ● Standard (Visual and audible cue, then 4 s imagery.) |
| M02 Teacher signal | Class labels; pair labels derived from them | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-subject training from scratch | Per-subject training |  | ● Standard (15 subjects, one model each.) |
| M04 Use-time act | Cued imagined speech of six words | Cued imagined speech |  | ● Standard (Same cue paradigm at test.) |
| M05 Sensing | 6-ch scalp EEG, 128 Hz (dataset) | Scalp EEG |  | ● Standard (No ocular channel or removal.) |
| M06 Decoding | Raw EEG, Siamese CNN with contrastive loss, 5-NN on 8-d embedding | Class-label training, no pair objective | 29 of 30 | ● Standard (Earliest pair objective in imagined speech; earlier triplet and Siamese objectives in other EEG paradigms; not above the best earlier six-word result.) |
| M07 Runtime aids | Closed set of six words, no language model | No lexicon |  | – Not applicable (Isolated classes.) |
| M08 Output | One class label per trial | Class label |  | ● Standard (Six-way output.) |
| M09 Confirmation | None (offline) | Offline |  | – Not applicable (No feedback.) |
| M10 Correction | None (offline) | Offline |  | – Not applicable (No correction step.) |
| M11 Eval reference | Cue labels of the dataset | Cue as reference |  | ● Standard (Imagery assumed to follow the cue.) |
| M12 Evaluation | Per-subject 5-fold CV; in-house comparators; ANOVA and Bonferroni t-tests | Within-subject cross-validation |  | ● Standard (Selection data unstated; best earlier six-word result not compared.) |
| M13 Hardware & limits | Offline, public dataset | Offline |  | – Not applicable (No device.) |

</details>

## Verdict

At publication, the headline 31.40% on the six imagined Coretto words (per-subject 5-fold cross-validation, chance 16.67%) [[1]](#ref-1) did not exceed the 33.63% that a 2024 systematic review lists for an earlier wavelet-feature SVM (subject-dependent K-fold cross-validation, K not given) [[2]](#ref-2), [[3]](#ref-3) [later], a 2.23-point gap inside the paper's subject spread of 2.73<!--calc-->; today the same authors' spectral-input version of this encoder reaches 45.00% on the same words and protocol [[4]](#ref-4) [later]. The decoder it changes (M06: a contrastive Siamese encoder on raw EEG with five-nearest-neighbour readout) is standard: no earlier imagined-speech EEG decoder trains a pair-based objective (Appendix), but earlier EEG work the authors cite already trains triplet and Siamese contrastive objectives [[5]](#ref-5), [[6]](#ref-6), and the result does not exceed the best earlier six-word number. The claim that it "significantly outperformed other methods" (Abstract) rests on four in-house reruns at 17.46 to 21.47%, all within five points of chance<!--calc-->, while the earlier 33.63% is not compared. The credit given to the contrastive loss has no same-network cross-entropy control here, and hyperparameter selection data are not stated.

## Against the field, component by component

### M06 Processing and decoding: contrastive Siamese encoder with k-NN readout

**Usual approach:** Of 30 earlier imagined-speech EEG decoders (Appendix), 19 pair hand-crafted features with a shallow classifier and 10 train a network to predict the class (one undescribed); the closest learned-embedding designs, Saha et al.'s CNN-LSTM with a deep autoencoder, still train with cross-entropy and classify the latent code with gradient-boosted trees [[7]](#ref-7), [[8]](#ref-8). The paper instead trains a contrastive loss on random trial pairs (margin 0.5) and classifies the 8-dimensional embedding by five-nearest-neighbour voting (§II.B).

**State of the art:** On the same six words under per-subject 5-fold cross-validation, the best result is the same authors' 45.00% (2021), which keeps this encoder and readout and swaps raw EEG for spectral features [[4]](#ref-4) [later]; delay-differential analysis reaches 34% (2024) [[9]](#ref-9) [later]. The headline is 13.6 points behind the 2021 figure<!--calc-->.

None of the 30 earlier decoders and none of the 12 [concurrent] ones uses a pair-based objective (Appendix). Across EEG, the authors' own citations (§I, §II.B.2) include a triplet similarity-constraint encoder on music perception and imagination [[5]](#ref-5) and a Siamese contrastive CNN for motor imagery that splits the task into one-versus-rest and one-versus-one decisions [[6]](#ref-6); the change here is a k-NN readout on one embedding. Judged across EEG, not imagined speech alone, the design therefore has precedents. On results, the earlier 33.63% [[2]](#ref-2), as listed by [[3]](#ref-3), is 2.23 points above the headline<!--calc-->, within its subject standard deviation of 2.73 (Table II); a 59.7% tensor-decomposition result [[10]](#ref-10) covers only three subjects and is listed for vowels in another table [[9]](#ref-9), so it is not matched; the [concurrent] EEGNet result of 24.90% [[11]](#ref-11) is below the headline. The gain over the CNN comparator (19.81%, Table IV) mixes loss and architecture: no cross-entropy run of the same network is reported. The authors' later same-network control, 22.01% with cross-entropy against 45.00% on spectral input (Table III) [[4]](#ref-4) [later], is the evidence this paper lacks. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words (public dataset) | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels; pair labels derived from them | Class labels | – | standard |
| M03 Training and adaptation | Per-subject training from scratch | Per-subject training | – | standard |
| M04 Use-time action | Cued imagined speech of six words | Cued imagined speech | – | standard |
| M05 Sensors | 6-ch scalp EEG, 128 Hz (dataset) | Scalp EEG | – | standard |
| M06 Processing and decoding | Raw EEG, Siamese CNN with contrastive loss, 5-NN on 8-d embedding | Class-label training, no pair objective (29) | 45.00%, six Coretto words, per-subject 5-fold CV [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | Closed set of six words, no language model | No lexicon | – | not applicable |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | Cue labels of the dataset | Cue as reference | – | standard |
| M12 Evaluation | Per-subject 5-fold CV; in-house comparators; ANOVA and Bonferroni t-tests | Within-subject cross-validation | – | standard |
| M13 Device and cost | Offline, public dataset | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Significantly outperformed other methods" (Abstract) and the 9.93 to 13.94 point margins (§III.B) are over reruns at 17.46 to 21.47% (Table IV), near the dataset paper's figure as the authors cite it, 19.60% on the words (§I) [[12]](#ref-12); the higher 33.63% [[2]](#ref-2) is absent from the comparison.
- The Discussion credits the contrastive loss over cross-entropy (§IV), yet the only cross-entropy comparator differs in architecture (Table IV).
- "Reduces high-dimensional data (specifically to 8 dimensions) while minimizing the loss of information" (§IV): no information or reconstruction measure is reported.
- Table IV labels the comparators Coretto et al. (ref. 17), García-Salinas et al. (ref. 18), Cooney et al. (ref. 19) and Schirrmeister et al. (ref. 23), but the reference list has Dasalla et al., Shahtalebi et al., Coretto et al. and Saha et al. at those numbers (§III.B).
- The authors state that ocular artefacts were not removed and read this as robustness (§IV); with F3 and F4 among six electrodes (§II.A) and no ocular control, eye-movement differences between cued words remain an open contributor.

## What the field needs next

- M06: contrastive and cross-entropy training of the same network on raw EEG, same folds, repeated seeds.
- M12: comparison against the best published six-word results on shared folds, with settings chosen in inner folds only [[11]](#ref-11).
- M05: a rerun with ocular components regressed out or frontal electrodes dropped, to bound the eye-movement share of the accuracy.

## Questions for the authors

- How were the margin, k, learning rate and iteration count chosen, and on which trials?
- Were the four comparators tuned, and which code implements each?
- What accuracy does the same network reach with cross-entropy?
- Which works do the Table IV labels refer to?

## Appendix: literature search

Target first public 2020-08-28 (arXiv v1); prior before 2020-02-28, [concurrent] 2020-02-28 to 2021-02-28, by day.

M06, imagined-speech-eeg-metric-learning-encoder (topic table, appended). Inclusion rule: decoders that classify imagined, covert or inner speech from scalp EEG into a closed set; design compared is the encoder's training objective (pair-based metric learning versus class-label training: a network with a class-prediction loss, or hand-crafted features with a shallow classifier); intracranial, MEG, fMRI and fNIRS studies, reviews and datasets without a decoder excluded; EEG metric learning in other paradigms is named but not counted; versions count once; every imagined-speech EEG decoder the target cites is decided. Keyword matches over the main text of the whole collection (EEG and imagined-speech terms): 377 unique studies; 128 candidates screened in the topic table. Dated to this target: 18 prior studies in the collection (shallow classifier 11, class-prediction network 7, pair-based metric learning 0), plus 12 prior decoders cited by the target or listed for the dataset (shallow classifier 8, class-prediction network 3, design not given 1); 30 prior in total, 29 classified, class-label training 29 of 29 (pattern match, unique studies). [concurrent]: 12 (shallow classifier 4, class-prediction network 8, metric learning 0). On the same six words, higher figures of 60.42% and 72.36% (Kamble et al. 2022, 2023) are listed as subject-independent and excluded from the matched comparison, and Biswas and Sinha 2022 reach 40.59% subject-dependent [[3]](#ref-3). EEG metric learning outside speech, all prior: [[5]](#ref-5), Thiyagarajan et al. 2017 (clinical EEG clustering, target ref. 31), [[6]](#ref-6). Recall sample: metric-learning terms (Siamese, contrastive loss, triplet loss, metric learning, prototypical network) together with imagined-speech terms in the main text match 57 studies; none besides the target is first public before 2020-09. Read: [[7]](#ref-7) and [[8]](#ref-8) (prior, deciding designs), [[5]](#ref-5) (method section of its arXiv precursor) and [[6]](#ref-6) (method section; prior, deciding precedents), [[4]](#ref-4) ([later], state of the art, incl. Table III), [[3]](#ref-3) ([later], table of six-word results, at the matching passage). Known-item recall 1.0 (4 of 4: [[7]](#ref-7), [[8]](#ref-8), Nguyen et al. 2018, [[11]](#ref-11)).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2979-2984. doi:[10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982). arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). Target. arXiv v1 (28 August 2020) read. [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
2. <a id="ref-2"></a>Biswas, S., Sinha, R. “Lateralization of Brain During EEG Based Covert Speech Classification.” *2018 15th IEEE India Council International Conference (INDICON)*, 2018, 1-5. doi:[10.1109/INDICON45594.2018.8986984](https://doi.org/10.1109/INDICON45594.2018.8986984). Prior; six Coretto words, SVM on wavelet and mode-decomposition features; result as listed by Alzahrani et al. 2024. Not cited by the target.
3. <a id="ref-3"></a>Alzahrani, S., Banjar, H., Mirza, R. “Systematic Review of EEG-Based Imagined Speech Classification Methods.” *Sensors*, 2024, 24(24), 8168. doi:[10.3390/s24248168](https://doi.org/10.3390/s24248168). Later; systematic review with a table of six-class results on the Coretto words. [later] [wiki: pmc-11679664-srcls](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-srcls/article.md) [wiki: pmc-11679664-eegrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-eegrev/article.md) [wiki: doi-10.3390-s24248168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24248168/article.md)
4. <a id="ref-4"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Later; same authors; Siamese encoder over spectral features on the same six words; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
5. <a id="ref-5"></a>Stober, S. “Learning discriminative features from electroencephalography recordings by encoding similarity constraints.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 6175-6179. doi:[10.1109/ICASSP.2017.7953343](https://doi.org/10.1109/ICASSP.2017.7953343). Prior; EEG encoder trained with triplet similarity constraints, music perception and imagination; cited by the target (ref. 28); method read in its arXiv precursor 1511.04306.
6. <a id="ref-6"></a>Shahtalebi, S., Asif, A., Mohammadi, A. “Siamese Neural Networks for EEG-based Brain-computer Interfaces.” *arXiv preprint*, 2020. arXiv:[2002.00904](https://arxiv.org/abs/2002.00904). Prior (arXiv v1 3 February 2020, more than six months before the target); Siamese CNN with contrastive loss for four-class motor imagery EEG, binary OVR/OVO decomposition; cited by the target (ref. 18).
7. <a id="ref-7"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *2019 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; cross-entropy CNN-LSTM, deep autoencoder and gradient-boosted trees; cited by the target (ref. 23). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
8. <a id="ref-8"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; hierarchical cross-entropy CNN with deep autoencoder; cited by the target (ref. 24). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
9. <a id="ref-9"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; delay-differential analysis on the Coretto words, per-subject 5-fold CV. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
10. <a id="ref-10"></a>García-Salinas, J. S., Villaseñor-Pineda, L., Reyes-García, C. A., Torres-García, A. A. “Tensor Decomposition for Imagined Speech Discrimination in EEG.” *Advances in Computational Intelligence (MICAI 2018), Lecture Notes in Computer Science 11289*, 2018, 239-249. doi:[10.1007/978-3-030-04497-8_20](https://doi.org/10.1007/978-3-030-04497-8_20). Prior; CWT and PARAFAC features with a linear SVM on the Coretto data, first three subjects; result as listed by Alzahrani et al. 2024.
11. <a id="ref-11"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Concurrent; CNNs with hyperparameter search on the same six words. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md)
12. <a id="ref-12"></a>Pressel Coretto, G. A., Gareis, I. E., Rufiner, H. L. “Open access database of EEG signals recorded during imagined speech.” *12th International Symposium on Medical Information Processing and Analysis (Proc. SPIE 10160)*, 2017, 1016002. doi:[10.1117/12.2255697](https://doi.org/10.1117/12.2255697). Prior; the dataset used and its wavelet-feature baselines; cited by the target (ref. 19).

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/imagined-speech-eeg-metric-learning-encoder.csv`](../../components/M06/imagined-speech-eeg-metric-learning-encoder.csv): M06 topic "imagined-speech-eeg-metric-learning-encoder", every candidate paper with its decision (7345 slot-filled, 377 pattern match, usual design in 30, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A BCI based Smart Home System Combined with Event-related Potentials and Speech Imagery Task](../a-bci-based-smart-home-system-combined-with-event-related-potentials-and-speech-imagery-task/) (2020). No shared benchmark: 88.1% on 36 smart-home objects after seven flash sequences on a phone. Imagined speech at each flash is new; a meaningless 'Ah' did not do significantly worse than the name.
- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads and t-CWT band analysis with pseudo-PAC are standard; evaluation is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Brain2Word: Decoding Brain Activity for Language Generation](../brain2word-decoding-brain-activity-for-language-generation/) (2020). First 180-word fMRI word classifier for unseen subjects (5.22% Top-1, not reproduced: the authors later report 2.62%) and first fMRI decoder to steer GPT-2; no wrong-anchor control.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading and CTC decoding; 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Correlation based Multi-phasal models for improved imagined speech EEG recognition](../correlation-based-multi-phasal-models-for-improved-imagined-speech-eeg-recognition/) (2020). Best held-out-subject KARA ONE result of 2020 on five binary tasks; training with spoken EEG absent at test was new, but accuracy-only scoring on unbalanced tasks leaves the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
