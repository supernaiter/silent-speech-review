# Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication

Dong-Yeon Lee, Minji Lee, Seong-Whan Lee. IEEE Transactions on Neural Systems and Rehabilitation Engineering, 2021. [doi:10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06: Siamese contrastive encoder over spectral moments, k-NN readout) and adds a word to a trained model (M03). Both are standard: the authors' own uncited 2020 study already used a Siamese contrastive encoder with five-neighbour k-NN on the same Coretto words, 31.40% from raw EEG [[2]](#ref-2), and the study they cite added a word earlier [[3]](#ref-3). The spectral input is the real gain: 45.00% on six words (chance 16.67%), still the top per-subject cross-validated word result in a 2024 tally [[4]](#ref-4) [later], with fixed settings and no stated selection data; nested cross-validation on these words gave 24.97% [[5]](#ref-5). The "state-of-the-art" margins (§IV.B) are over in-house comparators at 17.46–21.47%, and the no-loss claim for added words lacks a from-scratch control.

## Against the field, component by component

### M06 Processing and decoding: metric-learning encoder over spectral moments

**Usual approach:** Of 31 prior EEG imagined-speech classifiers (hand-triaged, design by pattern match, Appendix), 30 train for class prediction (15 shallow, 15 networks); 1, the same group's Siamese encoder [[2]](#ref-2), uses pair-based metric learning. The paper keeps its contrastive loss, margin 0.5 and k = 5 and swaps raw EEG for per-channel spectral moments, a 2 × 520 input (§III.B, Table I).

**State of the art:** On the Coretto words with per-subject 5-fold cross-validation, the paper's 45% still heads the 2024 tally, above 41% (Biswas and Sinha) and 34% for delay-differential analysis, 17% across subjects [[4]](#ref-4) [later].

On the same words, folds and comparators as the 2020 study, the spectral input lifts accuracy from 31.40% to 45.00%, 13.6 points or 43% relative (inference), yet the raw-EEG run is only in a supplementary figure (§IV.B). The cross-entropy control (22.01%, Table III) is near chance and does not isolate the loss. Verdict: standard.

### M03 Training and adaptation: adding a word with 8 trials

**Usual approach:** None of the 41 EEG imagined-speech studies up to the [concurrent] window (31 prior) adds a class to a trained decoder (pattern match, Appendix); each trains per subject on a fixed set. The authors cite one earlier class addition, a bag-of-features transfer, and fault it for needing many trials (§I) [[3]](#ref-3).

**State of the art:** Across signals, the best new-vocabulary result (Appendix) is 82.85% for 20 user-defined EMG words from one example each (2026) [[6]](#ref-6) [later], a different signal and task size.

Table IV gives 43.92–44.72% after adding one Coretto word and 46.67–47.52% on Track 3, against 45.00% and 48.10%; subject SDs are 2.41–4.19. Overall accuracy is dominated by the base classes; new-word accuracy appears only in Fig. 4 (0.45, 0.47), and no model is trained from scratch on the same 8 or 14 trials or without rehearsal (§IV.A). Verdict: standard.

### M12 Evaluation: own folds and in-house comparators

**Usual approach:** The one Track 3 study first public before the paper (Appendix) also replaced the competition test with cross-validation [[7]](#ref-7). The paper folds all 70 released trials per class, the organisers' 60 training and 10 validation trials [[8]](#ref-8), and never scores the 10 released test trials (§IV.A).

**State of the art:** On those test trials the best entry reached 82.6% on five phrases (chance 20%), reported in 2022 [[8]](#ref-8) [later]; the paper's 48.10% on its own folds is not comparable.

The Coretto comparators in Table III repeat the 2020 means (17.46, 18.89, 19.81, 21.47%) [[2]](#ref-2); settings and folds are unreported. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words and phrases (public data) | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels; pair labels derived from them | Class-label supervision | – | standard |
| M03 Training and adaptation | Word added with 8/14 trials; convolutions frozen, dense layers tuned; rehearsal | Fixed class set, of 31 prior (EEG) (pattern match 31) | 82.85%, 20 EMG words, one-shot [[6]](#ref-6) [later] | standard |
| M04 Use-time action | Cued imagined speech | Cued imagined speech | – | standard |
| M05 Sensors | 6-ch (128 Hz) and 64-ch (256 Hz) scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Spectral moments, Siamese contrastive encoder, 5-NN | Class-prediction training, of 31 prior (pattern match 30) | Paper's 45% tops 2024 Coretto tally; DDA 34% [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | Closed label sets, no language model | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels of the datasets | Cue as reference | – | standard |
| M12 Evaluation | Own 5-fold CV; Track 3 test unused; in-house comparators | CV instead of released test, of 1 prior (pattern match 1) | Released test: 82.6% [[8]](#ref-8) [later] | standard |
| M13 Device and cost | Offline, public datasets | Offline | – | standard |

## Where the claims outrun the evidence

- The claim that no approach combined spectral moments with deep metric learning (§I) is true only for the input; the metric-learning half is the authors' 2020 design [[2]](#ref-2).
- "Outperformed the state-of-the-art methods by 23.53% to 27.54%" (§IV.B): comparators lie within 5 points of chance (inference), and 24.97% from nested cross-validation [[5]](#ref-5) is not compared. The authors fairly attribute García-Salinas et al.'s own 68.9% to a non-random cue (§II.A).
- p < 0.001 in the text (§IV.B), <0.01 in every Table III row; the Discussion (§V) gives 22.94% and 45.00 ± 3.10% for 23.53% and 45.00 ± 3.13%.
- "44.50 ± 0.26%" (Abstract) is ± 0.27 in Table V (§IV.C); the six Table IV means spread by about 0.27 (inference), so the ± is over which word was added, not over subjects.
- "To infinity" (§IV.C) and "any class the user wants" (§V) rest on adding one word to four or five (Table IV).
- "Directly used" (Abstract): offline public data, no latency; the authors concede imagined speech trails other paradigms (§I).

## What the field needs next

- M03: new-word accuracy against training from scratch on the same 8 trials and against no rehearsal, adding words in sequence.
- M12: Track 3 scored on the released test trials; Coretto with settings chosen inside nested folds [[5]](#ref-5).
- M06: raw EEG and spectral moments, each with contrastive and cross-entropy loss, in one table.

## Questions for the authors

- How does one 2 × 520 input arise from both 6 channels × 4 s at 128 Hz and 64 channels × 2 s at 256 Hz (Tables I, II)?
- What does the ± of 44.50 and 47.12 measure, and what is the accuracy of each added word?
- Were the comparators run on the same folds, and are they the 2020 runs?
- How were margin, learning rate, iterations and k chosen, with which seeds, and why is the 2020 study not cited?

## Appendix: literature search

Target date: published 2021-07 (online 13 July 2021); [concurrent] window 2021-01 to 2022-01.

M06, imagined-speech-eeg-metric-learning-encoder (new topic table). Inclusion rule: decoders that classify imagined, covert or inner speech from scalp EEG into a closed set; design compared is the encoder's training objective (pair-based metric learning versus class-prediction training); intracranial, MEG, fMRI and fNIRS-only studies, perception-only decoding, reviews, datasets without a decoder and analyses without a decoder excluded; versions once. Full-text pattern over the whole wiki (reference lists removed): 466 folders, 377 unique studies; 128 candidates first public by 2022-01 or with an unresolved month triaged by hand: 41 included (31 prior, 10 [concurrent]), 82 excluded, 4 versions, 1 date unresolved. Design among the 31 prior (pattern match): shallow classifier on hand-crafted features 15, network with a class-prediction loss 15, pair-based metric learning 1 (same group). Among the 10 [concurrent]: class-prediction networks 10. Same group (Seong-Whan Lee or Minji Lee among the authors): 4 prior (metric learning 1, shallow classifier 2, class-prediction network 1) and 4 [concurrent], all fixed class sets; the target also cites two earlier same-group imagined-speech studies (2019 conference paper, random forest over 13 classes; 2020 journal paper). Whole-wiki ledger check for Siamese, contrastive, triplet or prototypical terms up to 2022-01: no other imagined-speech EEG classifier. Read: [[2]](#ref-2) (prior), [[5]](#ref-5) (prior), [[4]](#ref-4) ([later], state of the art). Known-item recall 1.0 (4 of 4).

M03, few-shot-user-vocabulary-enrollment (published table, appended). Inclusion rule kept: non-acoustic speech or command decoders of any signal whose ledger names few-shot learning or user-defined vocabularies, classified by how new examples enter the model; ledger population 30 unique studies (pattern match, all years), usual design metric or prototype matching 7. Target-time EEG subset: the 41 studies of the M06 topic, 0 with class addition (pattern match). Boundary: class addition is a training procedure whose precedents can come from any signal, so this slot uses the any-signal table, while M06 and M12 compare like-for-like EEG accuracy. Prior outside the wiki: [[3]](#ref-3), named through the target's citation. State of the art: [[6]](#ref-6) ([later]). Known-item recall 1.0.

M12, bci2020-imagined-speech-benchmark (published table, appended). Inclusion rule kept: studies reporting Track 3 results, classified by the test data scored. Ledger population 16 unique studies (pattern match, all years); first public before the target: 1 [[7]](#ref-7) (validation set as test, 5-fold); [concurrent]: 0. Read: [[8]](#ref-8) ([later], state of the art). Known-item recall 0.33.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication.bib](decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication.bib).

1. <a id="ref-1"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Target. Published version read. [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2979-2984. doi:[10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982). arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). Prior; same authors; deciding prior for M06 (Siamese contrastive encoder with k-NN on the same Coretto words). Not cited by the target. Read as arXiv v1. [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
3. <a id="ref-3"></a>García-Salinas, J. S., Villaseñor-Pineda, L., Reyes-García, C. A., Torres-García, A. A. “Transfer learning in imagined speech EEG-based BCIs.” *Biomedical Signal Processing and Control*, 2019, 50, 151-157. doi:[10.1016/j.bspc.2019.01.006](https://doi.org/10.1016/j.bspc.2019.01.006). Prior; cited by the target as the earlier class-addition study (M03).
4. <a id="ref-4"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; state of the art for M06 on the Coretto words. [later] [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
5. <a id="ref-5"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; same Coretto words with nested cross-validation (M06, M12). Not compared by the target. [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md)
6. <a id="ref-6"></a>Jeon, H., Sohn, J., Jung, S., Kim, T., Im, C. “Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1). Later; state of the art for M03 across signals (EMG vocabulary registration). [later] [wiki: doi-10.21203-rs.3.rs-10426456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426456/article.md)
7. <a id="ref-7"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; same group; earlier Track 3 study (M12). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
8. <a id="ref-8"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Later; organisers' description of Track 3 splits and results (M12). [later] [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
