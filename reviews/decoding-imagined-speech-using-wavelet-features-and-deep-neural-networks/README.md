# Decoding Imagined Speech using Wavelet Features and Deep Neural Networks

Jerrin Thomas Panachakel, A. G. Ramakrishnan, T. V. Ananthapadmanabha. IEEE INDICON 2019 (first public December 2019). [doi:10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925) · [arXiv:2003.10433](https://arxiv.org/abs/2003.10433)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | KaraOne cued imagery, no user training | Cued imagery |  | ● Standard (Rest, cue, 5 s imagery, articulation (Sec. III-A).) |
| M02 Teacher signal | Labels of the 11 KaraOne prompts | Class labels from prompts |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per-participant training; optimizer, epochs, stopping, scaling unstated | Per-subject supervised training |  | ✕ Not reported (Architecture adopted on cross-validation performance with no separate selection data (Sec. IV).) |
| M04 Use-time act | Cued imagined prompts, offline | Cued imagined speech |  | ● Standard (First 3 s of each trial; stage not named (Sec. III-B).) |
| M05 Sensing | 11 a-priori electrodes of the KaraOne montage | Full montage |  | ● Standard (Authors cite CSP analysis of [@nguyen2018inferring] (Sec. III-B); 3 of the 11 channels (FC3, F5, FT7) are among the Broca channels Nguyen et al. name (Sec. 4). No full-montage control.) |
| M06 Decoding | Each channel a 40-feature sample (DWT + temporal) to a 2-layer DNN; majority vote over 11 channels | Hand-crafted features + shallow classifier; of 14 prior | 9 of 14 | ● Standard (Same channel treatment in the group's [concurrent] AIBEC paper [@panachakel2020novel]; no ablation.) |
| M07 Runtime aids | None (closed 11-class set) | No lexicon |  | ● Standard (Closed set.) |
| M08 Output | One prompt label per trial | Class label |  | ● Standard (Softmax per channel, then hard vote.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | KaraOne prompt identity | Prompt identity as reference |  | ● Standard (8 participants (S01-S08), the subset of the original KaraOne analysis.) |
| M12 Evaluation | Per-participant 5-fold CV, trial-grouped; no chance, spread, test or held-out selection | Chance stated or tested (mention count); of 14 prior | 11 of 14 | ▼ Behind (Best comparable work: [@nguyen2018inferring]; MFCC baselines copied from [@cooney2018mfcc], not rerun.) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (No online use.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): each of 11 electrodes is a separate 40-feature sample for a two-layer DNN, with a majority vote per trial. M06 is standard because no ablation separates the channel-as-sample vote from the wavelet features or the DNN; the group's [concurrent] AIBEC paper [[2]](#ref-2) reports the same channel treatment. Evaluation (M12) is behind the best comparable work [[3]](#ref-3): no chance level, no fold spread, and an architecture chosen on cross-validation performance with no separate selection data (Sec. IV). The claimed improvement of around 35% is 34.72 points over values copied from Cooney et al. 2018 [[4]](#ref-4), not rerun on the target's folds (inference). On all 11 KaraOne prompts, [later] work with a validation split and three seeds reports 17.57% on held-out trials of seen subjects [[5]](#ref-5).

## Against the field, component by component

### M06 Decoder: channels as samples, wavelet features, majority vote

**Usual approach:** Before 2019-06, 9 of 14 imagined-speech EEG decoders use hand-crafted features with a shallow classifier and 3, one group's CNN and recurrent line (Saha et al.), use deep networks (pattern match, unique studies, Appendix); four of the five priors the target cites outside these 14 are also shallow (Sec. II). Features from all channels enter one vector or one covariance matrix, as the authors note (Sec. I; Sec. III-B).

**State of the art:** Among 11-prompt KaraOne results with a validation split and seeds, MultiDiffNet (2025) [later] reaches 17.57% on held-out trials of 14 seen subjects with one pooled model and three seeds [[5]](#ref-5). Subject-independently, Sharon and Murthy (2020) [later] reach 35.82% leave-one-subject-out with a per-channel plurality vote and spoken-phase EEG as a training support phase [[6]](#ref-6). Neither is the target's per-participant protocol.

The AIBEC paper, cited by the target as reference 10, treats CSP-selected channels "as independent data vectors" and majority-votes them on the ASU dataset (Abstract) [[2]](#ref-2). Besides Cooney et al., the other prior result on all 11 prompts, Saha et al. (28.08% from EEG, 53.36% from phonological features, one pooled shuffled split of 14 individuals, Table 5) [[7]](#ref-7), is absent from Sec. II and Table I. No run uses concatenated channel features, a shallow classifier on the same features, or fewer voters, so the gain is not attributed to any part. The authors justify independence by "the high correlation present between the signals of various channels" (Sec. III-B); correlated channels give correlated votes, so they add fewer than 11 independent samples (inference). Verdict: standard.

### M12 Evaluation: split, chance and the comparison

**Usual approach:** A chance term appears in 11 of 14 prior decoders (pattern match, mention count, Appendix); Deng et al. test a binomial bound [[8]](#ref-8), Sereshkeh a 95% confidence bound [[9]](#ref-9), and Nguyen et al., cited by the target, report accuracy "in all cases significantly above chance level" (Abstract) [[3]](#ref-3). The target gives none; chance is 9.09% if classes are balanced, which is not reported (inference).

**State of the art:** MultiDiffNet (2025) [later] separates train, validation and two test sets on this task and reports spread over three seeds [[5]](#ref-5).

Keeping all channels of a trial in one fold (Sec. V) is correct. The authors say "Because of the availability of very limited data, only cross-validation is performed" (Sec. IV); that reason does not cover the DNN being "adopted based on cross-validation performance of several DNN architectures" (Sec. IV) with no separate selection data. Per-participant accuracy spans 37.43% to 84.23% (Table I), SD 16.26 points (inference). Yardstick: best comparable work [[3]](#ref-3). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | KaraOne cued imagery, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Labels of the 11 KaraOne prompts | Class labels from prompts | – | standard |
| M03 Training and adaptation | Per-participant training; optimizer, epochs, stopping, scaling unstated | Per-subject supervised training | – | not reported |
| M04 Use-time action | Cued imagined prompts, offline | Cued imagined speech | – | standard |
| M05 Sensors | 11 a-priori electrodes of the KaraOne montage | Full montage | – | standard |
| M06 Processing and decoding | Each channel a 40-feature sample (DWT + temporal) to a 2-layer DNN; majority vote over 11 channels | Hand-crafted features + shallow classifier; of 14 prior (pattern match 9) | 11 prompts, one pooled model, held-out trials of 14 seen subjects, validation split, 3 seeds: 17.57% [[5]](#ref-5) [later]; LOSO with spoken-phase support: 35.82% [[6]](#ref-6) [later]; chance 9.09% | standard |
| M07 Lexicon and LM | None (closed 11-class set) | No lexicon | – | standard |
| M08 Output | One prompt label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | KaraOne prompt identity | Prompt identity as reference | – | standard |
| M12 Evaluation | Per-participant 5-fold CV, trial-grouped; no chance, spread, test or held-out selection | Chance stated or tested (mention count); of 14 prior (pattern match 11) | 11 prompts: train/validation/two test splits, 3 seeds, 17.57% seen subjects [[5]](#ref-5) [later] | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- "an improvement of around 35% over the state-of-the-art results" (Abstract, p. 1) is 34.72 points over 22.43%, 155% relative (inference); the MFCC columns of Table I are "reported in the literature" (Sec. V) by Cooney et al. [[4]](#ref-4), not rerun on the target's folds.
- "only the first 3000 samples (3 seconds) of collected data" (Sec. III-B, p. 2) does not name the trial stage (Sec. III-A) where the window starts; if it starts at the auditory and visual cue, cue-evoked responses carry the class (inference).
- The 11 electrodes are fixed a priori (Sec. III-B), with no full-montage run; Wang et al., cited by the target, reported no specific effect of a 15-channel Broca and Wernicke set against 30 channels, as described by Nguyen et al. (Sec. 1) [[3]](#ref-3).
- Table I uses S01 to S08, the subset of the original KaraOne analysis (8 subjects, Table 1 of [[6]](#ref-6)) and of the copied baselines; the other 6 of 14 are not evaluated.

## What the field needs next

- M06: the 40 features with concatenated channels, with a shallow classifier and with the vote, on identical folds.
- M12: nested cross-validation, fold spread, a test against chance, and the MFCC baselines rerun on the same folds.

## Questions for the authors

- Where does the 3000-sample window start: rest, cue or imagery stage?
- Was the method run on all 14 KaraOne participants?
- How many trials per class and fold?

## Appendix: literature search

**M06 imagined-speech-eeg-word-classification** (published topic table, appended). Inclusion rule: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2019-06 (target first public 2019-12; [concurrent] 2019-06 to 2020-06); decoder stack classified as hand-crafted features with a shallow classifier, CNN or recurrent network, or other; channel-as-sample voting searched by full-text pattern. Reviews, MEG, intracranial and perception-only studies excluded; versions once. Ledger: slot-filled 7,345 unique studies; topic pattern match 167 unique studies; at target time 14 prior unique studies. Usual design: hand-crafted features with a shallow classifier, 9 of 14 (pattern match); CNN or recurrent 3 (one group); other 2. Channel-as-sample pattern hits among the 14: 0. Date unresolved: 3. [concurrent]: 6, including the group's AIBEC paper (October 2019). Five further priors cited by the target lie outside the 14, described through the target's citation (Sec. II): DaSalla 2009, Brigham and Kumar 2010, Balaji 2017 and Cooney 2018 use hand-crafted features with a shallow classifier; Wang 2013 is unclassified. The target's ref. 8 (Sereshkeh et al. 2017) is counted as the 2018 thesis. Papers read (passages with the cited values): [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5). Known-item recall of the table: 1.0 (4 seeds).

**M12 imagined-speech-eeg-chance-reference** (published topic table, appended). Inclusion rule: same population and date cut as M06; design compared: accuracy referenced to chance (stated level, test against chance, permutation null). Full-text counts are upper bounds. Ledger: slot-filled 6,960 unique studies; topic pattern match 167 unique studies; at target time 14 prior unique studies. Usual design: chance stated or tested, 11 of 14 (pattern match, mention count); no chance term 3. Chance reporting of the five cited priors outside the 14 is unclassified. Priors read that test or bound chance (passages): [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9). Known-item recall of the table, computed for an earlier target: 0.0 (1 seed found in the ledger pattern population, 0 recovered).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019, 1–4. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). Target. arXiv v1 (19 Mar 2020) carries the INDICON 2019 text. [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
2. <a id="ref-2"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *IEEE Austria International Biomedical Engineering Conference (AIBEC 2019); arXiv preprint*, 2019. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Same group; the target's ref. [10]; channel-as-sample DNN with majority vote on the ASU dataset; AIBEC met 20-21 October 2019. [concurrent] [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
3. <a id="ref-3"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the target's ref. [6]; chance-referenced accuracy; best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
4. <a id="ref-4"></a>Cooney, C., Folli, R., Coyle, D. “Mel Frequency Cepstral Coefficients Enhance Imagined Speech Decoding Accuracy from EEG.” *2018 29th Irish Signals and Systems Conference (ISSC)*, 2018, 1–7. doi:[10.1109/ISSC.2018.8585291](https://doi.org/10.1109/ISSC.2018.8585291). Prior; the target's ref. [9]; named by citation; source of the MFCC columns of the target's Table I.
5. <a id="ref-5"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Later; 11-class KaraOne with train, validation and test splits and three seeds; state of the art for M06 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
6. <a id="ref-6"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Proc. Speech, Music and Mind 2020 (SMM20)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Later; all 11 KaraOne prompts, LOSO, per-channel plurality vote. [later] [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
7. <a id="ref-7"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; all 11 KaraOne tokens on a pooled shuffled split, not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md)
8. <a id="ref-8"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
9. <a id="ref-9"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; accuracies against a confidence bound on chance. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)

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
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/) (2019). Decoder (M06) standard: covariance input and CNN-LSTM-autoencoder hierarchy are the group's AAAI-19 design. Evaluation (M12) behind: no chance reference for the LOSO results.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/) (2019). M06 standard: deep CNN+LSTM hierarchy absent from 14 priors but unablated, on the baseline's covariance input. M12 behind: one validation split vs copied 10-fold baselines, no spread or chance.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.
- [Online classification of imagined speech using functional near-infrared spectroscopy signals](../online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals/) (2019). Ahead on M04: one online decoder separates covert yes, no and rest, unlike five earlier imagined-speech BCIs, at a binary-level information rate; feedback and evaluation standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
