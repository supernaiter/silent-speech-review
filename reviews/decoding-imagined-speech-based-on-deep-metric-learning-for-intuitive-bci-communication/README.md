# Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication

Dong-Yeon Lee, Minji Lee, Seong-Whan Lee. IEEE Transactions on Neural Systems and Rehabilitation Engineering, 2021. [doi:10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined words and phrases (public data) | Cued imagery |  | ● Standard (Taken from the datasets.) |
| M02 Teacher signal | Class labels; pair labels derived from them | Class-label supervision |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Word added with 8/14 trials; convolutions frozen, dense layers tuned; rehearsal | Fixed class set, of 31 prior (EEG) | 31 of 31 | ● Standard (Class addition precedes it [@garciasalinas2019transfer]; no from-scratch or no-rehearsal control; new-word accuracy not tabulated.) |
| M04 Use-time act | Cued imagined speech | Cued imagined speech |  | ● Standard (Same as the datasets' protocol.) |
| M05 Sensing | 6-ch (128 Hz) and 64-ch (256 Hz) scalp EEG | Scalp EEG |  | ● Standard (Dataset montages.) |
| M06 Decoding | Spectral moments, Siamese contrastive encoder, 5-NN | Class-prediction training, of 31 prior | 30 of 31 | ● Standard (Metric-learning encoder with k-NN is the same group's 2020 design [@lee2020siamese]; new part is the spectral input, whose effect is not quantified (Supplementary Fig. S2).) |
| M07 Runtime aids | Closed label sets, no language model | No lexicon |  | ● Standard (Same as the datasets' protocol.) |
| M08 Output | One class label per trial | Class label |  | ● Standard (Same as the datasets' protocol.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue labels of the datasets | Cue as reference |  | ● Standard (Same as the datasets' protocol.) |
| M12 Evaluation | Own 5-fold CV; Track 3 test unused; in-house comparators | CV on released trials; competition scored test trials |  | ● Standard (Comparators near chance on the Coretto words; accuracy and ± inconsistencies (§V, Table V).) |
| M13 Hardware & limits | Offline, public datasets | Offline |  | ● Standard ("Directly used" claim exceeds the offline evidence.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06: Siamese contrastive encoder over spectral moments, k-NN readout) and adds a word to a trained model (M03). Both are standard: the authors' own uncited 2020 study already used a Siamese contrastive encoder with five-neighbour k-NN on the same Coretto words, 31.40% from raw EEG [[2]](#ref-2), and the study they cite added a word earlier [[3]](#ref-3). The new element is the spectral input, whose effect rests on a figure without values (§IV.B). Its 45.00% on six words (chance 16.67%) still tops a 2024 tally [[4]](#ref-4) [later]. The "state-of-the-art" margins (§IV.B) are over in-house Coretto comparators at 17.46–21.47%, and the no-loss claim for added words lacks a from-scratch control.

## Against the field, component by component

### M06 Processing and decoding: metric-learning encoder over spectral moments

**Usual approach:** Of 31 prior EEG imagined-speech classifiers (screened for inclusion, design by pattern match, Appendix), 30 train for class prediction (15 shallow, 15 networks); 1, the same group's Siamese encoder [[2]](#ref-2), uses pair-based metric learning. The paper keeps its contrastive loss, margin 0.5 and k = 5 and swaps raw EEG for per-channel spectral moments, a 2 × 520 input (§III.B, Table I).

**State of the art:** On the Coretto words, per-subject 5-fold cross-validation, the best later result read is 34% for delay-differential analysis (2024), 17% across subjects; its tally lists Biswas and Sinha at 41% [[4]](#ref-4) [later].

Against 31.40% in 2020, input, network and batch size all change (inference); the raw-EEG run is only in Supplementary Fig. S2 (§IV.B). On the same input and network, cross-entropy reaches 22.01% (Table III): the paper's own control credits the loss and k-NN, though a near-chance baseline may be untuned (inference). Verdict: standard.

### M03 Training and adaptation: adding a word with 8 trials

**Usual approach:** None of the 41 EEG imagined-speech studies up to the [concurrent] window (31 prior) adds a class to a trained decoder (pattern match, Appendix); each trains per subject on a fixed set. No any-signal vocabulary-enrollment study is prior (Appendix). The authors cite one earlier class addition, a bag-of-features transfer, and fault it for needing many trials (§I) [[3]](#ref-3).

**State of the art:** Across signals, one-shot: 82.85% on 20 new EMG words only (chance 5%, inference; 2026) [[5]](#ref-5) [later]; five-shot: 98.75% on 30 lip commands (2023) [[6]](#ref-6) [later]. Neither is overall imagined-speech accuracy.

Table IV gives 43.92–44.72% after adding one Coretto word and 46.67–47.52% on Track 3, against 45.00% and 48.10%; subject SDs are 2.41–4.19. The authors' rerun of [[3]](#ref-3) gives 17.54% against 44.50% (Table V), mirroring the base gap (Table III; inference). New-word accuracy appears only in Fig. 4 (0.45, 0.47), and no model is trained from scratch on the same 8 or 14 trials or without rehearsal (§IV.A). Verdict: standard (cited precedent, no control).

### M12 Evaluation: own folds and in-house comparators

**Usual approach:** One earlier Track 3 study (same lab) also validated on released training data [[7]](#ref-7); competition entries were scored on 10 test trials per class [[8]](#ref-8). The paper's folds over all 70 trials are allowed, but it does not score the test trials (§IV.A).

**State of the art:** On those trials the best entry reached 82.6% on five words and phrases (chance 20%, inference) at the 2021 competition [concurrent], reported in 2022 [[8]](#ref-8) [later]; 48.10% on own folds is not comparable.

The Coretto comparators in Table III repeat the 2020 means (17.46, 18.89, 19.81, 21.47%) [[2]](#ref-2); nested cross-validation of three CNNs gave 24.97% [[9]](#ref-9), above the 18.89% credited to it (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words and phrases (public data) | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels; pair labels derived from them | Class-label supervision | – | standard |
| M03 Training and adaptation | Word added with 8/14 trials; convolutions frozen, dense layers tuned; rehearsal | Fixed class set, of 31 prior (EEG) (pattern match 31) | 82.85%, 20 new EMG words, one-shot [[5]](#ref-5); 98.75%, 30 lip commands, 5-shot [[6]](#ref-6) [later] | standard |
| M04 Use-time action | Cued imagined speech | Cued imagined speech | – | standard |
| M05 Sensors | 6-ch (128 Hz) and 64-ch (256 Hz) scalp EEG | Scalp EEG | – | standard |
| M06 Processing and decoding | Spectral moments, Siamese contrastive encoder, 5-NN | Class-prediction training, of 31 prior (pattern match 30) | DDA 34% (best later read); tally lists 41% and the paper's 45% [[4]](#ref-4) [later] | standard |
| M07 Lexicon and LM | Closed label sets, no language model | No lexicon | – | standard |
| M08 Output | One class label per trial | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels of the datasets | Cue as reference | – | standard |
| M12 Evaluation | Own 5-fold CV; Track 3 test unused; in-house comparators | CV on released trials; competition scored test trials | Released test: 82.6% at the 2021 competition [concurrent] [[8]](#ref-8) | standard |
| M13 Device and cost | Offline, public datasets | Offline | – | standard |

## Where the claims outrun the evidence

- "No approach" combining spectral moments with deep metric learning (§I): the metric half is the authors' 2020 design [[2]](#ref-2).
- "outperformed the state-of-the-art methods by 23.53% to 27.54% in Coretto DB" (§IV.B): those comparators lie within 5 points of chance (inference); Track 3 margins start at 10.86 (Table III). The authors fairly attribute García-Salinas et al.'s own 68.9% to a non-random cue (§II.A).
- The Discussion (§V) gives 22.94%, matching no Table III difference, and 45.00 ± 3.10% for 45.00 ± 3.13%.
- "44.50 ± 0.26%" (Abstract) is ± 0.27 in Table V (§IV.C); the six Table IV means spread by about 0.27, so the ± is over which word was added, not over subjects (inference).
- "To infinity" (§IV.C) and "any class the user wants" (§V) rest on adding one word to four or five (Table IV).

## What the field needs next

- M03: new-word accuracy against training from scratch on the same 8 trials and against no rehearsal, adding words in sequence.
- M12: Track 3 scored on the released test trials; Coretto with settings chosen inside nested folds [[9]](#ref-9).
- M06: raw EEG and spectral moments, each with contrastive and cross-entropy loss, in one table.

## Questions for the authors

- How does one 2 × 520 input arise from both 6 channels × 4 s at 128 Hz and 64 channels × 2 s at 256 Hz (Tables I, II)?
- What is the accuracy of each added word?
- Were the comparators run on the same folds, and are they the 2020 runs?
- How were margin, learning rate and k chosen, and why is the 2020 study not cited?

## Appendix: literature search

Target date: published 2021-07 (online 13 July 2021); [concurrent] window 2021-01 to 2022-01.

M06, imagined-speech-eeg-metric-learning-encoder (new topic table). Inclusion rule: decoders that classify imagined, covert or inner speech from scalp EEG into a closed set; design compared is the encoder's training objective (pair-based metric learning versus class-prediction training); intracranial, MEG, fMRI and fNIRS-only studies, perception-only decoding, reviews, datasets without a decoder and analyses without a decoder excluded; versions once. Full-text pattern over the whole wiki (reference lists removed): 466 folders, 377 unique studies; 128 candidates first public by 2022-01 or with an unresolved month screened on reading: 41 included (31 prior, 10 [concurrent]), 82 excluded, 4 versions, 1 date unresolved. Design among the 31 prior (pattern match): shallow classifier on hand-crafted features 15, network with a class-prediction loss 15, pair-based metric learning 1 (same group). Among the 10 [concurrent]: class-prediction networks 10. Same group (Seong-Whan Lee or Minji Lee among the authors): 4 prior (metric learning 1, shallow classifier 2, class-prediction network 1) and 4 [concurrent], all fixed class sets; the target also cites two earlier same-group imagined-speech studies (2019 conference paper, random forest over 13 classes; 2020 journal paper). Whole-wiki ledger check for Siamese, contrastive, triplet or prototypical terms up to 2022-01: no other imagined-speech EEG classifier. Read: [[2]](#ref-2) (prior), [[9]](#ref-9) (prior), [[4]](#ref-4) ([later], state of the art). Known-item recall 1.0 (4 of 4).

M03, few-shot-user-vocabulary-enrollment (published table, appended). Inclusion rule kept: non-acoustic speech or command decoders of any signal whose ledger names few-shot learning or user-defined vocabularies, classified by how new examples enter the model; ledger population 30 unique studies (pattern match, all years), usual design metric or prototype matching 7. Target-time EEG subset: the 41 studies of the M06 topic, 0 with class addition (pattern match). Boundary: class addition is a training procedure whose precedents can come from any signal, so this slot uses the any-signal table, while M06 and M12 compare like-for-like EEG accuracy. Earlier class addition cited by the target: [[3]](#ref-3). Any-signal studies prior to the target: 0 of 30 (earliest [concurrent], 2021-11). State of the art: [[5]](#ref-5) and [[6]](#ref-6) ([later]). Known-item recall 1.0.

M12, bci2020-imagined-speech-benchmark (published table, appended). Inclusion rule kept: studies reporting Track 3 results, classified by the test data scored. Ledger population 16 unique studies (pattern match, all years); first public before the target: 1 [[7]](#ref-7) (validation set as test, 5-fold); [concurrent]: 0 besides the competition entries, scored on the test trials. One prior study is too few for a usual approach, and the Track 3 pattern missed the target (known-item recall 0.33), so the table shows no count. Read: [[8]](#ref-8) ([later] report, state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Target. Published version read. [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020, 2979-2984. doi:[10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982). arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). Prior; same authors; deciding prior for M06 (Siamese contrastive encoder with k-NN on the same Coretto words). Not cited by the target. Read as arXiv v1. [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
3. <a id="ref-3"></a>García-Salinas, J. S., Villaseñor-Pineda, L., Reyes-García, C. A., Torres-García, A. A. “Transfer learning in imagined speech EEG-based BCIs.” *Biomedical Signal Processing and Control*, 2019, 50, 151-157. doi:[10.1016/j.bspc.2019.01.006](https://doi.org/10.1016/j.bspc.2019.01.006). Prior; cited by the target as the earlier class-addition study (M03).
4. <a id="ref-4"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). Later; best later result read for M06 on the Coretto words; its Table 1 also tabulates Biswas and Sinha 2022 (41%) and the target (45%). [later] [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md)
5. <a id="ref-5"></a>Jeon, H., Sohn, J., Jung, S., Kim, T., Im, C. “Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10426456/v1](https://doi.org/10.21203/rs.3.rs-10426456/v1). Later; state of the art for M03 across signals (EMG vocabulary registration). [later] [wiki: doi-10.21203-rs.3.rs-10426456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426456/article.md)
6. <a id="ref-6"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 2023, 1-21. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Later; best five-shot new-command result across signals for M03 (lip video, 30 commands). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md)
7. <a id="ref-7"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; same group; earlier Track 3 study (M12). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
8. <a id="ref-8"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Later report of the Track 3 competition held with the 2021 Winter Conference on BCI (results [concurrent]); organisers' description of Track 3 splits, validation rules and the best test-trial result (M12). [later] [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
9. <a id="ref-9"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; same Coretto words with nested cross-validation (M06, M12). Not compared by the target. [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/few-shot-user-vocabulary-enrollment.csv`](../../components/M03/few-shot-user-vocabulary-enrollment.csv): M03 topic "few-shot-user-vocabulary-enrollment", every candidate paper with its decision (1526 slot-filled, 30 pattern match, usual design in 7, 3 read in full)
- [`components/M06/imagined-speech-eeg-metric-learning-encoder.csv`](../../components/M06/imagined-speech-eeg-metric-learning-encoder.csv): M06 topic "imagined-speech-eeg-metric-learning-encoder", every candidate paper with its decision (7345 slot-filled, 377 pattern match, usual design in 30, 3 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes (M05) and 10-h wear tests (M13) are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (M12, behind); all-weather rests on 4-8 word subsets.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting (M04) is a new text-entry action, shown in one participant; label timing (M02) and decoder (M06) are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).
- [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/) (2021). Standard CNN+GRU and a per-person-vs-pooled sweep; the 85% is one unnamed person's test with no spread reported, and out-of-sample transfer is not shown to exceed chance.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
