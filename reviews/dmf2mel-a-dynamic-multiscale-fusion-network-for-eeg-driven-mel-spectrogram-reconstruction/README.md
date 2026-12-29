# DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction

Cunhang Fan, Sheng Zhang, Jingjing Zhang, Enrui Liu, Xinhui Li, Gangming Zhao, Zhao Lv. ACM Multimedia (MM) 2025 (first public July 2025). DOI: [10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501); arXiv: [2507.07526](https://arxiv.org/abs/2507.07526)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to Flemish stories (SparrKULee) | Listening to continuous speech |  | ● Standard (Challenge dataset, 85 listeners.) |
| M02 Teacher signal | Stimulus mel; Pearson, L1 and InfoNCE loss | Stimulus acoustic feature as target; correlation loss |  | ● Standard (InfoNCE weight 0.1 adds 0.004 over none (Table 4).) |
| M03 Train / calibrate | One-hot subject ID through ESM, as in HappyQuokka and SSM2Mel | One model without identity input; one-hot conditioning in HappyQuokka |  | ● Standard (Removing ESM costs 0.005 (Table 2, split unstated); unseen IDs not described.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Framed as imagined speech; data are listening.) |
| M05 Sensing | Scalp EEG, 64 Hz, Wiener filtering, common average | Research-grade scalp EEG |  | ● Standard (Normalization not reported.) |
| M06 Decoding | Dual-branch convolution and attention fusion, KAN-based fusion, convMamba | Convolutional network; of 13 prior | 6 of 13 | ● Standard (Convolution with attention in 4 prior decoders; Mamba from SSM2Mel.) |
| M07 Runtime aids | None | None |  | – Not applicable (Acoustic regression, no language model.) |
| M08 Output | Mel spectrogram and envelope (no vocoder) | Envelope or mel spectrogram |  | ● Standard (No intelligibility measure.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus audio mel | Stimulus audio |  | ● Standard (Mel settings not reported.) |
| M12 Evaluation | Held-out stories (70 seen subjects) and 15 held-out subjects; baselines said to be rerun | A result on subjects absent from training; of 13 prior | 7 of 13 | ● Standard (Strongest priors not compared; some baseline values equal SSM2Mel tables; no seeds.) |
| M13 Hardware & limits | Linear complexity claimed, no runtime reported | Offline, no runtime |  | ✕ Not reported (HFFN-ID reports runtime for itself and SSM2Mel only.) |

</details>

## Verdict

DMF2Mel's 0.074 Pearson r on held-out stories and 0.048 on 15 held-out subjects (Table 1) [[1]](#ref-1) had no shared measure with the strongest prior mel decoders, which it never compares: ConvConcatNet scored 0.058 with one model and 0.063 ensembled on unseen SparrKULee subjects and stimuli, and 0.0420 on the challenge's hidden 20-subject test [[2]](#ref-2)<!--calc-->, while cross-attention WaveNet scored 0.0651 on held-out participants 27 to 42 [[3]](#ref-3); today HFFN-ID [later] reports 0.0723 on its own 80/10/10 split, listing DMF2Mel at 0.063 with no stated source [[4]](#ref-4). The fusion backbone (M06) is standard: convolution with attention was in 4 of 13 earlier decoders (Appendix), and the Mamba block comes from the group's own SSM2Mel [[5]](#ref-5). The InfoNCE term (M02) adds 0.004 (Table 4)<!--calc-->, and the one-hot subject embedding (M03) follows HappyQuokka [[6]](#ref-6) and SSM2Mel; both are standard. Evaluation (M12) meets the field's usual test on subjects absent from training, as 7 of 13 earlier decoders did (Appendix), but the state-of-the-art claim (Sec. 1) is not established: no seeds or repeated runs are reported (Sec. 5.2), the two best prior challenge systems are absent from Table 1, and several "re-implemented" baseline values equal SSM2Mel's own tables. "Imagined speech" (Abstract) labels EEG recorded while listening.

## Against the field, component by component

### M06 Processing: dual-branch multiscale fusion with convMamba

**Usual approach:** 6 of 13 earlier neural decoders of the envelope or mel spectrogram from listeners' EEG are convolutional (Appendix), VLAAI [[7]](#ref-7) among them; 4 already pair convolution with attention: ADT's "spatio-temporal convolution for EEG feature extraction, followed by [...] an anticausal masked transformer decoder" [[8]](#ref-8), cross-attention WaveNet [[3]](#ref-3), ConvConcatNet's blocks ending in "a sample spatial attention layer" [[2]](#ref-2) and HappyQuokka's FFT blocks [[6]](#ref-6).

**State of the art:** – No later work reports DMF2Mel's split; HFFN-ID (2026) [later] reports 0.0723 on its own 80/10/10 split [[4]](#ref-4).

The ablation credits each new module (removing DC-FAM gives 0.040, Table 2), but the convMamba, the one element none of the 13 earlier decoders has (Appendix), comes from SSM2Mel [concurrent], the group's own model first public on 3 Jan 2025 [[5]](#ref-5). Against SSM2Mel, rerun by the authors, the gain is 0.008 on held-out stories and 0.007 on held-out subjects (Sec. 6.1). The authors' per-subject test, median 0.077 against 0.064 (p < 0.01, Fig. 3), covers held-out stories only and one training run. Standard.

### M12 Evaluation: missing strongest priors, baselines of unclear origin

**Usual approach:** 7 of 13 earlier decoders report subjects absent from training (Appendix): VLAAI on 26 holdout subjects [[7]](#ref-7), HappyQuokka on held-out subjects as well as within subjects [[6]](#ref-6), ConvConcatNet on "unseen stimuli and evoked EEG from unseen subjects" [[2]](#ref-2), ADT on a dataset kept for evaluation only [[8]](#ref-8).

**State of the art:** – No later result on this split; HFFN-ID (2026) [later] reports no held-out-subject score [[4]](#ref-4).

DMF2Mel separates held-out stories (70 training subjects) from 15 held-out subjects (Sec. 5.1), which SSM2Mel did not. Two problems leave the state-of-the-art conclusion unsupported. ConvConcatNet and CAT-WaveNet are described in Sec. 2 but not compared, although they were the two best entries of the 2024 challenge at 0.0420 and 0.0413 [[2]](#ref-2) [[3]](#ref-3). The baselines are said to be re-implemented (Table 1 caption), yet the VLAAI and HappyQuokka mel values (0.05, 0.052) and the HappyQuokka and SSM2Mel envelope values (0.185, 0.208) equal SSM2Mel's Tables I and II, which used an 80/10/10 split [[5]](#ref-5); which rows were rerun on the 70/15 split is unclear. No seeds, validation rule or checkpoint choice are reported (Sec. 5.2), and the released script scores its test folder alongside validation every 10 epochs and saves a checkpoint every 10 epochs, with no rule for choosing one on validation data (train.py). Standard: the test design matches the field, the comparison does not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Flemish stories (SparrKULee) | Listening to continuous speech | – | standard |
| M02 Training-only supervision | Stimulus mel; Pearson, L1 and InfoNCE loss | Stimulus acoustic feature as target; correlation loss | – | standard |
| M03 Training and adaptation | One-hot subject ID through ESM, as in HappyQuokka and SSM2Mel | One model without identity input; one-hot conditioning in HappyQuokka | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | Scalp EEG, 64 Hz, Wiener filtering, common average | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | Dual-branch convolution and attention fusion, KAN-based fusion, convMamba | Convolutional network; of 13 prior (6) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram and envelope (no vocoder) | Envelope or mel spectrogram | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio mel | Stimulus audio | – | standard |
| M12 Evaluation | Held-out stories (70 seen subjects) and 15 held-out subjects; baselines said to be rerun | A result on subjects absent from training; of 13 prior (7) | – | standard |
| M13 Device and cost | Linear complexity claimed, no runtime reported | Offline, no runtime | – | not reported |

## Where the claims outrun the evidence

- "Minute-level continuous imagined speech" (Abstract): the SparrKULee participants listen to Flemish stories (Sec. 5.1).
- The 48% and 35% gains (Abstract) are over VLAAI, the weakest row of Table 1, and the abstract does not name it.
- Sec. 6.1 calls DMF2Mel's held-out-subject margins (0.0125, 0.01, 0.007) the baselines' "respective scores".
- Fig. 3 is captioned "subjects 1–85" for held-out stories, which contain only the 70 training subjects (Sec. 5.1).
- Tables 2 to 4 do not state which split they report; their 0.074 matches held-out stories only (Table 1).

## What the field needs next

- M12: ConvConcatNet and cross-attention WaveNet rerun on the held-out-story and held-out-subject split, with seeds and a validation-selected checkpoint [[2]](#ref-2).
- M06: each fusion module replaced by a plain convolution or attention block at matched parameter count, with runtime, against SSM2Mel [[5]](#ref-5).
- M12: one shared protocol for DMF2Mel, SSM2Mel and HFFN-ID, with every baseline rerun on it [[4]](#ref-4).

## Questions for the authors

- Which Table 1 rows were rerun on the 70/15 split, and which were taken from SSM2Mel's tables?
- Which checkpoint produced Table 1, and was it chosen on validation or test data?
- Why were ConvConcatNet and CAT-WaveNet not rerun?
- Which subject ID does ESM receive for the 15 held-out subjects (Sec. 5.1)?
- Which split do Tables 2 to 4 report?

## Appendix: literature search

Window: prior = first public before 2025-01; [concurrent] 2025-01 to 2026-01; [later] after 2026-01, by month (target first public 10 Jul 2025, arXiv:2507.07526v1; numbers identical in v3). One population for M06 and M12, dated against this target. Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening; linear backward decoders, TRF and CCA, match/mismatch and attention classifiers without a regressed output, intracranial, MEG-only and fMRI recordings, imagery and production tasks, text output, datasets, reviews and neurophysiology studies are excluded; versions merged by title; the target's reference list screened by the same rule. Records screened: 323; included 38 records, 23 unique studies besides the target: prior 13, [concurrent] 4 (SSM2Mel among them), [later] 6; unclassified 0.

- M06, eeg-acoustic-feature-regression-backbone. Inclusion rule: the population above; design compared: backbone family. Slot-filled: 7,345 unique studies; keyword matches 116 unique studies. Prior (of 13): convolutional 6, fully connected 1, LSTM 1, transformer 2 (HappyQuokka, ADT), WaveNet 2, convolution with S4 layers 1; convolution combined with attention 4 (ADT, cross-attention WaveNet, ConvConcatNet, HappyQuokka); selective state-space layer 0 (SSM2Mel is [concurrent]). Known-item recall 1.0. Deciding priors read: [[8]](#ref-8), [[3]](#ref-3), [[2]](#ref-2). No later result on the target's split; HFFN-ID [[4]](#ref-4) Table 2 reports its own 80/10/10 split.
- M12, eeg-acoustic-feature-regression-test-condition. Inclusion rule: the population above; design compared: a result on subjects absent from training. Slot-filled: 6,960 unique studies; keyword matches 116 unique studies. Prior (of 13): unseen-subject result 7 (VLAAI, HappyQuokka, Sea-Wave, ConvConcatNet, cross-attention WaveNet, FESDE, ADT); none found 4; unclassified 2 (no source text). DMF2Mel meets the design. No later result on the target's split; HFFN-ID [[4]](#ref-4) reports none on held-out subjects.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). First public as arXiv:2507.07526v1 (10 Jul 2025); ACM Multimedia 2025. [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
2. <a id="ref-2"></a>Xu, X., Wang, B., Yan, Y., Zhu, H., Zhang, Z., Wu, X., et al. “ConvConcatNet: A Deep Convolutional Neural Network to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 113-114. doi:[10.1109/ICASSPW62465.2024.10626859](https://doi.org/10.1109/ICASSPW62465.2024.10626859). arXiv:[2401.04965](https://arxiv.org/abs/2401.04965). Prior; first place in Task 2 of the ICASSP 2024 Auditory EEG Challenge; numbers from arXiv:2401.04965v1.
3. <a id="ref-3"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). Prior; first public as the ICASSP 2024 workshop challenge paper (doi:10.1109/ICASSPW62465.2024.10627006, April 2024); numbers from the Interspeech version. [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md) [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md)
4. <a id="ref-4"></a>Huang, C., Liu, Z., Peng, Y., Kong, W. “HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction.” *International Joint Conference on Artificial Intelligence (IJCAI)*, 2026, 3612-3620. doi:[10.24963/ijcai.2026/402](https://doi.org/10.24963/ijcai.2026/402). [later] [wiki: ijcai-2026-402-hffnid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcai-2026-402-hffnid/article.md)
5. <a id="ref-5"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888785](https://doi.org/10.1109/ICASSP49660.2025.10888785). arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Same group; arXiv v1 3 Jan 2025. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
6. <a id="ref-6"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; numbers from arXiv:2305.06806v1.
7. <a id="ref-7"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
8. <a id="ref-8"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Prior. [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)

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

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
