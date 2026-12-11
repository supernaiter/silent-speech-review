# Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding

Saravanakumar Duraisamy, Luis A. Leiva. Interspeech 2026, pp. 4790-4795, 2026. DOI: [10.21437/Interspeech.2026-2884](https://doi.org/10.21437/Interspeech.2026-2884)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined words | Cued imagined speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels; subject labels for the adversary | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Pooled training; gradient-reversal subject adversary | Adversarial identity classifier (of 10 prior) | 7 of 8,995 | ● Standard (–) |
| M04 Use-time act | Offline, five cued words | Offline, closed set |  | ● Standard (–) |
| M05 Sensing | 64-channel scalp EEG, 500 Hz | Scalp EEG |  | ● Standard (–) |
| M06 Decoding | Connectivity priors as attention biases on EEGPT | Graph features to a classifier (of 4 prior) | 4 of 8,995 | ▲ Ahead (–) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of five words | Closed-set labels |  | ● Standard (–) |
| M09 Confirmation | None | None (offline) |  | – Not applicable (–) |
| M10 Correction | None | None (offline) |  | – Not applicable (–) |
| M11 Eval reference | Cue labels | Cue-defined labels |  | ● Standard (–) |
| M12 Evaluation | Held-out subjects; test-time subject inputs unstated | Per-subject testing (of 7 prior) | 6 of 8,995 | ✕ Not reported (–) |
| M13 Hardware & limits | Offline laboratory | Laboratory only |  | ● Standard (–) |

</details>

## Verdict

On five-word imagined speech with held-out subjects (15 per dataset), the 31.20% on the BCI Competition 2020 recordings and 30.36% on the Overt/Covert recordings [[1]](#ref-1) were a new best as reported, 5.58 and 3.21 points above the same authors' 2025 BiLSTM (25.62%, 27.15%) [[2]](#ref-2)<!--calc-->, provided the held-out subject contributes no test-time statistics; three [concurrent] studies by other groups find chance under that protocol [[3]](#ref-3) [[4]](#ref-4) [[5]](#ref-5), and leakage-controlled within-subject results on the same recordings reach only 30.2% and 31.47% [[3]](#ref-3) [[5]](#ref-5). The connectivity-biased attention is ahead: none of the 4 earlier imagined-speech EEG graph decoders biases attention with connectivity (Appendix) and it gives the larger ablation gain; the same group's [concurrent] ICASSP 2026 graph-biased Transformer shares the idea, and the windowed increment over it is not separated. The gradient-reversal subject adversary is standard: 7 of 10 earlier non-acoustic speech decoders that remove identity use it (Appendix). Gains are measured against EEGPT (23.60%) and baselines near 20%, not the authors' stronger 2025 result, and the subject mean prior of Eq. 5 (Sec. 2.3.2) is undefined for a held-out subject, so the "strict" protocol is not established.

## Against the field, component by component

### M06 Processing: connectivity priors as attention biases

**Usual approach:** The 4 earlier imagined-speech EEG decoders with an electrode graph feed graph-derived features to a classifier [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8) [[9]](#ref-9) (Appendix); the last already uses time-varying correlation graphs, as graph Fourier features to an LSTM with attention after its last layer. The paper adds windowed connectivity priors to the attention logits of a pretrained EEG Transformer (Sec. 2.3.3).

**State of the art:** The best earlier held-out-subject result on these recordings, 25.62% (2025), used no graph [[2]](#ref-2).

Graph priors give 28.30% and 27.60%, against 27.40% and 26.90% for the adversary alone (Table 3): +4.70 and +3.80 points over EEGPT<!--calc-->. Ahead by design, on two datasets of 15 subjects. Against the 2025 BiLSTM the graph variant alone leads by 2.68 and 0.45 points<!--calc-->, within one across-subject SD (3.55 to 4.85), so beating the best earlier system needs both changed components. The claim that existing approaches "rely on static connectivity matrices" (Sec. 1) does not hold for [[9]](#ref-9); the static arm of Table 4 uses one prior "per subject and class in the training set" (Sec. 3.3), with no rule for an unlabelled test trial. The authors concede that short-window priors are noisy (Sec. 4.1).

### M03 Training: gradient-reversal subject adversary

**Usual approach:** Of 10 earlier non-acoustic speech decoders that remove speaker or subject identity from the encoder, 7 use an identity classifier by gradient reversal or domain-adversarial training, from lipreading in 2017 [[10]](#ref-10) to cross-subject EEG-EMG tone decoding in 2025 [[11]](#ref-11) (Appendix).

**State of the art:** The best earlier figure on this measure, 25.62% (2025), used no adversary [[2]](#ref-2).

The adversary lifts EEGPT by 3.80 and 3.10 points (Table 3)<!--calc-->, yet on the Overt/Covert recordings it stays below the 2025 BiLSTM (26.90% against 27.15%). The probe falls from 18.23% to 7.00% (chance 6.67%, Sec. 3.4); the authors note invariance is incomplete (Sec. 4.1). Standard.

### M12 Evaluation: held-out subjects with subject-conditioned parts

**Usual approach:** Of 7 earlier studies on the BCI Competition 2020 recordings, 6 train and test within each subject [[12]](#ref-12) [[13]](#ref-13); 1 holds out subjects, the authors' own (Appendix). The paper's protocol is the stricter one.

**State of the art:** The prior best was 25.62%, five words, leave-one-subject-out, 15 subjects (2025, same authors) [[2]](#ref-2); [concurrent] 2026 studies give chance [[3]](#ref-3) [[4]](#ref-4) [[5]](#ref-5).

Eq. 5 shrinks each window prior toward "a subject-specific mean prior" "from the training split of the corresponding LOSO fold" (Sec. 2.3.2), which cannot exist for the held-out subject; with ρ = 0.2 in use (Table 1), it is either a training-subject average, harmless, or a mean over the test subject's trials, which makes the protocol transductive rather than subject-independent. This undoes the claim that it "improves strict LOSO accuracy" (Sec. 5) until stated, more so as LaBraM, here at 20.3%, matches the [concurrent] 20.2% [[3]](#ref-3) while the full model sits about 10 points above every [concurrent] held-out-subject result and level with within-subject ones<!--calc-->. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined words | Cued imagined speech | – | standard |
| M02 Training-only supervision | Word labels; subject labels for the adversary | Class labels only | – | standard |
| M03 Training and adaptation | Pooled training; gradient-reversal subject adversary | Adversarial identity classifier (of 10 prior) (7) | – | standard |
| M04 Use-time action | Offline, five cued words | Offline, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG, 500 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | Connectivity priors as attention biases on EEGPT | Graph features to a classifier (of 4 prior) (4) | – | ahead |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of five words | Closed-set labels | – | standard |
| M09 Confirmation | None | None (offline) | – | not applicable |
| M10 Correction | None | None (offline) | – | not applicable |
| M11 Reference construction | Cue labels | Cue-defined labels | – | standard |
| M12 Evaluation | Held-out subjects; test-time subject inputs unstated | Per-subject testing (of 7 prior) (6) | Prior best 25.62%, five words, leave-one-subject-out, 15 subjects, BCI Competition 2020 (2025, same authors) [[2]](#ref-2) | not reported |
| M13 Device and cost | Offline laboratory | Laboratory only | – | standard |

## Where the claims outrun the evidence

- The gain is stated as +7.60 and +6.56 points over EEGPT (Sec. 3.2) and against a CNN-BiLSTM at 20.8% (Table 5); the authors' 2025 BiLSTM, which concluded that "cross-subject modeling is ineffective" [[2]](#ref-2), is cited only for variability (Sec. 1).

## What the field needs next

- **M12:** rerun with the subject mean prior, then the subject embedding, replaced by training-subject averages, beside Table 3.
- **M06:** compare the priors with time-resolved graph features [[9]](#ref-9) under the same protocol.

## Questions for the authors

- For each held-out subject, what supplies the subject embedding, the mixture weights and the mean prior?
- How is the per-class static prior of Table 4 applied to an unlabelled test trial?
- Fig. 1 has β and subject-conditioned mixture weights, Eq. 9 and Eq. 6 neither: which was run?
- Was the subject probe of Sec. 3.4 trained on 14 or 15 subjects, and is 6.67% its chance level?
- Which data selected α and ρ (Sec. 3.3), and what is β?

## Appendix: literature search

Window: prior = first public before 2026-03; [concurrent] 2026-03 to 2027-03; [later] after 2027-03 (target first public 2026-09, Interspeech 2026 proceedings; no earlier version found).

- M06, imagined-speech-eeg-graph-network-decoder. Inclusion rule: decoders of imagined, inner, covert or unspoken speech from scalp EEG whose classifier uses an electrode graph (held-out-subject scalp-EEG classification is the matched condition, so intracranial and MEG graph decoders are a different setting) (graph signal processing or graph learning features, connectivity networks, learned graph convolution or attention); connectivity used only as analysis, reviews, intracranial, MEG and fMRI work, attention decoding and lip-reading graph networks excluded; versions merged by title. Slot-filled: 7,345 unique studies; keyword match: 26 unique studies (records and main text), every candidate included or excluded. Prior designs (of 4, labelled study by study): graph-derived features to a conventional or recurrent classifier 4 (time-resolved graphs 1, [[9]](#ref-9)), learned graph attention or connectivity bias 0. [Concurrent]: Hao et al. 2026 (pyramid graph convolution) and the target. Known-item recall 1.0 (1 of 1 in-population decoder cited by the target, [[6]](#ref-6)). Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9).
- M03, adversarial-speaker-removal-from-signal-encoder. Inclusion rule: decoders of speech or text from a non-acoustic speech signal (lip or face video, articulatory imaging, EMG, EEG or intracranial recordings) whose encoder is trained to remove speaker, subject or session identity (an identity classifier, a variational split or a mutual-information penalty); GAN discriminators on generated audio, plain multi-speaker training and evaluation-only speaker classifiers excluded; versions merged by title. Slot-filled: 1,526 unique studies; keyword match: 18 unique studies. Prior designs (of 10, labelled study by study): adversarial identity classifier 7, variational split or mutual-information penalty 3; excluded: 6 keyword-matched decoders without identity removal, talking-face generation and auditory attention detection. [Concurrent]: ALIGN 2026 (intracranial, gradient reversal). Known-item recall 1.0 (topic table seeds; the target cites no study in this population). Read: [[10]](#ref-10), [[11]](#ref-11).
- M12, bci2020-imagined-speech-benchmark. Inclusion rule: studies reporting classification on the 2020 International BCI Competition Track 3 imagined-speech data (15 subjects, five words or phrases, 64-channel EEG), classified by the test data scored; papers that only cite the dataset excluded; versions merged by title. Slot-filled: 6,960 unique studies; keyword match: 16 unique studies. Prior designs (of 7, labelled study by study): per-subject training and testing 6 [[14]](#ref-14) [[12]](#ref-12) [[13]](#ref-13) [[15]](#ref-15) [[16]](#ref-16) [[17]](#ref-17), held-out subjects 1 [[2]](#ref-2). [Concurrent]: [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5), and four further 2026 studies. Known-item recall 0.33 for the topic table's earlier seeds; 1.0 (2 of 2) for the decoders on these recordings that the target cites. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[14]](#ref-14), [[12]](#ref-12), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Duraisamy, S., Leiva, L. A. “Subject-Invariant Dynamic Graph Modeling for Cross-Subject EEG Imagined Speech Decoding.” *Proc. Interspeech 2026*, 2026, 4790-4795. doi:[10.21437/Interspeech.2026-2884](https://doi.org/10.21437/Interspeech.2026-2884). Target. Proceedings version. [wiki: isca-duraisamy26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duraisamy26_interspeech/article.md)
2. <a id="ref-2"></a>Duraisamy, S., Rekrut, M., Leiva, L. A. “Functional Connectivity and Hilbert-Based Features for Covert Speech EEG Variability Analysis and Classification.” *Proc. Interspeech 2025*, 2025, 2915-2919. doi:[10.21437/Interspeech.2025-1986](https://doi.org/10.21437/Interspeech.2025-1986). Prior, same authors; held-out-subject results on the same two datasets (Table 3); cited by the target only for variability. [wiki: isca-duraisamy25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duraisamy25_interspeech/article.md) [wiki: isca-duraisamy25-coverteeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duraisamy25-coverteeg/article.md)
3. <a id="ref-3"></a>Khanday, O. M., Ben Ticha, M. B., Belfrouh, S., Ouellet, M., Gonzalez-Lopez, J. A. “Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding.” *arXiv preprint*, 2026. arXiv:[2607.27268](https://arxiv.org/abs/2607.27268). Concurrent; leave-one-subject-out on BCI Competition 2020 Track 3 (Table 3). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding) [wiki: arxiv-2607.27268](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.27268/article.md) [wiki: arxiv-2607-27268-eegfm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-27268-eegfm/article.md) [wiki: arxiv-2607-27268-eegfmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-27268-eegfmspeech/article.md) [wiki: arxiv-2607.27268-eegf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.27268-eegf/article.md)
4. <a id="ref-4"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Proc. Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144-150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Concurrent; zero-shot leave-one-subject-out on BCI Competition 2020 Track 3 (Table 2). [concurrent] [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md) [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md)
5. <a id="ref-5"></a>Adeika, B. I., Osuagwu, O. “Cross-subject decoding of imagined speech from scalp EEG: a leakage-controlled evaluation on three public corpora.” *arXiv preprint*, 2026. arXiv:[2610.20954](https://arxiv.org/abs/2610.20954). Concurrent; leakage-controlled within- and cross-subject results on BCI Competition 2020 Track 3 (Table 3). [concurrent]
6. <a id="ref-6"></a>Einizade, A., Mozafari, M., Jalilpour, S., Bagheri, S., Hajipour Sardouie, S. “Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques.” *Neuroscience Informatics*, 2022, 2(3), 100091. doi:[10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091). Prior; graph features with SVMs; cited by the target (ref. [30]). [wiki: doi-10.1016-j.neuri.2022.100091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuri.2022.100091/article.md)
7. <a id="ref-7"></a>Mohan, A., Anand, R. S. “Classification of Imagined Speech Signals Using Functional Connectivity Graphs and Machine Learning Models.” *Research Square preprint*, 2024. doi:[10.21203/rs.3.rs-4809756/v1](https://doi.org/10.21203/rs.3.rs-4809756/v1). Prior; connectivity graph features to conventional classifiers. [wiki: doi-10.21203-rs.3.rs-4809756-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-4809756-v1/article.md)
8. <a id="ref-8"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint*, 2024. arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Prior; connectivity networks as input to conventional models. [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)
9. <a id="ref-9"></a>Selcuk, C., Boulgouris, N. V. “Dynamic graph representation of EEG signals for speech imagery recognition.” *Journal of Neural Engineering*, 2025, 22(6), 066043. doi:[10.1088/1741-2552/ae2ccb](https://doi.org/10.1088/1741-2552/ae2ccb). Prior; time-varying correlation graphs as graph Fourier features to an LSTM with attention after its last layer; not cited by the target.
10. <a id="ref-10"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; domain-adversarial speaker removal in lipreading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md)
11. <a id="ref-11"></a>Zhuang, Y., Huang, C., Yu, Z., Zou, Y., Ju, J. “CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding.” *arXiv preprint*, 2025. arXiv:[2511.10935](https://arxiv.org/abs/2511.10935). Prior; gradient reversal to a subject discriminator, cross-subject EEG-EMG tone decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding) [wiki: arxiv-2511.10935-catnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.10935-catnet/article.md) [wiki: arxiv-2511.10935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.10935/article.md)
12. <a id="ref-12"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; per-subject 5-fold cross-validation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
13. <a id="ref-13"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; dataset and competition results, per subject on released test trials; cited by the target as the dataset (ref. [31]). [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
14. <a id="ref-14"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; per-subject, validation trials used as test. [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
15. <a id="ref-15"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Prior; per-subject evaluation; cited by the target (ref. [12]). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md) [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md)
16. <a id="ref-16"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Prior; 10-fold cross-validation. [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
17. <a id="ref-17"></a>Wang, S., Deng, Y., Bao, Z., Zhan, X., Duan, Y. “NeuroTTT: Bridging Pretraining-Downstream Task Misalignment in EEG Foundation Models via Test-Time Training.” *arXiv preprint*, 2025. arXiv:[2509.26301](https://arxiv.org/abs/2509.26301). Prior; imagined speech without held-out subjects. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim) [wiki: arxiv-2509.26301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26301/article.md) [wiki: arxiv-2509-26301-neurottt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-26301-neurottt/article.md)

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
- [`components/M03/adversarial-speaker-removal-from-signal-encoder.csv`](../../components/M03/adversarial-speaker-removal-from-signal-encoder.csv): M03 topic "adversarial-speaker-removal-from-signal-encoder", every candidate paper with its decision (1526 slot-filled, 18 pattern match, usual design in 6, 3 read in full)
- [`components/M06/imagined-speech-eeg-graph-network-decoder.csv`](../../components/M06/imagined-speech-eeg-graph-network-decoder.csv): M06 topic "imagined-speech-eeg-graph-network-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
