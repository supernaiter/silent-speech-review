# EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech

Young-Eun Lee, Seo-Hyun Lee. arXiv preprint, 2021; 10th International Winter Conference on Brain-Computer Interface, 2022. [doi:10.1109/BCI53720.2022.9735124](https://doi.org/10.1109/BCI53720.2022.9735124) · [arXiv:2112.09239](https://arxiv.org/abs/2112.09239)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined and overt speech, nine subjects | Cued imagined speech |  | ● Standard (Protocol of the group's earlier dataset (Sec. II.A).) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Not stated: per subject or pooled | Per-subject training |  | ✕ Not reported (Squared hinge loss and 1000 epochs are stated; the training unit is not (Abstract, Sec. II.C).) |
| M04 Use-time act | Imagined or overt word, offline | Imagined speech |  | ● Standard (Overt and imagined decoded separately.) |
| M05 Sensing | Ten a-priori Broca/Wernicke channels | 62-, 64- or 128-channel montage | 16 of 33 | ● Standard (4 of 33 prior decoders used an a-priori anatomical subset (Appendix); no full-montage comparison.) |
| M06 Decoding | EEGNet-style CNN plus self-attention | Shallow classifier | 22 of 33 | ● Standard (Attention in 0 of 33 prior decoders, but no attention-free baseline; transformer on spoken-speech EEG earlier [@krishna2020eeg].) |
| M07 Runtime aids | None, closed set | No language model |  | ● Standard (Closed-set classification.) |
| M08 Output | One of 13 classes | Class label |  | ● Standard (Closed set.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels; rest source not stated | Cue-defined classes |  | ● Standard (25 trials per word; rest count not given (Sec. II.A).) |
| M12 Evaluation | Five folds; 11.11% chance for 13 classes; means only | Any chance term; class-count chance in 3 read priors | 20 of 33 | ▼ Behind (Meets the counted design but states the wrong value (7.69% for 13 classes, inference); no spread; best comparable [@cooney2020evaluation].) |
| M13 Hardware & limits | Offline analysis | Offline analysis |  | ● Standard (No device, online or latency test.) |

</details>

## Verdict

EEG-Transformer [[1]](#ref-1) adds a self-attention module after an EEGNet-style network (M06) and decodes 13 classes from ten a-priori Broca/Wernicke channels (M05). M06 is standard: none of 33 prior imagined-speech EEG decoders used attention (Appendix), but without an attention-free baseline, parameter count or ablation the claimed gain is not shown. M05 is standard: 4 of 33 prior decoders used an a-priori anatomical subset (Appendix). M12 is behind the best comparable work [[2]](#ref-2): the stated 11.11% chance level does not fit 13 classes and repeats the reasoning of the authors' nine-speaker paper [[3]](#ref-3), and no per-subject spread is given. The abstract's single-channel and ear-EEG claim has no result in the paper.

## Against the field, component by component

### M06 Decoding: self-attention after an EEGNet-style network

**Usual approach:** Prior imagined-speech EEG decoders used a shallow classifier on hand-crafted features (22 of 33, pattern match, Appendix) or a convolutional or recurrent network (13 of 33); none of the 33 had a self-attention or transformer layer.

**State of the art:** On the same 13-class word set, the group's [later] Diff-E (2023) reaches 60.63% against 32.78% for EEGNet (22 participants, per subject, one 80/20 split, test-selected epochs in the released code) [[4]](#ref-4); the paper's 35.07% (nine subjects, five folds) is on another protocol. On another 11-class set (14 subjects, chance 9.1%, inference), EEGConformer scores 10.62% against 11.26% for EEGNet over three seeds, both near chance (2025) [[5]](#ref-5).

A transformer had already decoded EEG recorded during spoken sentences [[6]](#ref-6). Up to 2021 the only other imagined-speech attention decoder is [concurrent] same-laboratory work (Appendix), with the ablation this paper lacks: EEGNet 0.5106, with attention 0.5648 (four words, ten subjects, subject-independent) [[7]](#ref-7). EEG-Transformer claims improved performance (§IV) and aims at fewer parameters (Abstract) with no EEGNet row, parameter count or complexity measure (§III.B); the authors expect gains from tuning the module (§IV). An unmeasured novelty is standard. Verdict: standard.

### M05 Sensors: a-priori language-area channel subset

**Usual approach:** 16 of 33 prior decoders name a 62-, 64- or 128-channel montage (pattern match, Appendix); 4 used an a-priori anatomical subset, such as language-area sets [[8]](#ref-8) or frontal and temporal electrodes [[9]](#ref-9).

**State of the art:** On five-class Track 3 data, 19 backward-selected channels give 75.2% against 71.2% with all 64 (kNN, 10-fold, 2024) [[10]](#ref-10) [later]; the paper has no full-montage comparison.

The authors had tested the same ten channels one at a time for speaker identification in 2021-05 [[3]](#ref-3). Verdict: standard.

### M12 Evaluation: chance level, spread and selection

**Usual approach:** 20 of 33 prior decoders state a chance level or an above-chance term (pattern match, Appendix). The paper meets that count but states 11.11% chance for 13 classes, with means over five folds (§II.C, §III.A).

**State of the art:** [later] MultiDiffNet (2025) separates train, validation, seen-subject and unseen-subject tests and reports three seeds: 15.55% seen and 11.62% unseen on 11-class imagined speech, chance 9.1% (inference) [[5]](#ref-5).

Uniform chance for 13 classes of 25 trials each is 7.69%, and 11.11% is 1/9 (inference). The authors' 2021-05 paper gives the same reasoning for nine speakers, where it holds [[3]](#ref-3); the [concurrent] same-group paper states 7.7% for these 13 classes [[11]](#ref-11). Read priors tied chance to the class count: a binomial bound at p = 1/3 [[12]](#ref-12), 33.3% for three classes [[13]](#ref-13), and 16.67% for six words with nested cross-validation [[2]](#ref-2), the best comparable work. EEG-Transformer names no selection data and gives no per-subject accuracy or spread (§III.A). Verdict: behind (best comparable work).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined and overt speech, nine subjects | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Not stated: per subject or pooled | Per-subject training | – | not reported |
| M04 Use-time action | Imagined or overt word, offline | Imagined speech | – | standard |
| M05 Sensors | Ten a-priori Broca/Wernicke channels | 62-, 64- or 128-channel montage (pattern match 16) | 19 of 64 channels, 75.2% vs 71.2%, five classes, Track 3 [[10]](#ref-10) | standard |
| M06 Processing and decoding | EEGNet-style CNN plus self-attention | Shallow classifier (pattern match 22) | 60.63%, 13 classes, per subject, test-selected epochs [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None, closed set | No language model | – | standard |
| M08 Output | One of 13 classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels; rest source not stated | Cue-defined classes | – | standard |
| M12 Evaluation | Five folds; 11.11% chance for 13 classes; means only | Any chance term; class-count chance in 3 read priors (pattern match 20) | Validation split, unseen subjects, three seeds, chance 9.1% [[5]](#ref-5) | behind |
| M13 Device and cost | Offline analysis | Offline analysis | – | standard |

## Where the claims outrun the evidence

- "the proposed method improved the BCI performance" (§IV) has no baseline, parameter count or test of the attention gain (§III).
- "only single channel EEG or ear-EEG can be used to decode the imagined speech for practical BCIs" (Abstract): §II.D announces single-channel and connectivity tests; §III reports neither. The authors' single-channel results are for speaker identification [[3]](#ref-3).
- The 11.11% chance overstates chance: 35.07% is 4.6 times 7.69% (inference), not 3.2 times (§II.C).
- The Fig. 1 caption describes splitting "an image into fixed-size patches", not the C x T EEG input of §II.C.
- The overt-imagined gap, 14.43 points or 29% of 49.5% (inference), is "not so huge" (§III.A), with no per-subject values.

## What the field needs next

- M06: EEGNet with and without the module on the same folds, matched parameter budget and tuning, paired per subject [[7]](#ref-7).
- M12: accuracy against 1/13 chance with a binomial or permutation bound, per-subject spread and nested selection [[2]](#ref-2).
- M05: the ten-channel subset against the 64-channel montage on the same trials, and the single-channel or ear-EEG test the abstract claims.

## Questions for the authors

- Is the model trained per subject or on pooled subjects, and are folds stratified by class?
- Where do the rest-class epochs come from, and how many are there beside the 300 word trials?
- Which of the 1000 training epochs is reported, and what are the per-subject accuracies and parameter counts with and without attention?

## Appendix: literature search

Setting: scalp-EEG decoders of imagined, covert or inner speech into a closed set, one population for all three topics. Target first public 2021-12 (arXiv v1); prior before 2021-06, [concurrent] 2021-06 to 2022-06. Population: 33 prior decoders, the published target-time study list of the M12 chance-reference table (before 2021-04) with 2021-04 to 2021-05 checked; a dataset without a decoding result and a speaker-identification study [[3]](#ref-3) fall outside it; 0 unclassified. Same-group decoders cited by the target on the same protocol and absent from the ledger, named by citation: [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16) (target refs. 38, 20 and 16).

**M06 imagined-speech-eeg-self-attention-decoder** (new topic). Inclusion rule: the population above; the design compared is the decoder family (shallow classifier, convolutional or recurrent network, self-attention or transformer layer); related-work mentions do not count. Ledger counts: slot-filled 7,345 unique studies; pattern match 167 unique studies (256 folders), plus 39 full-text-only folders. Designs at target time (pattern match, body text): shallow classifier 22, convolutional or recurrent network 13 (CNN 10, RNN 8), 7 in both, neither family by the pattern 5; self-attention or transformer 0 of 33. Full-text scan up to 2021: decoder hits are the target and [concurrent] [[7]](#ref-7) only. Counterexample outside the population, read: [[6]](#ref-6) (spoken-speech EEG). Read: [[4]](#ref-4) (Sec. 4.1, Table 1), [[5]](#ref-5) (Sec. 4.1, imagined-speech table). Known-item recall 1.0 (2 of 2).

**M05 imagined-speech-eeg-a-priori-electrode-subset** (published topic table, reused and appended). Inclusion rule: the population above; the design compared is the electrode set: full montage, data-driven selection or an a-priori anatomical subset. Ledger counts: slot-filled 7,329 unique studies; pattern match 167 unique studies (256 folders). At target time: 62-, 64- or 128-channel montage named 16 of 33 (pattern match); a-priori anatomical subset 4; montage not named by the pattern 13. Same-group study outside the population, read: [[3]](#ref-3) (ten channels tested singly). Read: [[8]](#ref-8) (Sec. 2); passages in the published table: [[9]](#ref-9) (Methods), [[10]](#ref-10) (Table 2).

**M12 imagined-speech-eeg-chance-reference** (published topic table, reused and appended). Inclusion rule: the population above; the design compared is whether accuracy is referenced to a chance level, a test against chance or a permutation null. Ledger counts: slot-filled 6,960 unique studies; pattern match 167 unique studies (256 folders). At target time: chance term 20 of 33, none 13, permutation null 1, held-out-subject term 13, validation-set or early-stopping term 10 (pattern match, upper bounds, overlapping). Rule of three for behind, chance tied to the class count: [[12]](#ref-12), [[13]](#ref-13) (passages in the published table) and [[2]](#ref-2) (read). Read: [[3]](#ref-3) (Sec. 2.2.2), [[11]](#ref-11) (Secs. II-III, Table I), [[5]](#ref-5) (Sec. 4.1). Known-item recall of the published table 0.0, from an earlier review's seed list; the missed seeds are a 2024 study and three 1997-2016 studies that are in the 33 through earlier published entries.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9735124](https://doi.org/10.1109/BCI53720.2022.9735124). arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). Target. arXiv v1 (15 Dec 2021); conference version February 2022. [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
2. <a id="ref-2"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; nested cross-validation and class-count chance; best comparable work for M12. [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
3. <a id="ref-3"></a>Lee, S., Lee, Y., Lee, S. “Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG.” *arXiv preprint*, 2021. arXiv:[2105.14787](https://arxiv.org/abs/2105.14787). Prior (same authors); nine-speaker identification with the same framework and chance reasoning; the ten channels tested one at a time. [wiki: arxiv-2105.14787](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.14787/article.md)
4. <a id="ref-4"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Proc. Interspeech 2023*, 2023, 1159–1163. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). arXiv:[2307.14389](https://arxiv.org/abs/2307.14389). Same group; 13-class word set with 22 participants; state of the art for M06. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg) [wiki: arxiv-2307.14389](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.14389/article.md) [wiki: arxiv-2307-14389-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307-14389-diffe/article.md) [wiki: isca-kim23g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g_interspeech/article.md) [wiki: isca-kim23g-diffe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kim23g-diffe/article.md)
5. <a id="ref-5"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Common-protocol benchmark with three seeds, incl. EEGConformer and EEGNet on 11-class imagined speech; state of the art for M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; transformer on EEG recorded during spoken sentences; counterexample for M06. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
7. <a id="ref-7"></a>Lee, D., Kim, S., Lee, K. “Decoding High-level Imagined Speech using Attention-based Deep Neural Networks.” *2022 10th International Winter Conference on Brain-Computer Interface (BCI)*, 2022, 1–4. doi:[10.1109/BCI53720.2022.9734310](https://doi.org/10.1109/BCI53720.2022.9734310). arXiv:[2112.06922](https://arxiv.org/abs/2112.06922). Same laboratory; multi-head attention after EEGNet with an ablation on four words. [concurrent] [wiki: arxiv-2112.06922](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.06922/article.md) [wiki: arxiv-2112-06922-adnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112-06922-adnn/article.md)
8. <a id="ref-8"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10(2), 217–226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Prior; language-area channel sets (M05). [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md) [wiki: pmc-7235109-elm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7235109-elm/article.md)
9. <a id="ref-9"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; frontal and temporal electrodes only (M05). [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
10. <a id="ref-10"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Channel selection on Track 3 data; state of the art for M05. [later] [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
11. <a id="ref-11"></a>Lee, S., Lee, Y., Lee, S. “Toward Imagined Speech based Smart Communication System: Potential Applications on Metaverse Conditions.” *arXiv preprint*, 2021. arXiv:[2112.08569](https://arxiv.org/abs/2112.08569). Same group; CSP and SVM on the 13-class word set with 7.7% chance. [concurrent] [wiki: arxiv-2112.08569](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.08569/article.md)
12. <a id="ref-12"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound (M12). [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
13. <a id="ref-13"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; chance tied to three classes (M12). [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)
14. <a id="ref-14"></a>Lee, S., Lee, M., Jeong, J., Lee, S. “Towards an EEG-based Intuitive BCI Communication System Using Imagined Speech and Visual Imagery.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019, 4409–4414. doi:[10.1109/SMC.2019.8914645](https://doi.org/10.1109/SMC.2019.8914645). Prior (same group); reference 38 of the target; named by citation.
15. <a id="ref-15"></a>Lee, S., Lee, M., Lee, S. “EEG Representations of Spatial and Temporal Features in Imagined Speech and Overt Speech.” *Pattern Recognition (ACPR 2019), Lecture Notes in Computer Science*, 2020, 387–400. doi:[10.1007/978-3-030-41299-9_30](https://doi.org/10.1007/978-3-030-41299-9_30). Prior (same group); reference 20 of the target; named by citation.
16. <a id="ref-16"></a>Lee, S., Lee, M., Lee, S. “Neural Decoding of Imagined Speech and Visual Imagery as Intuitive Paradigms for BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2020, 28(12), 2647–2659. doi:[10.1109/TNSRE.2020.3040289](https://doi.org/10.1109/TNSRE.2020.3040289). Prior (same group); reference 16 of the target, whose protocol it follows; named by citation.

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
- [`components/M05/imagined-speech-eeg-a-priori-electrode-subset.csv`](../../components/M05/imagined-speech-eeg-a-priori-electrode-subset.csv): M05 topic "imagined-speech-eeg-a-priori-electrode-subset", every candidate paper with its decision (7329 slot-filled, 167 pattern match, usual design in 31, 3 read in full)
- [`components/M06/imagined-speech-eeg-self-attention-decoder.csv`](../../components/M06/imagined-speech-eeg-self-attention-decoder.csv): M06 topic "imagined-speech-eeg-self-attention-decoder", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 22, 5 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling (M04), closed-lexicon beam search (M07) and a hand-squeeze stop (M09) are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding (M06); CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). M06 standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors, pattern match). M12 standard; four-class trial counts exceed the inner-speech trials (inference).
- [Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification](../open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification/) (2022). Fine-tuned BART decoder (M06) and 50,265-token output (M08) standard; evaluation (M12) behind: teacher-forced scores, and without it EEG equals random input (BLEU-1 11.6 vs 11.8).
- [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/) (2022). One-shaft MI selection (M05), a frozen log-mel stage (M02) and the group's compact network (M06) are standard; 58% (bioRxiv v1; 55% in the journal) rests on one sEEG patient.
- [Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework](../synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework/) (2022). Attention encoder-decoder for sEEG (M06) is standard: the design preceded it in EEG and video and the baseline is handicapped; evaluation (M12) is behind, with no null for r or MSE.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
