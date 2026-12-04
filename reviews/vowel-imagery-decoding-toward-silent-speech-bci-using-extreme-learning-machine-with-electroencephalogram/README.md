# Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram

Beomjun Min, Jongin Kim, Hyeong-jun Park, Boreom Lee. BioMed Research International, vol. 2016, article 2618265, 2016. [doi:10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued vowel imagery, no user training | Prompted imagery |  | ● Standard (Field default.) |
| M02 Teacher signal | Class labels only | Class-label supervision |  | ● Standard (Field default.) |
| M03 Train / calibrate | Per subject and pair; λ by CV (§3.3); Lasso fold placement unstated | Per-subject calibration |  | ● Standard (Field default; Yoshimura 2016 selects hyperparameters by nested CV.) |
| M04 Use-time act | Five vowels plus a silent mute cue; 50 trials per class | Cued imagined speech |  | ● Standard (Field default; vowel-versus-mute pairs contrast imagery with no imagery.) |
| M05 Sensing | 64-channel EEG, 1–100 Hz; gamma best (§3.3) | Scalp EEG |  | ● Standard (Field default; no artifact rejection or EMG reference described.) |
| M06 Decoding | Segment statistics + Lasso + ELM variants + segment vote | Hand-crafted features + shallow classifier, of 4 prior | 4 of 4 | ● Standard (ELM 0 of 4 prior; ELM-R +2.4 points over LDA pooled, plain ELM below LDA (inference); SVM at chance.) |
| M07 Runtime aids | None (closed set) | No lexicon |  | ● Standard (Field default.) |
| M08 Output | Binary label per pair | Class label |  | ● Standard (Field default; no multiclass decoder (§3.3).) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued class label | Cue as reference |  | ● Standard (Field default.) |
| M12 Evaluation | 10 × 10-fold CV over whole trials, one day; chance stated, not tested | Accuracy tested against chance, of 4 prior | 3 of 4 | ▼ Behind (Chance stated, not tested; 3 of 4 priors test it (rule met), best comparable [@yoshimura2016decoding].) |
| M13 Hardware & limits | Offline laboratory analysis | Offline |  | ● Standard (Field default; no online test.) |

</details>

## Verdict

The paper changes the decoder (M06) to segment statistics, Lasso, an extreme learning machine (ELM) and a 30-segment vote [[1]](#ref-1). ELM is new to imagined-speech EEG, as the authors note (§3.3; 0 of 4 priors, Appendix), though used on other EEG BCIs (their refs. 18, 27); its edge rests on an at-chance SVM and +2.4 points over LDA for ELM-R, with plain ELM below LDA (inference, Table 3), so M06 is standard. Evaluation (M12) is behind the best comparable work: 3 of 4 prior decoders test accuracy against chance, closest Yoshimura et al. [[2]](#ref-2); this paper states 50% chance and tests only classifiers against each other. The strongest results are vowel-versus-mute contrasts, 18 of the 25 top pairs in Table 2 (inference), and the mute cue, the authors' "control condition" (§3.1), carries no sound and nothing to imagine, so these contrast imagery with no imagery, not vowels. The gamma-band signal (§3.3) is not separated from muscle activity.

## Against the field, component by component

### M06 Decoder: segment statistics, Lasso, ELM and segment vote

**Usual approach:** All 4 prior imagined-speech EEG decoders use hand-crafted features with a shallow classifier (pattern match, Appendix): least-squares prototypes [[3]](#ref-3), LDA [[4]](#ref-4), RF, NB or SVM [[5]](#ref-5), sparse logistic regression [[2]](#ref-2); the paper's reference point is CSP with SVM [[6]](#ref-6), about 82% best and 73% average (§3.3). The paper keeps this template with ELM; none of the 4 priors uses ELM or a segment vote, 1 uses sparse selection (Appendix).

**State of the art:** The best later ELM, a 2020 [later] kernel ELM, reaches 80.17–85.57% on the best word pair per subject (four covert words, 6 subjects, 50 trials per word, settings picked on CV accuracy, chance 50%) [[7]](#ref-7). This paper's best pairs per subject are higher, 86.47–99.02% (Table 2), but mostly vowel versus mute; vowel pairs reach 86.47%, 99.02% and 70.38% for subjects 1–3. On five imagined vowels a 2021 [later] CNN reports 85.66% (50 subjects, chance 20%) on a random 70/30 split of 85%-overlapping windows [[8]](#ref-8).

The comparison does not support "ELM and its variants showed better performance" (§4). SVM and linear SVM did not converge (§3.2) and SVM-R labels 96% of trials positive (inference, Table 3), as the authors note (§3.2), so the remaining comparator is LDA. Pooled over all pairs and subjects, Table 3 gives ELM-R 67.8%, ELM-L 68.5%, LDA 65.4% and plain ELM 63.4% (inference): +2.4 points for ELM-R, −2.0 for ELM. The segmentation gain (§3.3) has no numbers; its explanation is left to future analyses. Credit: test segments come only from test trials (§2.3.1), avoiding the leakage shown in [[9]](#ref-9). Verdict: standard.

### M12 Evaluation: within-subject CV and chance

**Usual approach:** 3 of the 4 prior decoders test accuracy against chance (pattern match, Appendix; rule for behind met): significance per word set [[3]](#ref-3), a binomial model [[4]](#ref-4), and permutation tests on covert /a/, /i/ and no-imagery with 50 trials per task [[2]](#ref-2), the closest design. The paper states 50% chance (§3.2), runs t-tests between classifiers only, and itself reports Deng's results as above chance (§1).

**State of the art:** A 2026 [later] study adds to whole-trial folds a binomial threshold (p < 0.01) and a 500 ms post-imagery window where accuracy should, and does, fall to near chance (pooled median 0.55; 15 subjects, pairwise, chance 50%) [[9]](#ref-9). The paper has neither.

With 100 trials per pair, about 59% is needed to beat chance at 5% one-sided (inference), so pairs such as /e/ versus /u/ at 58.36% for subject 2 (Table 1) are not shown above chance. Verdict: behind; yardstick, the best comparable work [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued vowel imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class-label supervision | – | standard |
| M03 Training and adaptation | Per subject and pair; λ by CV (§3.3); Lasso fold placement unstated | Per-subject calibration | – | standard |
| M04 Use-time action | Five vowels plus a silent mute cue; 50 trials per class | Cued imagined speech | – | standard |
| M05 Sensors | 64-channel EEG, 1–100 Hz; gamma best (§3.3) | Scalp EEG | – | standard |
| M06 Processing and decoding | Segment statistics + Lasso + ELM variants + segment vote | Hand-crafted features + shallow classifier, of 4 prior (pattern match 4) | Best later ELM: best word pair 85.57% [[7]](#ref-7) [later] | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | Binary label per pair | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued class label | Cue as reference | – | standard |
| M12 Evaluation | 10 × 10-fold CV over whole trials, one day; chance stated, not tested | Accuracy tested against chance, of 4 prior (pattern match 3) | Binomial threshold, post-imagery window [[9]](#ref-9) [later] | behind |
| M13 Device and cost | Offline laboratory analysis | Offline | – | standard |

## Where the claims outrun the evidence

- Table 3 cannot be read as labelled: each classifier's rows sum to 3750 trials (15 pairs × 5 subjects × 50), so rows are true classes and the printed "sensitivity" and "specificity" are predictive values (inference). Read so, SVM-R has 98.0% sensitivity and 6.0% specificity (inference), the reverse of "higher specificity" (§3.2).
- 4 of 5 subject-2 entries in Table 2 differ from Table 1 (e.g. /i/ versus mute 99.30% against 99.01%); §3.2 gives 100% for /a/ versus /i/ (Table 1 99.02%); /i/ versus /u/ (97.07%) is missing from the top five.
- Fig. 6 is subject 1 in §3.3, subject 2 in its caption.
- Results come from gamma (30–70 Hz), other bands near chance (§3.3), with gamma over both temporal regions (Fig. 4, subject 5 only); no artifact rejection or EMG reference is described (§2.3.1). A prior ruled out muscle with EMG sensors [[3]](#ref-3), and a [later] study reads peripheral high-frequency power as muscle tension [[9]](#ref-9).
- "Single trial" (Abstract) is one 3 s trial voted over 30 segments, binary (§2.3.1).

## What the field needs next

- M12: per-pair binomial or permutation tests against chance and a post-imagery window, as in [[9]](#ref-9).
- M04: vowel contrasts against an auditory-only control, not a silent mute class.
- M05: EMG channels before gamma is credited.
- M06: ELM against tuned SVM and LDA, Lasso and λ fit inside training folds.

## Questions for the authors

- Was the Lasso selection, and the λ in Fig. 6, fit inside each training fold or on all segments of a subject?
- Which hidden-neuron count, kernel widths and seeds did ELM use, and how were SVM-R and LDA tuned?
- Which band fed the features, 1–100 Hz (§2.3.1) or 30–70 Hz (§3.3), and which 60 of the 64 channels?
- Over which units were the t-tests run, with what correction?

## Appendix: literature search

Target-time population for both topics: imagined, covert, unspoken or internal speech decoders from scalp EEG (one EEG and MEG study) first public before 2016-06 (target published 2016-12-19), from a full-text pattern over the whole wiki; ECoG, fMRI, perception, ERP-only and review papers excluded; versions once. 4 prior unique studies [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2); 2 [concurrent], [[10]](#ref-10) and arXiv 1705.07771; 0 unclassified among them. 4 further priors cited by the paper are outside the ledger and unclassified, as the paper does not describe their chance testing: DaSalla et al. 2009 [[6]](#ref-6), Brigham and Kumar 2010, Riaz et al. 2014, Idrees and Farooq 2016. Same-group priors: Kim, Lee and Lee 2014 (EEG vowel perception, outside the production population) and Qureshi, Min, Jo and Lee 2016 (hierarchical ELM, structural MRI).

M06, elm-classifier-imagined-speech-eeg. Inclusion rule: closed-set imagined-speech decoders from scalp EEG; design compared is the classifier family (ELM and kernel variants against SVM, LDA, sparse logistic regression and others), sub-trial segmentation with a majority vote, and sparse feature selection. Ledger population, all years: 167 unique studies (pattern match); ELM term in 45 (mention count, upper bound). Among the 4 prior (pattern match): hand-crafted features with a shallow classifier 4; ELM 0; segment vote 0; sparse selection 1; SVM 1; LDA 1. Read: [[2]](#ref-2) (prior), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) ([later]). Known-item recall 0.4.

M12, imagined-speech-eeg-chance-reference (published table). Inclusion rule: closed-set imagined-speech decoders from scalp EEG; design compared is whether accuracy is tested against chance, chance is stated without a test, or chance is not referenced. Ledger population, all years: 167 unique studies (pattern match). Among the 4 prior (pattern match): tested against chance 3; stated without a test 1; no chance reference 0. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) (prior), [[9]](#ref-9) ([later]). Known-item recall 0.25.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Target. [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
2. <a id="ref-2"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; best comparable work for M12 (permutation tests against chance). [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)
3. <a id="ref-3"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; test against chance (M12). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
4. <a id="ref-4"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial test against chance (M12). [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
5. <a id="ref-5"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; chance stated without a test (M12). [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
6. <a id="ref-6"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334–1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; cited by the target (ref. 9) and described there (Sec. 3.3).
7. <a id="ref-7"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10(2), 217–226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Later; kernel ELM on covert words; state of the art for M06. [later] [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md) [wiki: pmc-7235109-elm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7235109-elm/article.md)
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Later; five imagined vowels (M06). [later] [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md)
9. <a id="ref-9"></a>Tates, A., Matran-Fernandez, A., Halder, S., Daly, I. “Unpacking the Success of Riemannian Tangent Space Decoding for Speech Imagery.” *IEEE MetroXRAINE 2026, Chemnitz, Germany (in press; accepted manuscript, University of Essex repository 43678)*, 2026. <https://repository.essex.ac.uk/43678/> Later; trial-grouped CV and post-imagery window (M12); vowel contrast (M06). [later] [wiki: essex-43678-riemann](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/essex-43678-riemann/article.md)
10. <a id="ref-10"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1(1), 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Concurrent; cited by the target. [concurrent] [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)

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
- [`components/M06/elm-classifier-imagined-speech-eeg.csv`](../../components/M06/elm-classifier-imagined-speech-eeg.csv): M06 topic "elm-classifier-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 4, 5 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators (M13): standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding (M06) and phoneme LM (M07) on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set (M12); LM effect not isolated from smoothing.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis (M06) and linear speaker calibration (M03) extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice (M12).
- [Word pair classification during imagined speech using direct brain recordings](../word-pair-classification-during-imagined-speech-using-direct-brain-recordings/) (2016). Whole-word output (M08) is new only to intracranial recordings (Suppes 1997, EEG/MEG); DTW kernel (M06) gain unshown; imagery window confounded by heard and upcoming overt word.
- [High performance communication by people with paralysis using an intracortical brain-computer interface](../high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/) (2017). ReFIT-KF + HMM click (M06) and ccpm/bitrate protocol (M12) are standard for 2017; 1.4-4.2x record gains are cross-study and the HMM is never isolated; later decoders reach 110 chars/min.
- [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/) (2017). All three changes are standard: the 2015 same-group normalization, BLSTM after earlier BLSTM lipreaders, and a new laryngectomee test resting on one pooled value from two patients.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
