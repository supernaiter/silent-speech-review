# SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG

Cunhang Fan, Sheng Zhang, Jingjing Zhang, Zexu Pan, Zhao Lv. ICASSP 2025 (first public January 2025). DOI: [10.1109/ICASSP49660.2025.10888785](https://doi.org/10.1109/ICASSP49660.2025.10888785); arXiv: [2501.10402](https://arxiv.org/abs/2501.10402)

## Verdict

The headline, 0.069 Pearson r for mel reconstruction on SparrKULee (Table I) [[1]](#ref-1), had no shared measure at release: the 0.063 it beats is ConvConcatNet's 520-model ensemble scored on unseen subjects and stories [[2]](#ref-2), while SSM2Mel feeds test-subject IDs and reports no unseen-subject score; reruns by the same group give 0.066 on held-out stories and 0.041 on held-out subjects, under DMF2Mel's 0.074 and 0.048 [[3]](#ref-3) [concurrent], and HFFN-ID [later] reports 0.0723 against a 0.0692 rerun [[4]](#ref-4). The Mamba backbone (M06) is new to this task but standard: an all-Mamba model scores 0.051, level with VLAAI's 0.050 (Table IV). Subject-ID conditioning (M03) is standard, after HappyQuokka [[5]](#ref-5). Evaluation (M12) is behind: 3 of 4 earlier mel or MFCC decoders of heard speech test subjects absent from training (Appendix), and Table I sets a seen-subject score against unseen-subject baselines. The state-of-the-art claim (Sec. I) is not established, and "imagined speech" (Abstract) labels EEG recorded while listening.

## Against the field, component by component

### M12 Evaluation: seen-subject score against unseen-subject baselines

**Usual approach:** 3 of 4 earlier decoders that output a mel spectrogram or MFCC from listeners' EEG test subjects absent from training (Appendix): ConvConcatNet validates on "unseen stimuli and evoked EEG from unseen subjects" [[2]](#ref-2), the cross-attention WaveNet holds out participants [[6]](#ref-6), FESDE scores unseen subjects [[7]](#ref-7).

**State of the art:** DMF2Mel (2025) [concurrent] reports both conditions with the challenge weighting, 0.0653 against 0.0577 for its rerun of SSM2Mel [[3]](#ref-3).

Table I's baselines, 0.050, 0.058 and 0.063, equal the four-fold means in ConvConcatNet's Table 2, where every fold holds out subjects and stimuli<!--calc-->. SSM2Mel's split is "training (80%), validation (10%), and testing (10%)" with no unit stated (Sec. III-A), and its ESM module needs each test subject's ID. The 38% gain over VLAAI thus compares different conditions; the authors only say their lead "may be attributed" to the design (Sec. III-C). Matched, SSM2Mel scores 0.041 on held-out subjects [[3]](#ref-3), level with the 0.0420 [[2]](#ref-2) and 0.0413 [[6]](#ref-6) that placed first and second in the 2024 challenge on its own unseen-subject test. Behind on the best comparable work: 3 earlier decoders meet the condition, ConvConcatNet read in full.

### M06 Processing: Mamba and attention backbone with an S4 U-Net

**Usual approach:** 6 of 11 earlier neural-network decoders that regress the envelope or mel spectrogram from listeners' EEG are convolutional, VLAAI [[8]](#ref-8) and ConvConcatNet [[2]](#ref-2) among them; none of the 11 uses a selective state-space layer (Appendix).

**State of the art:** DMF2Mel (2025) [concurrent], same group, keeps a Mamba block: 0.074 on held-out stories against 0.066 for SSM2Mel [[3]](#ref-3); HFFN-ID (2026) [later] reaches 0.0723 against 0.0692 [[4]](#ref-4).

The claim of a U-Net of S4 layers used "for the first time" (Sec. I) is narrow: FESDE encoded listened-speech EEG with S4 layers seven months earlier [[7]](#ref-7) (Appendix)<!--calc-->. The Mamba layer is the new part, and the paper's evidence does not credit it: all-Mamba 0.051, all-MHSA 0.057, hybrid 0.069 (Table IV), results the authors call "preliminary" (Sec. III-D). Efficiency is claimed but not measured; HFFN-ID later timed SSM2Mel's training at 44149.62 s with 6.88M parameters [[4]](#ref-4). Standard.

### M03 Training: subject-identity conditioning

**Usual approach:** VLAAI [[8]](#ref-8) and ConvConcatNet [[2]](#ref-2) train one model without identity input and score new subjects; HappyQuokka added a conditioner for "seen individuals" [[5]](#ref-5), which the paper credits (Sec. II-B).

**State of the art:** HFFN-ID (2026) [later] extends subject-ID modulation to 0.0723 [[4]](#ref-4).

Removing ESM costs 0.006 (0.063 against 0.069, Table III)<!--calc-->, measured only where each test subject has a trained ID; the paper does not say how an unseen ID is handled (Sec. II-B). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Flemish stories (SparrKULee) | Listening to continuous speech | – | standard |
| M02 Training-only supervision | Stimulus mel spectrogram; negative Pearson plus L1 loss | Stimulus acoustic feature as target | – | standard |
| M03 Training and adaptation | One-hot subject ID through ESM | One model without identity input, scored on new subjects | HFFN-ID 0.0723 Pearson r, 80/10/10 split, 2026 [[4]](#ref-4) | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | Scalp EEG, 64 Hz, Wiener filtering, common average | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | Mamba and attention hybrid, S4 U-Net, external attention | Convolutional network; of 11 prior (6) | DMF2Mel 0.074 held-out stories, 0.048 held-out subjects, 2025 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram (no vocoder) | Envelope or mel spectrogram | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio mel | Stimulus audio | – | standard |
| M12 Evaluation | Own 80/10/10 split, unit unstated; copied unseen-subject baselines | Results on subjects absent from training; of 4 prior (3) | DMF2Mel score 0.0653 against 0.0577 for SSM2Mel, 2025 [[3]](#ref-3) | behind |
| M13 Device and cost | Efficiency claimed, no runtime reported | Offline, no runtime | – | not reported |

## Where the claims outrun the evidence

- "Imagined speech" (Abstract, §II-B): SparrKULee records people listening to stories (§III-A); the index terms also expand EEG as "Electrocorticography".
- The text gives 0.068 (§III-C); Table I gives 0.069.
- "State-of-the-art performance on public datasets" (§IV) rests on one dataset and baselines from another protocol (Table I).
- ConvConcatNet's authors asked whether mel decoding exceeds what the mel shares with the envelope [[2]](#ref-2); SSM2Mel has no such control (§III-C).

## What the field needs next

- M12: held-out-story and held-out-subject scores over seeds, every baseline rerun on one split [[3]](#ref-3).
- M03: subject conditioning with a fallback for new listeners, tested against a subject-independent model [[2]](#ref-2).
- M06: Mamba blocks swapped for attention or convolution at matched parameter count, with runtime [[4]](#ref-4).

## Questions for the authors

- What is the unit of the 80/10/10 split, and do test subjects appear in training?
- Were the Table I baselines rerun on your split or taken from ConvConcatNet's cross-validation?
- How does ESM treat a subject ID absent from training?
- What α weights the L1 loss, which checkpoint is reported, and which mel settings define the target?

## Appendix: literature search

Window: prior = first public before 2024-07; [concurrent] 2024-07 to 2025-07; [later] after 2025-07 (target first public 3 Jan 2025, arXiv:2501.10402v1). One population for M06 and M12. Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening; linear backward decoders, TRF and CCA, match/mismatch and attention classifiers without a regressed output, intracranial, MEG-only and fMRI recordings, imagery and production tasks, text output, datasets, reviews and neurophysiology studies are excluded; versions merged by title; the target's reference list and works described by included studies screened by the same rule, also without source text in the collection. Records screened: 322 (136 from keyword matches on title and index text, 186 added from the envelope-decoder topic table, the SparrKULee screen and reference lists); excluded 285; included 37 records, 22 unique studies besides the target: prior 11, [concurrent] 4, [later] 7; unclassified 0. Prior studies: de Taillez et al. 2017 and Thornton et al. 2022 (no source text in the collection), Ciccarelli et al. 2019, Krishna et al. 2019, Zhang et al. 2020, Keshavarzi et al. 2022, VLAAI 2022 [[8]](#ref-8), HappyQuokka 2023 [[5]](#ref-5), ConvConcatNet 2024 [[2]](#ref-2) (read from arXiv v1), cross-attention WaveNet 2024 [[6]](#ref-6), FESDE 2024 [[7]](#ref-7).

- M06, eeg-acoustic-feature-regression-backbone. Inclusion rule: the population above; design compared: backbone family. Slot-filled: 7,345 unique studies; keyword matches 116 unique studies. Prior (of 11): convolutional 6, fully connected 1, LSTM 1, transformer 1, WaveNet with cross-attention 1, convolution with S4 layers 1 (FESDE); selective state-space layer 0 (confirmed). Deciding priors read: [[7]](#ref-7), [[2]](#ref-2), [[6]](#ref-6). State of the art [[3]](#ref-3), Table 1; [[4]](#ref-4), Table 2.
- M12, eeg-acoustic-feature-regression-test-condition. Inclusion rule: the population above; design compared: whether test subjects are absent from training. Slot-filled: 6,960 unique studies; keyword matches 116 unique studies. Prior decoders with mel, MFCC or waveform output: 4; subjects absent from training 3 of 4 (confirmed: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7)); Krishna et al. 2019 states no subject-disjoint test; among envelope decoders VLAAI also tests 26 holdout subjects [[8]](#ref-8). Behind: 3 comparable earlier works meet the condition; best comparable work [[2]](#ref-2), read in full; its Table 2 four-fold means are 0.0505, 0.05795 and 0.0632 for VLAAI, ConvConcatNet and the ensemble<!--calc-->. State of the art [[3]](#ref-3), Table 1.
- M03 (no audit): the subject-identity precedent is HappyQuokka's conditioner for seen individuals [[5]](#ref-5), credited by the target (Sec. II-B).

## References

Numbered by first citation. BibTeX in the same order and keys: [ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg.bib](ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg.bib).

1. <a id="ref-1"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888785](https://doi.org/10.1109/ICASSP49660.2025.10888785). arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). First public as arXiv:2501.10402v1 (3 Jan 2025); ICASSP 2025. [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
2. <a id="ref-2"></a>Xu, X., Wang, B., Yan, Y., Zhu, H., Zhang, Z., Wu, X., et al. “ConvConcatNet: A Deep Convolutional Neural Network to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 113-114. doi:[10.1109/ICASSPW62465.2024.10626859](https://doi.org/10.1109/ICASSPW62465.2024.10626859). arXiv:[2401.04965](https://arxiv.org/abs/2401.04965). Prior; first place in Task 2 of the ICASSP 2024 Auditory EEG Challenge; numbers from arXiv:2401.04965v1.
3. <a id="ref-3"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, M., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). Same group; re-implements SSM2Mel. [concurrent] [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
4. <a id="ref-4"></a>Huang, C., Liu, Z., Peng, Y., Kong, W. “HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction.” *International Joint Conference on Artificial Intelligence (IJCAI)*, 2026, 3612-3620. doi:[10.24963/ijcai.2026/402](https://doi.org/10.24963/ijcai.2026/402). [later] [wiki: ijcai-2026-402-hffnid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcai-2026-402-hffnid/article.md)
5. <a id="ref-5"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior.
6. <a id="ref-6"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). Prior; first public as the ICASSP 2024 workshop challenge paper (doi:10.1109/ICASSPW62465.2024.10627006, April 2024); numbers from the Interspeech version. [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md) [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md)
7. <a id="ref-7"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Prior; FESDE. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
8. <a id="ref-8"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
