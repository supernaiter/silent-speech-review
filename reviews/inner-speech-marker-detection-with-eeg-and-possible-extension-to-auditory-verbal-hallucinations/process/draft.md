# Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations

Elias Benyahia, François Cabestaing, Renaud Jardri, Pierre Yger. Poster, Réunion annuelle de la SPNC 2025, Paris, November 2025. [HAL hal-05371232](https://hal.science/hal-05371232v1)

## Verdict

At first public the headline, about 65% for imagined-speech recall versus rest on the Chisco recordings [[1]](#ref-1) [[2]](#ref-2), had no shared measure: the closest earlier design, filter-bank CSP with an SVM for imagined words versus relaxation, reached 62.06% on other recordings [[3]](#ref-3), the best earlier per-participant figure on 10 s trials was 75.7% [[4]](#ref-4), and a [concurrent] network reports 0.817 [[5]](#ref-5). The decoder is standard: 4 of 6 earlier EEG speech-versus-rest studies use spatial-covariance features (Appendix). The inner-speech-marker claim does not hold on this evidence: rest always follows recall on Chisco, recall carries more blinks than rest in all three participants [[2]](#ref-2), and the top-weighted patterns are frontopolar. In the pilot, recentering for drift lifts the mean from about 0.64 to about 0.75, but with folds and recentering sets unstated, a block design does not separate task from time.

## Against the field, component by component

### M06 Decoder: filter-bank CSP with covariance recentering

**Usual approach:** Of 6 earlier EEG studies separating imagined speech from rest or a non-speech task, 4 use spatial-covariance features with a shallow classifier or small network [[3]](#ref-3) [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8) and 2 use spectral, wavelet or fractal features [[4]](#ref-4) [[9]](#ref-9) (Appendix). Filter-bank CSP into a linear SVM [[10]](#ref-10) sits in that majority; covariance recentering is its one departure (0 of 6, Appendix).

**State of the art:** A [concurrent] 2025 study reports 0.817 for imagined speech versus idle with per-participant training [[5]](#ref-5); in 2024 the same group had CSP-SVM at 0.5890 against 0.7080 for EEGNet [[8]](#ref-8). The poster's 65% is in the range of the 62.06% of filter-bank CSP with 1 s windows [[3]](#ref-3); no recordings or folds are shared, so this places the result without ranking it.

The 2019 study also anticipated the poster's other contrast: imagined speech separated better from visual attention than from relaxation, 67.15% against 63.14% [[3]](#ref-3). The poster's Recall versus Read (about 0.81 to 0.95) repeats that, with occipital top patterns, so the reading screen, not speech, separates those classes. No ablation isolates recentering. Verdict: standard.

### M12 Evaluation: epoch order and folds

**Usual approach:** In 4 of the 6 earlier studies the non-speech epoch sits at a fixed place in every trial under random folds; one uses separate speech and rest trials in pseudorandom order [[4]](#ref-4) (Appendix). The poster uses the fixed order on Chisco (3.3 s recall, then a 1.8 s pause) [[2]](#ref-2) and a block paradigm in the pilot [[1]](#ref-1).

**State of the art:** The best-controlled design, from 2018, sets 10 s of imagined "yes" or "no" against 10 s of rest in pseudorandom order, 20 runs of 10-fold cross-validation: 75.7% offline with all 12 participants above a 57.8% chance bound, 75.9% online [[4]](#ref-4). The pilot's 10 s window matches it; its mean of about 0.64 before recentering is about 12 points lower<!--calc-->.

This undoes a named conclusion. The authors report covariance drift that affects classification if uncorrected [[1]](#ref-1). In a block design class and time are confounded, so shuffled folds reward drift, and recentering over "consecutive sets of epochs" either removes class information (sets inside a block) or uses test epochs (sets across the split). The claim that the pilot reproduces the open-dataset result therefore rests on choices the poster omits. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech: recall of a read sentence (Chisco); self-generated sentences (pilot) | Cued inner or imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models, per session on Chisco | Per-participant training | – | standard |
| M04 Use-time action | Offline binary contrasts: inner speech vs rest, reading or motor imagery; 3 and 7 participants | Offline cued trials, speech vs rest | – | standard |
| M05 Sensors | Scalp EEG; pilot channel count and ocular handling not stated | Scalp EEG | – | not reported |
| M06 Processing and decoding | Filter-bank CSP (4 bands, 10 patterns each), linear SVM; covariance recentering in the pilot | Spatial-covariance features with a shallow classifier (4) | 0.817 accuracy, imagined speech vs idle, per participant [[5]](#ref-5) [concurrent] | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary state label per epoch | Binary or few-state label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-timed labels; button-held duration report tested without EEG | Cue-timed labels | – | standard |
| M12 Evaluation | Cross-validated accuracy; fold structure, window length and recentering sets not stated | Non-speech epoch at a fixed place in each trial, random folds (4) | Pseudorandom 10 s speech and rest trials, 20 runs of 10-fold CV, 75.7% [[4]](#ref-4) | not reported |
| M13 Device and cost | Offline analysis; neurofeedback loop proposed | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Ocular activity explains the Chisco result as well as inner speech: blink rates in recall against rest are 9.09 against 6.55, 15.99 against 10.91 and 10.24 against 7.52 per minute (Table 2) [[2]](#ref-2), and the poster's top patterns are frontopolar. The poster does not say whether it used the ICA-cleaned release [[2]](#ref-2).
- "Similar results" on Thinking Out Loud come with no number [[1]](#ref-1); that dataset also places rest after each action interval [[11]](#ref-11).
- "Above chance" rests on a 0.5 line [[1]](#ref-1); with about 120 trials per binary pair the 95% bound is near 0.58, and the lowest raw pilot value, about 0.52, falls below it<!--calc-->.
- The motor-artifact-free self-report protocol was tested without EEG [[1]](#ref-1).

## What the field needs next

- M12: pseudorandom interleaving of inner speech, motor imagery and relaxation, chronological folds, recentering fitted on training epochs only.
- M05: EOG recorded and an ocular-only classifier reported beside the EEG one.
- M11: the button-held report paired with EEG, to test detection on self-timed inner speech.

## Questions for the authors

- Were epochs shuffled across folds, or split by session or block?
- Were recall and rest epochs equal in length, and from which Chisco release?
- Do recentering sets cross class or fold boundaries?
- What contrast and accuracy does the Thinking Out Loud result refer to?
- How many channels and epochs per class did the pilot use?

## Appendix: literature search

Window: prior = first public before 2025-05; [concurrent] 2025-05 to 2026-05; [later] after 2026-05 (target first public 2025-11, HAL deposit 18 November 2025).

- M06, inner-speech-versus-rest-eeg-detection. Inclusion rule: trial-, window- or segment-level classifiers that separate inner or imagined speech epochs from non-speech epochs (rest, idle, relaxation or a non-speech mental task) with scalp EEG or MEG, any decoder; word, phoneme or speaker decoding with one rest class among word classes, overt-speech-only, intracranial and fNIRS detectors, reviews, dataset descriptors without such a classifier and neuroscience contrasts excluded; versions merged by title; the target's four references decided. Slot-filled: 7,345 unique studies; keyword match: 5 unique studies in the records plus 109 by a main-text keyword search; 118 candidate rows, every one included or excluded. Included: 9 unique studies (6 prior, 1 [concurrent], 1 [later], the target). Prior designs, labelled study by study (tier: confirmed): spatial-covariance features with a shallow classifier or small network 4 of 6; filter-bank CSP with an SVM 1 of 6 [[3]](#ref-3); spectral, wavelet or fractal features 2 of 6; covariance recentering 0 of 6. Same group: [[6]](#ref-6) and [[7]](#ref-7). Read at the deciding passage: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5). Known-item recall 1.0 (5 of 5).
- M12, inner-speech-versus-rest-epoch-order. Inclusion rule: the population above; design compared: where non-speech epochs sit relative to speech epochs and how folds are drawn. Prior designs (of 6, tier: confirmed): non-speech epoch at a fixed place in each trial with random folds 4; separate trials in pseudorandom order 1 [[4]](#ref-4); continuous recordings with annotated segments 1 [[9]](#ref-9); separate blocks 0.

## References

Numbered by first citation. BibTeX in the same order and keys: [inner-speech-marker-detection-with-eeg-and-possible-extension-to-auditory-verbal-hallucinations.bib](inner-speech-marker-detection-with-eeg-and-possible-extension-to-auditory-verbal-hallucinations.bib).

1. <a id="ref-1"></a>Benyahia, E., Cabestaing, F., Jardri, R., Yger, P. “Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations.” *Réunion annuelle de la SPNC 2025 (poster), Paris*, 2025. <https://hal.science/hal-05371232v1> Target. HAL hal-05371232v1, deposited 18 November 2025; no DOI. [wiki: hal-5371232-ismeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-5371232-ismeeg/article.md)
2. <a id="ref-2"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; dataset used by the target (its reference 2). [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
3. <a id="ref-3"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; filter-bank CSP for imagined words vs relaxation (Ch. 4). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
4. <a id="ref-4"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; Chapters 3 and 4 were published as journal articles in 2017. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
5. <a id="ref-5"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *arXiv*, 2025. arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). First public 11 November 2025. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)
6. <a id="ref-6"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *arXiv*, 2019. arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). Prior; first public November 2019; version 4, April 2021. [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)
7. <a id="ref-7"></a>Singh, A., Gumaste, A. “Interpreting Imagined Speech Waves with Machine Learning techniques.” *arXiv*, 2020. arXiv:[2010.03360](https://arxiv.org/abs/2010.03360). Prior; same group as Singh and Gumaste 2019. [wiki: arxiv-2010.03360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.03360/article.md)
8. <a id="ref-8"></a>Ko, B., Kim, J., Lee, S. “Imagined Speech State Classification for Robust Brain-Computer Interface.” *arXiv*, 2024. arXiv:[2412.12215](https://arxiv.org/abs/2412.12215). Prior. [wiki: arxiv-2412.12215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.12215/article.md)
9. <a id="ref-9"></a>Hernández-Del-Toro, T., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals.” *arXiv*, 2021. arXiv:[2105.04294](https://arxiv.org/abs/2105.04294). Prior. [wiki: arxiv-2105.04294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.04294/article.md)
10. <a id="ref-10"></a>Ang, K. K., Chin, Z. Y., Zhang, H., Guan, C. “Filter Bank Common Spatial Pattern (FBCSP) in Brain-Computer Interface.” *2008 IEEE International Joint Conference on Neural Networks*, 2008, 2390-2397. doi:[10.1109/IJCNN.2008.4634130](https://doi.org/10.1109/IJCNN.2008.4634130). Prior; the target's reference 1.
11. <a id="ref-11"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset used by the target (its reference 3). [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)
