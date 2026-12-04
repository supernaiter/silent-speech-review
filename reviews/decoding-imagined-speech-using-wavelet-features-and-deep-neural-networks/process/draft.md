# Decoding Imagined Speech using Wavelet Features and Deep Neural Networks

Jerrin Thomas Panachakel, A. G. Ramakrishnan, T. V. Ananthapadmanabha. IEEE INDICON 2019 (first public December 2019). [doi:10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925) · [arXiv:2003.10433](https://arxiv.org/abs/2003.10433)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): each of 11 electrodes becomes a separate 40-feature sample for a two-layer DNN, and the channel outputs are majority-voted per trial. M06 is standard: the same group's AIBEC paper [[2]](#ref-2) [concurrent] used this channel-as-sample vote, and no ablation separates it from the wavelet features or the DNN. Evaluation (M12) is behind the best comparable work [[3]](#ref-3), with no chance level, no fold spread and the architecture chosen on the evaluation folds (Sec. IV). The claimed improvement of around 35% is 34.72 points over baselines copied from Cooney et al. 2018, not rerun on the same folds (inference). On the same 11 KaraOne prompts, [later] work with a validation split and three seeds reports 17.57% within subjects [[4]](#ref-4), so the 57.15% needs independent replication.

## Against the field, component by component

### M06 Decoder: channels as samples, wavelet features, majority vote

**Usual approach:** Before 2019-06, 9 of 14 imagined-speech EEG decoders use hand-crafted features with a shallow classifier and 3, all from Saha et al., use CNN or recurrent networks (pattern match, unique studies, Appendix); features from all channels enter one vector or one covariance matrix, as the authors note (Sec. I).

**State of the art:** On all 11 KaraOne prompts, MultiDiffNet (2025) [later] reaches 17.57% on held-out trials of seen subjects and 12.12% on unseen subjects, with train, validation and test splits and three seeds [[4]](#ref-4); Sharon and Murthy (2020) [later] reach 35.82% leave-one-subject-out with a per-channel plurality vote [[5]](#ref-5). The target's 57.15% is 39.58 and 21.33 points higher under a weaker protocol (inference).

The AIBEC paper, the target's reference 10, already treats CSP-selected channels "as independent data vectors" and majority-votes them on the ASU dataset (Abstract) [[2]](#ref-2); Sec. II describes its DWT features and DNN, not this channel treatment. Saha et al., the one prior result on all 11 KaraOne prompts, report 28.08% from EEG and 53.36% from phonological features on one pooled shuffled split of 14 individuals (Table 5) [[6]](#ref-6). No run uses concatenated channel features, a shallow classifier on the same 40 features, or fewer voters, so the gain is not attributed to any of the three parts. The authors justify independence by "the high correlation present between the signals of various channels" (Sec. III-B); correlated channels give correlated votes, so 11 voters add fewer than 11 independent samples (inference). Verdict: standard.

### M12 Evaluation: split, chance and the comparison

**Usual approach:** A chance term appears in 11 of 14 prior decoders (pattern match, mention count, Appendix); Deng et al. test a binomial bound [[7]](#ref-7), Sereshkeh a 95% confidence bound [[8]](#ref-8), and Nguyen et al., cited by the target, report accuracy "in all cases significantly above chance level" (Abstract) [[3]](#ref-3). The target gives none; for 11 classes chance is 9.09% (inference).

**State of the art:** MultiDiffNet (2025) [later] separates train, validation and two test sets on this task and reports spread over three seeds [[4]](#ref-4).

The authors keep all channels of a trial in one fold to avoid "high spurious accuracy due to data leakage" (Sec. V), which is correct. Selection is not guarded: "only cross-validation is performed" and the DNN "is adopted based on cross-validation performance of several DNN architectures" (Sec. IV). The AIBEC paper reports mean ± SD per subject over 10 folds (Table I) [[2]](#ref-2); the target drops the spread. Per-participant accuracy runs from 37.43% to 84.23% (Table I), a standard deviation of 16.26 points (inference). Yardstick: best comparable work [[3]](#ref-3). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | KaraOne cued imagery, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Labels of the 11 KaraOne prompts | Class labels from prompts | – | standard |
| M03 Training and adaptation | Per-participant training; optimizer, epochs, stopping, scaling unstated | Per-subject supervised training | – | not reported |
| M04 Use-time action | Cued imagined prompts, offline | Cued imagined speech | – | standard |
| M05 Sensors | 11 a-priori electrodes of the KaraOne montage | Full montage | – | standard |
| M06 Processing and decoding | Each channel a 40-feature sample (DWT + temporal) to a 2-layer DNN; majority vote over 11 channels | Hand-crafted features + shallow classifier; of 14 prior (pattern match 9) | KaraOne 11 classes, seen subjects, separate validation, 3 seeds: 17.57% [[4]](#ref-4) [later]; LOSO 35.82% [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None (closed 11-class set) | No lexicon | – | standard |
| M08 Output | One prompt label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | KaraOne prompt identity | Prompt identity as reference | – | standard |
| M12 Evaluation | Per-participant 5-fold CV, trial-grouped; no chance, spread, test or held-out selection | Chance stated or tested; of 14 prior (pattern match 11) | KaraOne 11 classes: train/validation/test splits, 3 seeds, 17.57% [[4]](#ref-4) [later] | behind |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- "an improvement of around 35% over the state-of-the-art results" (Abstract, p. 1) is 34.72 points over 22.43%, 155% relative (inference); the MFCC columns of Table I are "reported in the literature" (Sec. V) by Cooney et al. 2018, with other features, classifiers and folds.
- Saha et al. 2019 [[6]](#ref-6) is absent from Sec. II and Table I (p. 3).
- "only the first 3000 samples (3 seconds) of collected data" (Sec. III-B, p. 2) does not name the trial stage (Sec. III-A) where the window starts; if it starts at the auditory and visual cue, cue-evoked responses carry the class (inference).
- The 11 electrodes are fixed a priori (Sec. III-B), with no full-montage run; Wang et al., cited by the target, found no effect of a 15-channel Broca and Wernicke set against 30 channels, as reported by Nguyen et al. (Sec. 1) [[3]](#ref-3).
- KaraOne has 14 participants [[5]](#ref-5); Table I uses S01 to S08 without a reason.

## What the field needs next

- M06: the 40 features with concatenated channels, with a shallow classifier and with the vote, on identical folds.
- M12: nested cross-validation for architecture choice, fold spread, a binomial or permutation test against chance, and the MFCC baselines rerun on the same folds.
- M04: the window onset relative to the cue, and a rerun with a window starting after the cue.

## Questions for the authors

- Where does the 3000-sample window start: rest, cue or imagery stage?
- Why were 8 of the 14 KaraOne participants used?
- How many trials per class and fold?
- What were the optimizer, epochs, stopping rule and scaling?

## Appendix: literature search

**M06 imagined-speech-eeg-word-classification** (published topic table, appended). Inclusion rule: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2019-06 (target first public 2019-12; [concurrent] 2019-06 to 2020-06); decoder stack classified as hand-crafted features with a shallow classifier, CNN or recurrent network, or other; channel-as-sample voting searched by full-text pattern. Reviews, MEG, intracranial and perception-only studies excluded; versions once. Ledger: slot-filled 7,345 unique studies; topic pattern match 167 unique studies; at target time 14 prior unique studies. Usual design: hand-crafted features with a shallow classifier, 9 of 14 (pattern match); CNN or recurrent 3; other 2. Channel-as-sample pattern hits among the 14: 0. Date unresolved: 3. [concurrent]: 6, including the group's AIBEC paper. Named by citation in the target: Wang 2013, DaSalla 2009, Brigham and Kumar 2010, Balaji 2017, Cooney 2018. Papers read in full: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4). Known-item recall of the table: 1.0 (4 seeds).

**M12 imagined-speech-eeg-chance-reference** (published topic table, appended). Inclusion rule: same population and date cut as M06; design compared: accuracy referenced to chance (stated level, test against chance, permutation null). Full-text counts are upper bounds. Ledger: slot-filled 6,960 unique studies; topic pattern match 167 unique studies; at target time 14 prior unique studies. Usual design: chance stated or tested, 11 of 14 (pattern match, mention count); no chance term 3. Priors read that test or bound chance: [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8). Known-item recall of the table: 0.0 (4 seeds; three of them are in the 14-study population, one is [later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks.bib](decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks.bib).

1. <a id="ref-1"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019, 1–4. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). Target. arXiv v1 (19 Mar 2020) carries the INDICON 2019 text. [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
2. <a id="ref-2"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *IEEE Austria International Biomedical Engineering Conference (AIBEC 2019); arXiv preprint*, 2020. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Same group; the target's ref. [10]; channel-as-sample DNN with majority vote on the ASU dataset. [concurrent] [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
3. <a id="ref-3"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; the target's ref. [6]; chance-referenced accuracy; best comparable work for M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
4. <a id="ref-4"></a>Zhang, M., Shapovalenko, K., Shao, Y., Guo, E., Pradhan, P. “MultiDiffNet: A Multi-Objective Diffusion Framework for Generalizable Brain Decoding.” *arXiv preprint; preliminary version at the NeurIPS 2025 Workshop: Foundation Models*, 2025. arXiv:[2511.18294](https://arxiv.org/abs/2511.18294). Later; 11-class KaraOne with train, validation and test splits and three seeds; state of the art for M06 and M12. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multidiffnet-a-multi-objective-diffusion-framework-for-generalizable-brain-decoding) [wiki: arxiv-2511.18294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294/article.md) [wiki: arxiv-2511-18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511-18294-multidiff/article.md) [wiki: arxiv-2511.18294-multidiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.18294-multidiff/article.md)
5. <a id="ref-5"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Proc. Speech, Music and Mind 2020 (SMM20)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Later; all 11 KaraOne prompts, LOSO, per-channel plurality vote. [later] [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
6. <a id="ref-6"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; all 11 KaraOne tokens on a pooled shuffled split, not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md)
7. <a id="ref-7"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
8. <a id="ref-8"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; accuracies against a confidence bound on chance. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
