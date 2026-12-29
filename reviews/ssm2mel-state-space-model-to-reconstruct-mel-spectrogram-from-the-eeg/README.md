# SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG

Cunhang Fan, Sheng Zhang, Jingjing Zhang, Zexu Pan, Zhao Lv. ICASSP 2025 (first public January 2025). DOI: [10.1109/ICASSP49660.2025.10888785](https://doi.org/10.1109/ICASSP49660.2025.10888785); arXiv: [2501.10402](https://arxiv.org/abs/2501.10402)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to Flemish stories (SparrKULee) | Listening to continuous speech |  | ● Standard (Challenge dataset, 85 listeners.) |
| M02 Teacher signal | Stimulus mel spectrogram; negative Pearson plus L1 loss | Stimulus acoustic feature as target |  | ● Standard (Challenge Task 2 target; L1 weight not reported.) |
| M03 Train / calibrate | One-hot subject ID through ESM | One model without identity input, scored on new subjects |  | ● Standard (Seen-listener conditioning precedes it (HappyQuokka); unseen IDs not handled.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Framed as imagined speech; data are listening.) |
| M05 Sensing | Scalp EEG, 64 Hz, Wiener filtering, common average | Research-grade scalp EEG |  | ● Standard (Channel count and montage not reported.) |
| M06 Decoding | Mamba and attention hybrid, S4 U-Net, external attention | Convolutional network; of 12 prior | 6 of 12 | ● Standard (No earlier selective state-space layer; all-Mamba 0.051 in Table IV.) |
| M07 Runtime aids | None | None |  | – Not applicable (Acoustic regression, no language model.) |
| M08 Output | Mel spectrogram (no vocoder) | Envelope or mel spectrogram |  | ● Standard (No intelligibility measure.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus audio mel | Stimulus audio |  | ● Standard (Mel settings not reported.) |
| M12 Evaluation | Own 80/10/10 split, unit unstated; baselines of unstated origin | A result on subjects absent from training; of 12 prior | 6 of 12 | ▼ Behind (No unseen-subject score; seen-subject testing alone.) |
| M13 Hardware & limits | Efficiency claimed, no runtime reported | Offline, no runtime |  | ✕ Not reported (HFFN-ID later reports 44149.62 s running time and 6.88M parameters [@huang2026hffnid].) |

</details>

## Verdict

The headline, 0.069 Pearson r for mel reconstruction on SparrKULee (Table I) [[1]](#ref-1), had no shared measure at release: the 0.063 it beats equals the mean of ConvConcatNet's four 130-model fold ensembles on unseen subjects and stories [[2]](#ref-2)<!--calc-->, while SSM2Mel reports no unseen-subject score; the same group's later rerun gives 0.066 on held-out stories and 0.041 on held-out subjects, under DMF2Mel's 0.074 and 0.048 [[3]](#ref-3) [concurrent], and HFFN-ID [later] reports 0.0723 against a 0.0692 rerun [[4]](#ref-4). The Mamba backbone (M06) is new to this task but standard: all-Mamba scores 0.051 against 0.057 for all-attention and 0.069 for the hybrid (Table IV). Subject-ID conditioning (M03) is standard, after HappyQuokka [[5]](#ref-5). Evaluation (M12) is behind: 6 of 12 earlier decoders report subjects absent from training (Appendix), SSM2Mel none. The state-of-the-art claim (Sec. I) is not established, and "imagined speech" (Abstract) labels EEG recorded while listening.

## Against the field, component by component

### M12 Evaluation: no unseen-subject result, baselines of unstated origin

**Usual approach:** 6 of 12 earlier neural decoders of the envelope or mel spectrogram from listeners' EEG report subjects absent from training (Appendix), ConvConcatNet on "unseen stimuli and evoked EEG from unseen subjects" [[2]](#ref-2), HappyQuokka within and across subjects [[5]](#ref-5).

**State of the art:** DMF2Mel (2025) [concurrent] reports 0.074 on held-out stories and 0.048 on held-out subjects, against 0.066 and 0.041 for its rerun of SSM2Mel [[3]](#ref-3).

Table I's VLAAI and ConvConcatNet rows (0.050, 0.058, 0.063) match ConvConcatNet's four-fold unseen-subject means to three decimals<!--calc-->; the paper does not say whether they were rerun, and HappyQuokka's 0.052 has no counterpart in its source, which reports envelopes only [[5]](#ref-5). The split is "training (80%), validation (10%), and testing (10%)" with no unit (Sec. III-A); that test subjects were seen in training is inferred from the one-hot ID input (Sec. II-B) and from the group's rerun on held-out stories of training subjects [[3]](#ref-3). The 38% gain and the lead over the ensemble thus rest on unmatched conditions; the authors only say the lead "may be attributed" to the design (Sec. III-C). Seen-subject testing was itself accepted [[5]](#ref-5); the deficit is the missing unseen-subject score. Behind on the best comparable work: 6 earlier decoders report one, ConvConcatNet read in full.

### M06 Processing: Mamba and attention backbone with an S4 U-Net

**Usual approach:** 6 of 12 earlier decoders are convolutional, VLAAI [[6]](#ref-6) and ConvConcatNet [[2]](#ref-2) among them; none uses a selective state-space layer (Appendix).

**State of the art:** DMF2Mel (2025) [concurrent], same group, keeps a Mamba block: 0.074 on held-out stories against 0.066 for SSM2Mel [[3]](#ref-3); HFFN-ID (2026) [later] reaches 0.0723 against 0.0692 [[4]](#ref-4).

The S4 U-Net used "for the first time" (Sec. I) is a narrow claim: FESDE encoded listened-speech EEG with S4 layers seven months earlier [[7]](#ref-7) (Appendix)<!--calc-->. Mamba is the new part, and Table IV does not credit it: all-Mamba is barely above the table's VLAAI row, results the authors call "preliminary" (Sec. III-D). Efficiency is claimed but not measured; HFFN-ID later reported a running time of 44149.62 s and 6.88M parameters for SSM2Mel [[4]](#ref-4). Standard.

### M03 Training: subject-identity conditioning

**Usual approach:** VLAAI [[6]](#ref-6) and ConvConcatNet [[2]](#ref-2) use no identity input; HappyQuokka already fed "a one-hot encoding of a subject’s identity" [[5]](#ref-5), which the paper credits (Sec. II-B).

**State of the art:** DMF2Mel (2025) [concurrent] keeps ESM: 0.074 on held-out stories, 0.048 on held-out subjects [[3]](#ref-3).

Removing ESM costs 0.006 (Table III)<!--calc-->, measured where each test subject has a trained ID; how an unseen ID is handled is not stated (Sec. II-B). Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to Flemish stories (SparrKULee) | Listening to continuous speech | – | standard |
| M02 Training-only supervision | Stimulus mel spectrogram; negative Pearson plus L1 loss | Stimulus acoustic feature as target | – | standard |
| M03 Training and adaptation | One-hot subject ID through ESM | One model without identity input, scored on new subjects | DMF2Mel with ESM 0.074 held-out stories, 0.048 held-out subjects, 2025 [[3]](#ref-3) | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | Scalp EEG, 64 Hz, Wiener filtering, common average | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | Mamba and attention hybrid, S4 U-Net, external attention | Convolutional network; of 12 prior (6) | DMF2Mel 0.074 held-out stories, 0.048 held-out subjects, 2025 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram (no vocoder) | Envelope or mel spectrogram | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio mel | Stimulus audio | – | standard |
| M12 Evaluation | Own 80/10/10 split, unit unstated; baselines of unstated origin | A result on subjects absent from training; of 12 prior (6) | DMF2Mel 0.074 held-out stories, 0.048 held-out subjects, against 0.066 and 0.041 for SSM2Mel, 2025 [[3]](#ref-3) | behind |
| M13 Device and cost | Efficiency claimed, no runtime reported | Offline, no runtime | – | not reported |

## Where the claims outrun the evidence

- "Imagined speech" (Abstract, §II-B): SparrKULee records people listening to stories (§III-A); the index terms also expand EEG as "Electrocorticography".
- The text gives 0.068 (§III-C); Table I gives 0.069.
- "State-of-the-art performance on public datasets" (§IV) rests on one dataset and baselines of unstated protocol (Table I).
- ConvConcatNet's authors asked whether mel decoding exceeds what the mel shares with the envelope [[2]](#ref-2); SSM2Mel has no such control (§III-C).

## What the field needs next

- M12: held-out-story and held-out-subject scores over seeds, every baseline rerun on one split [[3]](#ref-3).
- M03: subject conditioning with a fallback for new listeners, tested against a subject-independent model [[2]](#ref-2).
- M06: Mamba blocks swapped for attention or convolution at matched parameter count, with runtime [[4]](#ref-4).

## Questions for the authors

- What is the unit of the 80/10/10 split, and do test subjects appear in training?
- Were the Table I baselines rerun on your split, and where does HappyQuokka's mel score come from?
- How does ESM treat a subject ID absent from training?
- What α weights the L1 loss, which checkpoint is reported, and which mel settings define the target?

## Appendix: literature search

Window: prior = first public before 2024-07; [concurrent] 2024-07 to 2025-07; [later] after 2025-07, by month (target first public 3 Jan 2025, arXiv:2501.10402v1; DMF2Mel v1 10 Jul 2025). One population for M06 and M12. Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening; linear backward decoders, TRF and CCA, match/mismatch and attention classifiers without a regressed output, intracranial, MEG-only and fMRI recordings, imagery and production tasks, text output, datasets, reviews and neurophysiology studies are excluded; versions merged by title; the target's reference list and works cited by included studies screened by the same rule, also without source text in the collection. Records screened: 323 (136 from keyword matches on title and index text, 187 added from the envelope-decoder topic table, the SparrKULee screen and reference lists); excluded 285; included 38 records, 23 unique studies besides the target: prior 12, [concurrent] 4, [later] 7; unclassified 0. Prior studies: de Taillez et al. 2017, Thornton et al. 2022 and Sea-Wave 2023 (no source text in the collection), Ciccarelli et al. 2019, Krishna et al. 2019, Zhang et al. 2020, Keshavarzi et al. 2022, VLAAI 2022 [[6]](#ref-6), HappyQuokka 2023 [[5]](#ref-5) and ConvConcatNet 2024 [[2]](#ref-2) (both read from arXiv v1), cross-attention WaveNet 2024 [[8]](#ref-8), FESDE 2024 [[7]](#ref-7).

- M06, eeg-acoustic-feature-regression-backbone. Inclusion rule: the population above; design compared: backbone family. Slot-filled: 7,345 unique studies; keyword matches 116 unique studies. Prior (of 12): convolutional 6, fully connected 1, LSTM 1, transformer 1, WaveNet 2, convolution with S4 layers 1 (FESDE); selective state-space layer 0 (confirmed). Source-text search for Mamba, selective state space, state-space model, S4, S6 and SSM over the collection's EEG and MEG papers: 264 matches; among prior population members only FESDE (S4 layers) and Ciccarelli 2019 (state-space smoothing of decisions, not a layer); 0 matches in the HappyQuokka and ConvConcatNet texts. Known-item recall 1.0 (4 of 4 state-space EEG decoders). Deciding priors read: [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8). State of the art [[3]](#ref-3), Table 1; [[4]](#ref-4), Table 2.
- M12, eeg-acoustic-feature-regression-test-condition. Inclusion rule: the population above; design compared: a result on subjects absent from training. Slot-filled: 6,960 unique studies; keyword matches 116 unique studies. Prior (of 12): unseen-subject result 6 (confirmed: VLAAI, HappyQuokka, Sea-Wave as reported by DMF2Mel, ConvConcatNet, cross-attention WaveNet, FESDE); none found 4 (Ciccarelli, Krishna, Zhang, Keshavarzi); unclassified 2 (de Taillez, Thornton). Behind: 6 comparable earlier works meet the condition; best comparable work [[2]](#ref-2), read in full; its Table 2 four-fold means are 0.0505, 0.05795 and 0.0632<!--calc-->. DMF2Mel's held-out subjects (15 subjects, training stimuli) differ from the 2024 challenge test (20 subjects, new stimuli), where ConvConcatNet scored 0.0420 [[2]](#ref-2); the two are not compared. State of the art [[3]](#ref-3), Table 1; its score weights held-out stories 2/3 and held-out subjects 1/3 (Eq. 19).
- M03: the subject-identity precedent is HappyQuokka's one-hot subject embedding [[5]](#ref-5), credited by the target (Sec. II-B).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888785](https://doi.org/10.1109/ICASSP49660.2025.10888785). arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). First public as arXiv:2501.10402v1 (3 Jan 2025); ICASSP 2025. [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
2. <a id="ref-2"></a>Xu, X., Wang, B., Yan, Y., Zhu, H., Zhang, Z., Wu, X., et al. “ConvConcatNet: A Deep Convolutional Neural Network to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech, and Signal Processing Workshops (ICASSPW)*, 2024, 113-114. doi:[10.1109/ICASSPW62465.2024.10626859](https://doi.org/10.1109/ICASSPW62465.2024.10626859). arXiv:[2401.04965](https://arxiv.org/abs/2401.04965). Prior; first place in Task 2 of the ICASSP 2024 Auditory EEG Challenge; numbers from arXiv:2401.04965v1.
3. <a id="ref-3"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, M., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). Same group; re-implements SSM2Mel; arXiv v1 10 Jul 2025. [concurrent] [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
4. <a id="ref-4"></a>Huang, C., Liu, Z., Peng, Y., Kong, W. “HFFN-ID: A Hierarchical Feature Fusion Network with Bi-Phase Subject ID Modulation for EEG Mel-Spectrogram Reconstruction.” *International Joint Conference on Artificial Intelligence (IJCAI)*, 2026, 3612-3620. doi:[10.24963/ijcai.2026/402](https://doi.org/10.24963/ijcai.2026/402). [later] [wiki: ijcai-2026-402-hffnid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcai-2026-402-hffnid/article.md)
5. <a id="ref-5"></a>Piao, Z., Kim, M., Yoon, H., Kang, H. “HappyQuokka System for ICASSP 2023 Auditory EEG Challenge.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-2. doi:[10.1109/ICASSP49357.2023.10095477](https://doi.org/10.1109/ICASSP49357.2023.10095477). arXiv:[2305.06806](https://arxiv.org/abs/2305.06806). Prior; numbers from arXiv:2305.06806v1.
6. <a id="ref-6"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
7. <a id="ref-7"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Prior; FESDE. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
8. <a id="ref-8"></a>Li, H., Fang, Y., Zhang, X., Chen, F., Gao, G. “Cross-Attention-Guided WaveNet for EEG-to-MEL Spectrogram Reconstruction.” *Interspeech*, 2024, 2620-2624. doi:[10.21437/Interspeech.2024-1662](https://doi.org/10.21437/Interspeech.2024-1662). Prior; first public as the ICASSP 2024 workshop challenge paper (doi:10.1109/ICASSPW62465.2024.10627006, April 2024); numbers from the Interspeech version. [wiki: isca-li24ga_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga_interspeech/article.md) [wiki: isca-li24ga-eeg2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li24ga-eeg2mel/article.md)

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
