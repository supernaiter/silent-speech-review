# Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG

Pramit Saha, Sidney Fels. AAAI-19 student abstract, 2019 (first public January 2019). [arXiv:1904.04352](https://arxiv.org/abs/1904.04352) · [doi:10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery, no user training | Prompted imagery |  | ● Standard (Dataset protocol of Nguyen et al. 2017.) |
| M02 Teacher signal | Class labels; reconstruction-only autoencoder stage | Class labels |  | ● Standard (The autoencoder stage is credited to Zhang et al. 2018 (PerCom) by the target.) |
| M03 Train / calibrate | Not stated | Per-subject supervised training |  | ✕ Not reported (Whether models are trained per subject or pooled is not given.) |
| M04 Use-time act | Cued imagined-speech trials, offline | Cued imagined speech |  | ● Standard (Offline trials only.) |
| M05 Sensing | Scalp EEG; 64×64 covariance (Fig. 1) | Scalp EEG |  | ● Standard (Lag and window of the covariance not given.) |
| M06 Decoding | Covariance → parallel CNN and LSTM → autoencoder → softmax, stage-wise | Shallow classifier; of 14 prior | 11 of 14 | ● Standard (No deep decoder among 14 priors (pattern match); neural-network KARA ONE models preceded it; covariance input from the baseline; no ablation.) |
| M07 Runtime aids | None (closed set) | No lexicon |  | ● Standard (Closed set of 2 or 3 classes.) |
| M08 Output | Class labels | Class label |  | ● Standard (No speech output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt identity of the dataset | Prompt identity as reference |  | ● Standard (Vowels, short words and long words of Nguyen et al. 2017.) |
| M12 Evaluation | One 80/20 split, 20% named validation; no spread or chance | Cross-validation term; of 14 prior | 10 of 14 | ▼ Behind (Best comparable work: Nguyen et al. 2017 on the same data (10-fold CV, mean ± std, kappa against chance).) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (No device.) |

</details>

## Verdict

The paper changes the decoder (M06): parallel CNN and LSTM branches on a channel cross-covariance input, then an autoencoder and a fully connected classifier, trained stage by stage [[1]](#ref-1). None of the 14 prior decoders in the study population runs a deep network (Appendix), though neural-network models of KARA ONE phonological categories preceded it [[2]](#ref-2); the covariance input is the baseline's own descriptor [[3]](#ref-3) and no stage is ablated, so the design is standard. Evaluation (M12) is behind the best comparable work [[3]](#ref-3): one 80/20 split whose 20% is called a validation set, with no spread or chance reference, against baseline values copied from Nguyen et al.'s 10-fold cross-validation. The long-word gain from 66.2% to 80.0% (inference) is a comparison across partitions, not evidence that the hierarchy helps. Later work on the same dataset under per-subject 10-fold cross-validation reports mean kappa 0.78 on long words [[4]](#ref-4), against about 0.60 implied here (inference).

## Against the field, component by component

### M06 Processing: deep hierarchical decoder on channel covariance

**Usual approach:** Hand-crafted features with a shallow classifier: in the 14-study population, 11 carry a shallow-classifier term and 0 use a deep network in their own pipeline (pattern match, Appendix). The baseline is of this kind: tangent-space covariance descriptors with a relevance vector machine [[3]](#ref-3).

**State of the art:** Panachakel and Ganesan (2021) [later], same dataset, two classes (chance 50%), per-subject 10-fold cross-validation, an ImageNet-pretrained ResNet50 on connectivity features with sliding-window augmentation: mean kappa 0.78 ± 0.01 on long words [[4]](#ref-4). The paper's six long-word accuracies average 80.0%, kappa about 0.60, a gap of about 0.18 on unequal protocols (inference).

Channel covariance as descriptor appears in 1 of 14 priors, the paper's own baseline (Appendix). No lag or window is given for the cross-covariance (p. 1), and the [concurrent] ICASSP 2019 paper calls this input "per-channel 1-D covariance" [[5]](#ref-5), against the 64×64 matrix of Fig. 1. The claim that CNN, RNN and autoencoder each "fail" alone (p. 1) carries no numbers; the lineage's ablations are in the [concurrent] ICASSP and Interspeech papers on KARA ONE, with 2-D covariance input and pooled shuffled splits [[5]](#ref-5), [[6]](#ref-6), so none isolates a stage under this paper's input and data. The "first ... using deep learning" claim (p. 1) survives only for one manifold over both words and vowels: neural-network models of KARA ONE phonological categories [[2]](#ref-2) were cited with Zhao and Rudzicz [[7]](#ref-7) by the ICASSP paper, and Nguyen et al. decoded all three tasks with one covariance method [[3]](#ref-3). Verdict: standard; absent from the 14 priors, shown on one split per subject, no stage isolated.

### M12 Evaluation: partition, spread and chance

**Usual approach:** Repeated partitions with a chance reference: 10 of 14 priors carry a cross-validation or leave-one-out term and 13 of 14 a chance term (pattern match, upper bounds, Appendix). On this dataset Nguyen et al. ran 10-fold random-partition cross-validation and report per-subject mean ± std with kappa against chance [[3]](#ref-3). The paper uses one 80/20 split, names the 20% a validation set, and reports test accuracy (p. 2).

**State of the art:** Panachakel and Ganesan (2021) [later] keep a 15% validation split inside each training fold of per-subject 10-fold cross-validation and report mean ± std and kappa against chance [[4]](#ref-4); they note that this paper gives no standard deviations.

All six Nguyen values in Table 1 equal the 10-fold means of Nguyen et al.'s Table 1(c), and their mean, 66.2%, is the Table 2 value [[3]](#ref-3). Fig. 2 plots Nguyen's Table 3 comparator set (Log+LDA, DaSalla et al., Min et al.) on the same subjects, so those bars also come from Nguyen's cross-validation (inference). The 80/20 ratio equals one Nguyen long-word fold: one draw against ten, with the held-out part named validation. Per subject the gain runs from 1.7 points (S6) to 26.4 points (S3) (inference), with no spread on the proposed side. The rule is met on the chance reference by three read priors, Deng et al. [[8]](#ref-8), Yoshimura et al. [[9]](#ref-9) and Nguyen et al.; repeated partitions add Min et al. [[10]](#ref-10). Yardstick: best comparable work. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery, no user training | Prompted imagery | – | standard |
| M02 Training-only supervision | Class labels; reconstruction-only autoencoder stage | Class labels | – | standard |
| M03 Training and adaptation | Not stated | Per-subject supervised training | – | not reported |
| M04 Use-time action | Cued imagined-speech trials, offline | Cued imagined speech | – | standard |
| M05 Sensors | Scalp EEG; 64×64 covariance (Fig. 1) | Scalp EEG | – | standard |
| M06 Processing and decoding | Covariance → parallel CNN and LSTM → autoencoder → softmax, stage-wise | Shallow classifier; of 14 prior (pattern match 11) | Same dataset, 2 classes, per-subject 10-fold CV, pretrained ResNet50: long words kappa 0.78 [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | Class labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt identity of the dataset | Prompt identity as reference | – | standard |
| M12 Evaluation | One 80/20 split, 20% named validation; no spread or chance | Cross-validation term; of 14 prior (pattern match 10) | Per-subject 10-fold CV, inner validation split, kappa vs chance [[4]](#ref-4) [later] | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Around 23.45% improvement" (p. 1) names no comparator or averaging; Table 1 gives 13.8 points, 20.9% relative (inference).
- "Significant improvement" and "reliable and consistent" (p. 2) rest on one split per subject with no test or spread, and two of three tasks only as bars (Fig. 2).
- Table 1 is called test accuracy, but only training and validation sets are defined (p. 2).

## What the field needs next

- M12: run the proposed and tangent-space pipelines on identical per-subject trial-level folds, test folds apart from validation data, with mean ± std and kappa for all three tasks.
- M06: ablate the hierarchy under that protocol (CNN, LSTM, concatenation without autoencoder, tangent-space classifier on the same covariance).

## Questions for the authors

- Was the 20% used for architecture, epoch or stopping choices, and is Table 1 measured on it?
- Was the split over trials or epochs, and were models trained per subject or pooled?
- Which lags and windows define the covariance input, and is it a 64×64 matrix or per-channel 1-D covariance?

## Appendix: literature search

Shared setting for all topics: electrophysiological imagined, covert or inner speech decoders (published population of M12 imagined-speech-neural-test-partition-and-artifact-controls), first public before 2018-07 (target first public 2019-01 at AAAI-19, arXiv text 2019-04; [concurrent] 2018-07 to 2019-07). 14 prior unique studies, all classified by body-text pattern with reference lists removed; the counts are the same as with a 2018-10 cut. The Rezazadeh Sereshkeh 2018 thesis counts as prior because it reproduces 2017 journal articles. The boundary (scalp EEG and intracranial) follows the published review of the Interspeech paper; restricted to the 9 scalp-EEG priors: shallow-classifier term 8, deep decoder 0, covariance descriptor 1, cross-validation or leave-one-out term 7, chance term 8 (pattern match). [concurrent]: Jahangiri and Sepulveda (online 2018-12), Dash et al. (2018-12), and the same group's ICASSP 2019 [[5]](#ref-5) and Interspeech 2019 [[6]](#ref-6) papers; no earlier same-group study in the setting. Priors in the target's reference list: Nguyen et al. [[3]](#ref-3), Min et al. [[10]](#ref-10), DaSalla et al. 2009, and Zhang et al. 2018 [[11]](#ref-11), deep feature learning on EEG for brain typing, which the target credits for its autoencoder stage (p. 2).

- M06 cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: a deep network decoder (CNN, recurrent, autoencoder or deep belief network) in the study's own pipeline, and a CNN combined with a recurrent network, against hand-crafted features with a shallow classifier; related-work or future-work terms do not count. Ledger: slot-filled 7,345, pattern match 167 unique studies; published usual design 33 of 53. Target time: shallow-classifier term 11 of 14, deep decoder 0 of 14, CNN with recurrent decoder 0 of 14 (pattern match). Excluded as synthetic data: arxiv-1705.07771. KARA ONE priors cited by [[5]](#ref-5): [[7]](#ref-7), [[2]](#ref-2). Read: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4). Known-item recall 0.33.
- M06 covariance-tangent-space-features-imagined-speech-eeg. Inclusion rule: a per-trial channel covariance matrix as decoder input or feature descriptor; covariance only inside CSP, LDA or a PCA projection excluded. Ledger: slot-filled 7,345, pattern match 167 unique studies; published usual design 6 of 7. Target time: covariance descriptor 1 of 14 (read: [[3]](#ref-3)). Known-item recall 0.25.
- M12 imagined-speech-eeg-split-repetition-and-selection. Inclusion rule: repeated partitions (k-fold or leave-one-out cross-validation, repeated runs) with a spread against one fixed split; selection data named apart from test data. Ledger: slot-filled 6,960, pattern match 167 unique studies; published usual design 24 of 32. Target time: cross-validation or leave-one-out term 10 of 14, spread term 10 of 14, validation-set or early-stopping term 3 of 14 (pattern match, upper bounds). Read: [[3]](#ref-3), [[10]](#ref-10), [[4]](#ref-4). Known-item recall 0.67.
- M12 imagined-speech-eeg-chance-reference. Inclusion rule: accuracy referenced against chance (stated level, above-chance test, kappa or permutation null); a term in related work counts. Ledger: slot-filled 6,960, pattern match 167 unique studies; published usual design 95 of 167 (no chance term, all years). Target time: chance term 13 of 14 (pattern match). Read: [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3). Known-item recall 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG.” *Proc. AAAI Conference on Artificial Intelligence*, 2019, 33, 10019-10020. doi:[10.1609/aaai.v33i01.330110019](https://doi.org/10.1609/aaai.v33i01.330110019). arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Target. [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
2. <a id="ref-2"></a>Sun, P., Qin, J. “Neural networks based EEG-speech models.” *arXiv preprint*, 2016. arXiv:[1612.05369](https://arxiv.org/abs/1612.05369). Prior; neural-network models on KARA ONE; cited by the ICASSP 2019 paper as [19].
3. <a id="ref-3"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the dataset and comparator of the target; covariance descriptors, 10-fold cross-validation, kappa against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
4. <a id="ref-4"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Later; same dataset, per-subject 10-fold cross-validation; state of the art for M06 and M12. [later] [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
5. <a id="ref-5"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *Proc. IEEE ICASSP 2019*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Concurrent; same group; CNN, LSTM and autoencoder on KARA ONE with an ablation of the individual networks. [concurrent] [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
6. <a id="ref-6"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Concurrent; same group; extends the ICASSP 2019 pipeline. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
7. <a id="ref-7"></a>Zhao, S., Rudzicz, F. “Classifying phonological categories in imagined and articulated speech.” *Proc. IEEE ICASSP 2015*, 2015, 992-996. doi:[10.1109/ICASSP.2015.7178118](https://doi.org/10.1109/ICASSP.2015.7178118). Prior; KARA ONE phonological categories; cited by the ICASSP 2019 paper as [18].
8. <a id="ref-8"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
9. <a id="ref-9"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; accuracies tested against chance. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
10. <a id="ref-10"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior; cited by the target; 10-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
11. <a id="ref-11"></a>Zhang, X., Yao, L., Sheng, Q. Z., Kanhere, S. S., Gu, T., Zhang, D. “Converting Your Thoughts to Texts: Enabling Brain Typing via Deep Feature Learning of EEG Signals.” *Proc. IEEE PerCom 2018*, 2018, 1-10. doi:[10.1109/PERCOM.2018.8444575](https://doi.org/10.1109/PERCOM.2018.8444575). arXiv:[1709.08820](https://arxiv.org/abs/1709.08820). Prior; deep feature learning on EEG for brain typing; cited by the target for its autoencoder stage.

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
- [`components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv`](../../components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv): M06 topic "cnn-recurrent-hybrid-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 33, 8 read in full)
- [`components/M06/covariance-tangent-space-features-imagined-speech-eeg.csv`](../../components/M06/covariance-tangent-space-features-imagined-speech-eeg.csv): M06 topic "covariance-tangent-space-features-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 6, 3 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/) (2019). Decoder (M06) standard: covariance input and CNN-LSTM-autoencoder hierarchy are the group's AAAI-19 design. Evaluation (M12) behind: no chance reference for the LOSO results.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.
- [Online classification of imagined speech using functional near-infrared spectroscopy signals](../online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/) (2019). Ahead on M04: one online decoder separates covert yes, no and rest, unlike five earlier imagined-speech BCIs, at a binary-level information rate; feedback and evaluation standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
