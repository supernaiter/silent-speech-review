# Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction

Hao Li, Yuan Fang, Xueliang Zhang, Fei Chen, Guanglai Gao. Interspeech 2024 (first public April 2024 as the ICASSP 2024 challenge paper). DOI: [10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662)

## Verdict

On the 2024 Auditory EEG Challenge's hidden mel test (20 unseen listeners, unseen stories), the system's 0.0413 Pearson r [[1]](#ref-1) nearly doubled the only earlier score on that test, the organizers' linear decoder at 0.0214, and stood level with the best, 0.0007 behind ConvConcatNet's 0.0420 [concurrent] [[2]](#ref-2), [[3]](#ref-3)<!--calc-->; no later paper reports this test; higher later figures (DMF2Mel 0.048, HFFN-ID 0.0723) come from other splits [[4]](#ref-4), [[5]](#ref-5). The changed processing (M06), WaveNet stages joined by cross-attention to the previous stage's output, is standard: WaveNet came from an earlier envelope decoder [[6]](#ref-6) and alone scores 0.0580 against 0.047 for the authors' VLAAI run (Tables 1 and 2), while cross-attention and cascade add 0.0071. The training-only targets (M02, +0.002) and cross-participant Mixup (M03, +0.0039) are standard and measured once each. The main overreach is in evaluation (M12): every comparison and ablation uses participants 27 to 42, the set that selected the model (Sec. 3.2), so the "significant contribution" of each module (Sec. 4.2) rests on no held-out test, repeated run or statistical test. The "modality gap" the cross-attention bridges lies between the EEG and the network's own coarser prediction (Sec. 2.1).

## Against the field, component by component

### M06 Processing: WaveNet cascade with cross-attention to the previous output

**Usual approach:** Of 9 earlier neural decoders that regress an acoustic feature from listeners' EEG, 5 are convolutional, VLAAI among them [[7]](#ref-7); one is a transformer, HappyQuokka [[8]](#ref-8), and one an adapted WaveNet [[6]](#ref-6), all three for the speech envelope (Appendix). The paper keeps WaveNet (Sec. 2.2) and adds cross-attention between the EEG and the previous stage's envelope or mel output (Sec. 2.1).

**State of the art:** ConvConcatNet (2024) [concurrent] holds the best score on the same hidden test, 0.0420 with a convolutional network and no cross-attention [[3]](#ref-3); no later decoder reports that test [[4]](#ref-4), [[5]](#ref-5).

The system leads the authors' VLAAI run by 0.018 on the validation listeners (0.0651 against 0.047, Table 1)<!--calc-->; WaveNet alone (Ablation-1) reaches 0.0580 (Table 2), so about three fifths of that lead is the earlier backbone<!--calc-->, and cross-attention with the cascade adds 0.0071 in one run on the selection set (Sec. 4.2). On the hidden test it ends 0.0007 below a network without cross-attention [concurrent] and 0.0034 above the third entry, 0.0379 [[2]](#ref-2)<!--calc-->, so the test does not separate the design from other deep decoders. The stage-to-stage cross-attention differs from each of the 9 earlier backbones (Appendix), but its own contribution is small, shown once and unmeasured on held-out data. Standard.

### M12 Evaluation: comparisons on the selection set

**Usual approach:** 3 of 9 earlier decoders report subjects absent from training, among them VLAAI on 26 holdout subjects [[7]](#ref-7) and HappyQuokka at 0.0976 for the envelope [[8]](#ref-8); 4 report none, 2 are unclassified (Appendix). The headline here uses the challenge's hidden test, whose stories are all absent from training [[2]](#ref-2).

**State of the art:** The 2024 hidden test remains the strictest shared condition; DMF2Mel (2025) [later] tests 15 held-out listeners on training stories [[4]](#ref-4), and HFFN-ID (2026) [later] an 80/10/10 split [[5]](#ref-5).

The test design meets the stronger practice of the field, but every conclusion beyond the headline rests on participants 27 to 42: the checkpoint of the first 300 epochs was chosen on them, the 2000 Mixup epochs that follow have no stated stopping rule (Sec. 3.2), and Tables 1 and 2 report them. The module gains of 0.002, 0.0039 and 0.0071 (Sec. 4.2) come from one run each with no seeds, intervals or test, so the statement that "each module of the model demonstrates a significant contribution" is not established. Neither baseline was scored on the hidden test (Table 1), where the system's figure is 37% below its validation figure<!--calc-->. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Flemish stories | Listening to continuous speech | – | standard |
| M02 Training-only supervision | 10-band mel plus training-only envelope, 80-band mel and magnitude; L1, Pearson and KL loss | Stimulus acoustic feature as target; correlation loss | – | standard |
| M03 Training and adaptation | One model for all listeners; Mixup across participants | One model without identity input | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 64-channel BioSemi scalp EEG | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | WaveNet stages with cross-attention to the previous stage output | Convolutional network; of 9 prior (5) | ConvConcatNet [[3]](#ref-3) 0.0420, same test (concurrent) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 10-band mel spectrogram (no vocoder) | Envelope; mel output in none of 9 prior | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus mel from the challenge script | Stimulus audio | – | standard |
| M12 Evaluation | Hidden test for the headline; all comparisons on the selection set | A result on subjects absent from training; of 9 prior (3) | ConvConcatNet [[3]](#ref-3) 0.0420, same test (concurrent) | standard |
| M13 Device and cost | Offline; no runtime | Offline, no runtime | – | standard |

## Where the claims outrun the evidence

- Sec. 2.4 defines "Mel10" as "the first 10 coefficients obtained from the MFCC computation"; the challenge target is a 10-band mel spectrogram between 0 and 5000 Hz computed with librosa [[2]](#ref-2), and the description of Mel80 repeats the error.
- "Consistently outperforming other baselines" (Sec. 4.1) rests on one table on the listeners that picked the checkpoint (Table 1).
- The Abstract's ± values are undefined; the leaderboard gives 0.0169 as the deviation across test subjects [[2]](#ref-2).

## What the field needs next

- M12: baselines and ablations scored on listeners and stories held out from training and checkpoint choice, with at least three seeds.
- M06: the cross-attention to the previous prediction replaced by plain concatenation at equal parameter count, scored on the 2024 hidden test against ConvConcatNet [[3]](#ref-3).
- M02: the coarse-to-fine targets tested on a non-WaveNet backbone.

## Questions for the authors

- Which checkpoint of the 2000 Mixup epochs was submitted, and how was it chosen?
- Were DPRNN and VLAAI (Table 1) trained with the same epochs and Mixup?
- What does ± denote in the Abstract and Sec. 1: deviation across listeners, segments or runs?
- Is the Mel10 target the challenge's 10-band mel spectrogram or the first 10 MFCCs, as Sec. 2.4 states?
- Does Ablation-1 include Mixup?

## Appendix: literature search

Window: prior = first public before 2023-10; [concurrent] 2023-10 to 2024-10; [later] after 2024-10, by month (target first public April 2024 as the ICASSP 2024 challenge paper, doi:10.1109/ICASSPW62465.2024.10627006; numbers from the Interspeech 2024 version). One population for M06 and M12, shared with the two topic tables. Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening; linear backward decoders, TRF and CCA, match/mismatch and attention classifiers without a regressed output, intracranial, MEG-only and fMRI recordings, imagery and production tasks, text output, datasets, reviews and neurophysiology studies are excluded; versions merged by title. Records screened: 323; included 23 unique studies besides the target: prior 9, [concurrent] 3 (ConvConcatNet, FESDE, ADT), [later] 11; unclassified 0. The target's reference list was screened by the same rule: VLAAI and the adapted WaveNet included; 14 other references excluded (classification of produced or imagined speech, emotion, a review, a dataset, an intracranial production study, audio separation, general methods). Challenge scores are from the Task 2 leaderboard (84 rows, the linear baseline 80th) [[2]](#ref-2).

- M06, eeg-acoustic-feature-regression-backbone. Inclusion rule: the population above; design compared: backbone family. Slot-filled: 7,345 unique studies; keyword matches 116 unique studies. Prior (of 9): convolutional 5, fully connected 1, LSTM 1, transformer 1 (HappyQuokka), WaveNet 1 (adapted WaveNet, envelope); mel-spectrogram output 0 (ConvConcatNet is [concurrent]); cross-attention between EEG and an earlier output 0 by the recorded backbones. Known-item recall 1.0 (7 of 7 known decoders). Papers read: [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5).
- M12, eeg-acoustic-feature-regression-test-condition. Inclusion rule: the population above; design compared: a result on subjects absent from training. Slot-filled: 6,960 unique studies; keyword matches 116 unique studies. Prior (of 9): unseen-subject result 3 (VLAAI, HappyQuokka, adapted WaveNet); none found 4; unclassified 2 (no source text). The target meets the design through the challenge's hidden test.

## References

Numbered by first citation. BibTeX in the same order and keys: [cross-attention-guided-wavenet-for-eeg-to-mel-spectrogram-reconstruction.bib](cross-attention-guided-wavenet-for-eeg-to-mel-spectrogram-reconstruction.bib).

1. <a id="ref-1"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). First public as the ICASSP 2024 challenge paper (Fang, Li, Zhang, Chen, Gao; ICASSPW, doi:10.1109/ICASSPW62465.2024.10627006, April 2024); numbers from the Interspeech version. [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md) [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md)
2. <a id="ref-2"></a>Bollens, L., Puffay, C., Accou, B., Van hamme, H., Francart, T. “Auditory EEG Challenge, ICASSP 2024: Task 2 (regression) description, test set and leaderboard.” *KU Leuven ExpORL challenge pages*, 2024. <https://exporl.github.io/auditory-eeg-challenge-2024/task2/leaderboard/> Training data and linear baseline released 30 Aug 2023; leaderboard after the December 2023 submission deadline; scores from scores_task2_means.json, retrieved 12 Dec 2026.
3. <a id="ref-3"></a>Xu, X., Wang, B., Yan, Y., Zhu, H., Zhang, Z., Wu, X., et al. “ConvConcatNet: A Deep Convolutional Neural Network to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 113-114. doi:[10.1109/ICASSPW62465.2024.10626859](https://doi.org/10.1109/ICASSPW62465.2024.10626859). arXiv:[2401.04965](https://arxiv.org/abs/2401.04965). First place in Task 2 of the ICASSP 2024 Auditory EEG Challenge; numbers from arXiv:2401.04965v1. [concurrent]
4. <a id="ref-4"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). First public as arXiv:2507.07526v1 (10 Jul 2025). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction) [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
5. <a id="ref-5"></a>Huang, C., Liu, Z., Peng, Y., Kong, W. “HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction.” *International Joint Conference on Artificial Intelligence (IJCAI)*, 2026, 3612-3620. doi:[10.24963/ijcai.2026/402](https://doi.org/10.24963/ijcai.2026/402). [later] [wiki: ijcai-2026-402-hffnid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcai-2026-402-hffnid/article.md)
6. <a id="ref-6"></a>Van Dyck, B., Yang, L., Van Hulle, M. M. “Decoding Auditory EEG Responses Using an Adapted Wavenet.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095420](https://doi.org/10.1109/ICASSP49357.2023.10095420). Prior; ICASSP 2023 Auditory EEG Challenge entry (speech envelope).
7. <a id="ref-7"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
8. <a id="ref-8"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; numbers from arXiv:2305.06806v1.
