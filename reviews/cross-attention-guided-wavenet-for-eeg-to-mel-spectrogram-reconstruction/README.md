# Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction

Hao Li, Yuan Fang, Xueliang Zhang, Fei Chen, Guanglai Gao. Interspeech 2024 (first public April 2024 as the ICASSP 2024 challenge paper). DOI: [10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to Flemish stories | Listening to continuous speech |  | ● Standard (Challenge training data only.) |
| M02 Teacher signal | 10-band mel plus training-only envelope, 80-band mel and magnitude targets | Stimulus acoustic feature as target; correlation loss |  | ● Standard (Taken from the multi-target method the paper cites; adds 0.002 in one run (Sec. 4.2).) |
| M03 Train / calibrate | One model for all listeners; Mixup across participants | One model without identity input |  | ● Standard (Mixup as in the method the paper cites; adds 0.0039 in one run (Sec. 4.2).) |
| M04 Use-time act | Listening | Listening |  | ● Standard (As in the challenge setup.) |
| M05 Sensing | 64-channel BioSemi scalp EEG | Research-grade scalp EEG |  | ● Standard (As in the dataset.) |
| M06 Decoding | WaveNet stages with cross-attention to the previous stage output | Convolutional network; of 9 prior | 5 of 9 | ● Standard (Design used by 0 of 9 prior; added stages give 0.0071 of the 0.0097 lead over DPRNN; cross-attention never ablated alone.) |
| M07 Runtime aids | None | None |  | – Not applicable (Acoustic regression, no language model.) |
| M08 Output | 10-band mel spectrogram (no vocoder) | Envelope; mel output in none of 9 prior |  | ● Standard (Output fixed by the challenge.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline decoding.) |
| M10 Correction | None | None |  | – Not applicable (Offline decoding.) |
| M11 Eval reference | Stimulus mel from the challenge script | Stimulus audio |  | ● Standard (As in the challenge setup.) |
| M12 Evaluation | Hidden test for the headline; comparisons on validation listeners | Unseen-subject result; of 9 prior, 3 unclassified | 2 of 9 | ● Standard (Gains of 0.002-0.0071 from one run each against a 0.0153 listener spread; no seeds or paired test.) |
| M13 Hardware & limits | Offline; no runtime | Offline, no runtime |  | ● Standard (No runtime or parameter count reported.) |

</details>

## Verdict

On the 2024 Auditory EEG Challenge's hidden mel test (20 unseen listeners, unseen stories), the system's 0.0413 Pearson r [[1]](#ref-1) nearly doubled the only earlier score on that test, the organizers' linear decoder at 0.0214, and stood level with the best of the same round, 0.0007 behind ConvConcatNet's 0.0420 [concurrent] [[2]](#ref-2), [[3]](#ref-3)<!--calc-->; no later paper reports this test, and on the closest later condition a WaveNet control modelled on it scores 0.0446 over three seeds [[4]](#ref-4). The changed processing (M06), WaveNet stages joined by cross-attention to the previous stage's output, is new against all 9 earlier decoders (Appendix) but standard: its gain is shown once, on validation listeners, and no ablation isolates the cross-attention. Against the strongest baseline, DPRNN at 0.0554, the added stages account for 0.0071 of the 0.0097 lead (Tables 1 and 2)<!--calc-->. The coarse-to-fine targets (M02, +0.002) and cross-participant Mixup (M03, +0.0039) are general methods taken from the paper's references 12 and 13 (Sec. 4.2). The main overreach is in evaluation (M12): the "significant contribution" of each module (Sec. 4.2) rests on gaps of 0.002 to 0.0071 from one run each, against a 0.0153 spread across validation listeners, with no paired test and no test set kept apart from model selection (Sec. 3.2). The "modality gap" the cross-attention bridges lies between the EEG and the network's own coarser prediction (Sec. 2.1).

## Against the field, component by component

### M06 Processing: WaveNet cascade with cross-attention to the previous output

**Usual approach:** Of 9 earlier neural decoders regressing an acoustic feature from listeners' EEG, 5 are convolutional, VLAAI among them [[5]](#ref-5); one is a transformer, HappyQuokka [[6]](#ref-6), and one an adapted WaveNet [[7]](#ref-7), all three for the speech envelope (Appendix). The paper keeps WaveNet (Sec. 2.2) and adds cross-attention between the EEG and the previous stage's envelope or mel output (Sec. 2.1).

**State of the art:** No later work reports the 2024 hidden test, where ConvConcatNet (2024) [concurrent] scored 0.0420 [[3]](#ref-3); with listeners and stories held out, SHINE (2026) [later] reaches 0.0483 over three seeds, against 0.0446 for its WaveNet control based on this paper [[4]](#ref-4).

Against the strongest baseline in Table 1, DPRNN at 0.0554, the full system leads by 0.0097 on the validation listeners; WaveNet alone (Ablation-1, Table 2) leads by 0.0026, and the decoding blocks with the cascade add the remaining 0.0071<!--calc-->. The backbone's own share is not identifiable, since the loss, epochs and Mixup of Ablation-1 and both baselines are unstated (Sec. 3.3, Sec. 4.2). No ablation removes the cross-attention while keeping the cascade: Ablation-2 drops two of the three decoding blocks and their cross-attention together (Sec. 4.2). The design differs from each of the 9 earlier backbones (Appendix), but its contribution rests on one run on the listeners that chose the checkpoint. Standard.

### M12 Evaluation: comparisons on the selection set

**Usual approach:** 2 of 9 earlier decoders report subjects absent from training, VLAAI on 26 holdout subjects [[5]](#ref-5) and HappyQuokka at 0.0976 for the envelope [[6]](#ref-6); 4 report none, 3 are unclassified (Appendix). The headline here uses the challenge's hidden test, whose stories are all absent from training [[2]](#ref-2).

**State of the art:** The 2024 hidden test remains the strictest shared condition; DMF2Mel (2025) [later] tests 15 held-out listeners on training stories [[8]](#ref-8), HFFN-ID (2026) [later] an 80/10/10 split [[9]](#ref-9), and SHINE (2026) [later] holds out listeners and stories [[4]](#ref-4).

The headline test meets the stronger practice of the field; every other conclusion rests on participants 27 to 42, who chose the checkpoint of the first 300 epochs, with no stopping rule for the 2000 Mixup epochs (Sec. 3.2). Selection favours all arms alike; what leaves "each module of the model demonstrates a significant contribution" (Sec. 4.2) unsupported is that the gains of 0.002, 0.0039 and 0.0071 come from one run each, against a 0.0153 spread across validation listeners (Abstract), with no seeds or paired test. Neither baseline was scored on the hidden test (Table 1), where the system's figure is 37% below its validation figure<!--calc-->, a drop mixing unseen stories with selection. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Flemish stories | Listening to continuous speech | – | standard |
| M02 Training-only supervision | 10-band mel plus training-only envelope, 80-band mel and magnitude targets | Stimulus acoustic feature as target; correlation loss | – | standard |
| M03 Training and adaptation | One model for all listeners; Mixup across participants | One model without identity input | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 64-channel BioSemi scalp EEG | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | WaveNet stages with cross-attention to the previous stage output | Convolutional network; of 9 prior (5) | ConvConcatNet [[3]](#ref-3) 0.0420, same test (concurrent) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 10-band mel spectrogram (no vocoder) | Envelope; mel output in none of 9 prior | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus mel from the challenge script | Stimulus audio | – | standard |
| M12 Evaluation | Hidden test for the headline; comparisons on validation listeners | Unseen-subject result; of 9 prior, 3 unclassified (2) | ConvConcatNet [[3]](#ref-3) 0.0420, same test (concurrent) | standard |
| M13 Device and cost | Offline; no runtime | Offline, no runtime | – | standard |

## Where the claims outrun the evidence

- Sec. 2.4 defines "Mel10" as "the first 10 coefficients obtained from the MFCC computation"; the challenge target is a 10-band mel spectrogram between 0 and 5000 Hz computed with librosa [[2]](#ref-2).
- The Abstract's ± values are undefined; the leaderboard gives 0.0169 as the deviation across test subjects [[2]](#ref-2).

## What the field needs next

- M12: baselines and ablations scored on listeners and stories held out from training and checkpoint choice, with at least three seeds.
- M06: the cross-attention replaced by plain concatenation at equal parameter count, keeping the cascade, on the 2024 hidden test.

## Questions for the authors

- Which checkpoint of the 2000 Mixup epochs was submitted, and how was it chosen?
- Were DPRNN and VLAAI (Table 1) trained with the same loss, epochs and Mixup?
- What does ± denote in the Abstract and Sec. 1: deviation across listeners, segments or runs?
- Is the Mel10 target the challenge's 10-band mel spectrogram or the first 10 MFCCs, as Sec. 2.4 states?
- Does Ablation-1 include Mixup?

## Appendix: literature search

Window: prior = first public before 2023-10; [concurrent] 2023-10 to 2024-10; [later] after 2024-10, by month (target first public April 2024 as the ICASSP 2024 challenge paper, doi:10.1109/ICASSPW62465.2024.10627006; numbers from the Interspeech 2024 version). One population for M06 and M12, shared with the two topic tables. Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening; linear backward decoders, TRF and CCA, match/mismatch and attention classifiers without a regressed output, intracranial, MEG-only and fMRI recordings, imagery and production tasks, text output, datasets, reviews and neurophysiology studies are excluded; versions merged by title. Records screened: 323; included 23 unique studies besides the target: prior 9, [concurrent] 3 (ConvConcatNet, FESDE, ADT), [later] 11; unclassified 0. The target's reference list was screened by the same rule: VLAAI and the adapted WaveNet included; 14 other references excluded (classification of produced or imagined speech, emotion, a review, a dataset, an intracranial production study, audio separation, general methods). Challenge scores are from the Task 2 leaderboard (84 rows, the linear baseline 80th) [[2]](#ref-2).

- M06, eeg-acoustic-feature-regression-backbone. Inclusion rule: the population above; design compared: backbone family. Slot-filled: 7,345 unique studies; keyword matches 116 unique studies. Prior (of 9): convolutional 5, fully connected 1, LSTM 1, transformer 1 (HappyQuokka), WaveNet 1 (adapted WaveNet, envelope); mel-spectrogram output 0 (ConvConcatNet is [concurrent]); cross-attention between EEG and an earlier output 0 by the recorded backbones. Known-item recall 1.0 (7 of 7 known decoders). Papers read: [[5]](#ref-5), [[6]](#ref-6), [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4); the adapted WaveNet's backbone is from its title and the target's Sec. 2.2.
- M12, eeg-acoustic-feature-regression-test-condition. Inclusion rule: the population above; design compared: a result on subjects absent from training. Slot-filled: 6,960 unique studies; keyword matches 116 unique studies. Prior (of 9): unseen-subject result 2 (VLAAI, HappyQuokka); none found 4; unclassified 3 (no source text, the adapted WaveNet among them). The target meets the design through the challenge's hidden test.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). First public as the ICASSP 2024 challenge paper (Fang, Li, Zhang, Chen, Gao; ICASSPW, doi:10.1109/ICASSPW62465.2024.10627006, April 2024); numbers from the Interspeech version. [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md) [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md)
2. <a id="ref-2"></a>Bollens, L., Puffay, C., Accou, B., Van hamme, H., Francart, T. “Auditory EEG Challenge, ICASSP 2024: Task 2 (regression) description, test set and leaderboard.” *KU Leuven ExpORL challenge pages*, 2024. <https://exporl.github.io/auditory-eeg-challenge-2024/task2/leaderboard/> Training data and linear baseline released 30 Aug 2023; leaderboard after the December 2023 submission deadline; scores from scores_task2_means.json, retrieved 12 Dec 2026.
3. <a id="ref-3"></a>Xu, X., Wang, B., Yan, Y., Zhu, H., Zhang, Z., Wu, X., et al. “ConvConcatNet: A Deep Convolutional Neural Network to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 113-114. doi:[10.1109/ICASSPW62465.2024.10626859](https://doi.org/10.1109/ICASSPW62465.2024.10626859). arXiv:[2401.04965](https://arxiv.org/abs/2401.04965). First place in Task 2 of the ICASSP 2024 Auditory EEG Challenge; numbers from arXiv:2401.04965v1. [concurrent]
4. <a id="ref-4"></a>Xu, X., Yan, Y., Li, S., Zheng, L., Zhang, Z., Dong, M., et al. “SHINE: Sequential Hierarchical Integration Network for EEG and MEG.” *arXiv preprint*, 2026. arXiv:[2602.23960](https://arxiv.org/abs/2602.23960). Numbers from arXiv:2602.23960v2, Table 2. [later]
5. <a id="ref-5"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
6. <a id="ref-6"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; numbers from arXiv:2305.06806v1.
7. <a id="ref-7"></a>Van Dyck, B., Yang, L., Van Hulle, M. M. “Decoding Auditory EEG Responses Using an Adapted Wavenet.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095420](https://doi.org/10.1109/ICASSP49357.2023.10095420). Prior; ICASSP 2023 Auditory EEG Challenge entry (speech envelope).
8. <a id="ref-8"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). First public as arXiv:2507.07526v1 (10 Jul 2025). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction) [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
9. <a id="ref-9"></a>Huang, C., Liu, Z., Peng, Y., Kong, W. “HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction.” *International Joint Conference on Artificial Intelligence (IJCAI)*, 2026, 3612-3620. doi:[10.24963/ijcai.2026/402](https://doi.org/10.24963/ijcai.2026/402). [later] [wiki: ijcai-2026-402-hffnid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcai-2026-402-hffnid/article.md)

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
- [`components/M06/eeg-acoustic-feature-regression-backbone.csv`](../../components/M06/eeg-acoustic-feature-regression-backbone.csv): M06 topic "eeg-acoustic-feature-regression-backbone", every candidate paper with its decision (7345 slot-filled, 116 pattern match, usual design in 6, 6 read in full)
- [`components/M12/eeg-acoustic-feature-regression-test-condition.csv`](../../components/M12/eeg-acoustic-feature-regression-test-condition.csv): M12 topic "eeg-acoustic-feature-regression-test-condition", every candidate paper with its decision (6960 slot-filled, 116 pattern match, usual design in 6, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
