# Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data

Motoshige Sato, Kenichi Tomeoka, Ilya Horiguchi, Kai Arulkumaran, Ryota Kanai, Shuntaro Sasai. arXiv preprint, 2024. [arXiv:2407.07595](https://arxiv.org/abs/2407.07595)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read-aloud dialogue, fiction and text games | Read or cued speech |  | ● Standard (Natural-pace reading without pace cues (Section 3.1.2).) |
| M02 Teacher signal | CLIP alignment to frozen wav2vec 2.0 latents | Contrastive alignment to speech features |  | ● Standard (The contrastive design of Défossez et al., applied to production [@defossez2023].) |
| M03 Train / calibrate | 175 h, one participant; EOG or EMG mixed in | Training amount stated, not analysed | 21 of 27 | ▼ Behind (Scaling curve from one participant, one test set, no seeds; 3 earlier decoders repeat a within-participant training-amount analysis in 3 to 25 participants (Appendix).) |
| M04 Use-time act | Overt speech, offline | Overt or perceived speech |  | ● Standard (The participant reads aloud during recording and test.) |
| M05 Sensing | 128-channel left-hemisphere EEG, EOG, lip EMG | Scalp EEG or MEG |  | ● Standard (Eight 16-electrode sheets (Section 3.1.2).) |
| M06 Decoding | HTNet and Conformer encoder; diffusion vocoder | Convolutional or transformer encoder |  | ● Standard (Three frozen audio targets compared (Table 2).) |
| M07 Runtime aids | No language model | No language model |  | ● Standard (Ranking among 512 paired audio segments.) |
| M08 Output | Segment identity; vocoded waveform | Segment retrieval |  | ● Standard (MCD 4.68 dB; content not discernible (Section 4.3).) |
| M09 Confirmation | Offline study | Offline study |  | – Not applicable (No presentation to a user.) |
| M10 Correction | Offline study | Offline study |  | – Not applicable (No correction step.) |
| M11 Eval reference | Chronological split; 85% test word types seen | Held-out segments of seen vocabulary |  | ● Standard (Open-vocabulary in name; most test words occur in training (Table 1).) |
| M12 Evaluation | EOG or EMG fed to the EEG-trained encoder | No muscle control stated | 11 of 20 | ● Standard (Feeding the reference into the EEG decoder is new in the setting (Appendix); separate EMG-only classifiers existed; one participant, lip EMG only.) |
| M13 Hardware & limits | One healthy seated participant | Healthy participants |  | ● Standard (Transfer to others and to patients untested (Section 5).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training (M03: 175 h of read-aloud EEG from one participant, with EOG or lip EMG mixed into training EEG) and evaluation (M12: EOG or EMG fed into the EEG-trained encoder). M03 is behind: the scaling curve has one participant, one test set and no seeds, while 3 earlier decoders repeat a within-participant training-amount analysis in 3 to 25 participants (Appendix). M12 is standard: no earlier articulated-speech EEG or MEG decoder feeds the reference into the EEG decoder (Appendix), but separate EMG-only classifiers precede it [[2]](#ref-2) [[3]](#ref-3); here it covers one participant and lip muscles only. The headline 76.0% top-10 comes from the unaugmented encoder, which decodes 28.8% top-10 from EOG fed in alone (Table 2; Table 4). The 2.9-h comparison with listening decoders is internally inconsistent (Table 5; Section 6).

## Against the field, component by component

### M03 Training: 175 h from one participant, with artifact mixing

**Usual approach:** Of 27 earlier non-invasive speech or language decoders found by the term search, 21 state their training amount without analysing it (Appendix). Three vary it within participants, in several of them: Dash et al. [[4]](#ref-4) used 5 to 70 trials per phrase in 4 subjects (MEG, articulation), with saturation "after 40 trials" (Fig. 3); Tang et al. [[5]](#ref-5) added fMRI sessions in 3 subjects, with a plateau after 7.5 h (Extended Data Fig. 7); Yi et al. [[6]](#ref-6) used 50 to 950 trials per stimulus in 25 participants. Three vary the number of training subjects, as Défossez et al. [[7]](#ref-7) (MEG) and Accou et al. [[8]](#ref-8) do.

**State of the art:** Inoue et al. (2026) [[9]](#ref-9) [later], same group, show accuracy rising with 282.4 h pooled across participants and devices, including this paper's recordings (Section 2.2.4); 56.6% on a 64-word closed set of mouthed words, chance 1.56% (inference).

Here the curve rests on one participant, a "common test set" (Section 4.2) and a "best linear fit" (Fig. 3); the SD runs over 16 test batches, not seeds (Section 3.3). The subset rule is unstated (inference). The authors' Appendix E ties accuracy to test-word overlap, which grows with duration (Fig. 7). Mixing costs 3.7 to 7.0 points of EEG top-10, 4.9% to 9.2% relative (Table 4) (inference); top-1 after mixing is not reported. Verdict: behind; the best comparable work, Dash et al., repeats its curve in 4 subjects. The mixing is new among the 2 earlier non-invasive decoders (Appendix) but shown once: standard.

### M12 Evaluation: the muscle reference fed to the EEG encoder

**Usual approach:** Of 20 earlier articulated-speech decoders from EEG or MEG, 11 state no muscle control, 5 only remove artifacts, 3 decode before articulation, and 1 trains a separate EMG-only decoder (Appendix): Li et al. [[2]](#ref-2), 38.85% CER from EEG and 10.52% from sEMG on mouthed sentences (Table 3). In imagined speech, Bhadra et al. [[3]](#ref-3) computed CV accuracy "considering exclusively data recorded from the two EMG electrodes" (Methods).

**State of the art:** Inoue et al. (2026) [[9]](#ref-9) [later], same group: around-ear EEG orthogonalized against facial EMG decodes 64 mouthed words at 24.5% (EMG alone 26.9%; chance 1.56%, inference; 11 participants pooled, Fig. 5); the facial electrodes "did not capture all possible muscle activity near the ear" (Section 4.6). See also the group's [concurrent] [[10]](#ref-10).

All models get EEG after an adaptive filter removes what EOG and lip EMG predict (Section 3.1.3). Without mixing, EOG or EMG fed in alone still reaches 13.8% to 28.8% top-10 against 1.95% chance (Table 4; Section 4.1): the encoder responds to eye and lip signals; whether its EEG accuracy relies on residual artifact is untested, and EOG also tracks reading gaze (inference). After mixing, reference inputs fall to 2.69% to 7.04% while EEG keeps 69.0% to 72.3% (Table 4). The authors concede "the influence of EMG artifacts cannot be completely denied" (Section 4.4); jaw, tongue and neck have no reference (Section 3.1.2). Verdict: standard; new in the setting, one participant.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud dialogue, fiction and text games | Read or cued speech | – | standard |
| M02 Training-only supervision | CLIP alignment to frozen wav2vec 2.0 latents | Contrastive alignment to speech features | – | standard |
| M03 Training and adaptation | 175 h, one participant; EOG or EMG mixed in | Training amount stated, not analysed (confirmed 21) | 282.4 h pooled, incl. this paper's data; 56.6% on 64 mouthed words [[9]](#ref-9) | behind |
| M04 Use-time action | Overt speech, offline | Overt or perceived speech | – | standard |
| M05 Sensors | 128-channel left-hemisphere EEG, EOG, lip EMG | Scalp EEG or MEG | – | standard |
| M06 Processing and decoding | HTNet and Conformer encoder; diffusion vocoder | Convolutional or transformer encoder | – | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | Segment identity; vocoded waveform | Segment retrieval | – | standard |
| M09 Confirmation | Offline study | Offline study | – | not applicable |
| M10 Correction | Offline study | Offline study | – | not applicable |
| M11 Reference construction | Chronological split; 85% test word types seen | Held-out segments of seen vocabulary | – | standard |
| M12 Evaluation | EOG or EMG fed to the EEG-trained encoder | No muscle control stated (confirmed 11) | 24.5% after EMG orthogonalization, 64 words, 11 participants [[9]](#ref-9) | standard |
| M13 Device and cost | One healthy seated participant | Healthy participants | – | standard |

## Where the claims outrun the evidence

- "while mitigating the effects of myopotential artifacts" (Abstract): the filter applies to all models, but the 76% top-10 model is not the one the mixing test validates (Table 2; Table 4) (inference).
- "a scaling law between performance and data" (Section 6): one participant, one test set, no seeds (Fig. 3; Section 3.3).
- Against listening decoders (Section 6), the 76.0% rests on 85% test-word overlap (Table 1); the authors grant speaking "may be harder than that of listening".
- At 2.9 h, Section 6 gives 10.5% and 1.40% without naming the metric; Table 5 gives top-10 23.9% and 3.64%, swaps the dataset labels of Table 1, and lists 1.01 h and 2.20 h where Table 1 has 6.7 h and 19.2 h.
- The MCD of 4.68 dB is called "comparable" to invasive decoding, though the authors say "a direct comparison is not feasible" (Section 4.3).

## What the field needs next

- M03: scaling curves over participants and seeds, with test-word overlap held fixed.
- M12: reference tests with jaw, tongue and neck EMG on several participants; headline results from the augmented model.

## Questions for the authors

- How were the training subsets drawn, and which metric does Section 6 report at 2.9 h?
- What top-1 do the augmented models reach?
- How is EMG fed to the 128-channel encoder (Appendix D)?

## Appendix: literature search

- Setting: speech or language decoders from non-invasive brain recordings (EEG, MEG, fMRI, fNIRS), any task, because the paper benchmarks itself against listening decoders. M12 is restricted to articulation because the reference-only test presumes overt muscle activity; imagined-speech EMG checks count as precedents. Target first public 2024-07; prior before 2024-01, [concurrent] 2024-01 to 2025-01, [later] after 2025-01. Versions of one study count once. Same group: none earlier; [concurrent] [[10]](#ref-10); [later] [[9]](#ref-9), Inoue et al. 2025 (Interspeech) and Sato et al. 2026 (1000-hour EEG-EMG-audio dataset). Target reference list: [[7]](#ref-7) is the comparison; [[5]](#ref-5) and [[8]](#ref-8) are not cited.
- M03 noninvasive-language-decoder-training-data-scale. Inclusion rule: non-invasive speech or language decoders (production, perception, reading, attention to speech) whose text states the training amount; design: analysis of decoding against training amount. Slot-filled 1,526 unique studies (M03, field-wide); term search 131 unique studies: 27 prior included, 54 prior excluded (non-speech decoders 30, reviews 11, no decoder 10, non-neural signals 2, animal 1), [concurrent] 11, [later] 38, target 1; 0 unclassified. Prior (confirmed design counts, n = 27): amount stated without analysis 21, within-participant analysis repeated in more than one participant 3, number of training subjects varied 3. Usual design: amount stated only, 21 of 27. Read: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) [later], target.
- M03 neural-signal-training-augmentation (published topic, extended). Inclusion rule: decoders that perturb or remix real training recordings, including injected artifact or reference signals. Slot-filled 1,526 unique studies; term search 45 unique studies, intracranial included: 2 prior non-invasive decoders included, 2 prior excluded (no decoder), [concurrent] 5, [later] 35, target 1. Usual design at the target's time: generic perturbation (noise or overlapping windows), 2 of 2; artifact-signal mixing 0 of 2. Studies pairing augmentation with EMG, EOG or artifact terms: 21; none before the target mixes recorded artifact signals. No state of the art is set: the later instance found uses imagined-digit MEG. Known-item recall 1.0.
- M12 articulated-speech-noninvasive-muscle-artifact-control. Inclusion rule: decoders of speech content or activity from scalp EEG or MEG recorded during overt, read-aloud or mouthed speech, where that condition is decoded; design: the muscle-contamination control. Slot-filled 6,960 unique studies (M12, field-wide); term search 407 unique studies: 20 prior included, 147 prior excluded (no decoder of the articulated condition 70, imagined or inner speech only 29, reviews 25, perception decoded 13, intracranial 5, datasets 3, speaker identification 1, attempted without articulation 1), [concurrent] 52, [later] 187, target 1; 0 unclassified. Prior (confirmed design counts, n = 20): none stated 11, artifact removal only 5, window before articulation 3, separate EMG-only decoder 1, reference fed to the EEG decoder 0. Usual design: none stated, 11 of 20. Read: [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9) [later], target.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2407.07595](https://doi.org/10.48550/arXiv.2407.07595). arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). Target; arXiv v1. [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
2. <a id="ref-2"></a>Li, H., Wang, M., Gao, H., Zhao, S., Li, G., Wang, Y. “Hybrid Silent Speech Interface Through Fusion of Electroencephalography and Electromyography.” *Proc. Interspeech 2023*, 2023, 1184-1188. doi:[10.21437/Interspeech.2023-805](https://doi.org/10.21437/Interspeech.2023-805). Prior; deciding prior for M12. [wiki: isca-li23l-eegemgssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23l-eegemgssi/article.md) [wiki: isca-li23l_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23l_interspeech/article.md)
3. <a id="ref-3"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). Prior (bioRxiv 10.1101/2023.09.11.557181, 2023-09); deciding prior for M12. [wiki: doi-10.1038-s42003-025-07464-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07464-7/article.md) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)
4. <a id="ref-4"></a>Dash, D., Ferrari, P., Malik, S., Montillo, A., Maldjian, J. A., Wang, J. “Determining the Optimal Number of MEG Trials: A Machine Learning and Speech Decoding Perspective.” *Brain Informatics (BI 2018), Lecture Notes in Computer Science*, 2018, 163-172. doi:[10.1007/978-3-030-05587-5_16](https://doi.org/10.1007/978-3-030-05587-5_16). Prior; best comparable work for M03. [wiki: pmc-6876632-megtrials](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6876632-megtrials/article.md)
5. <a id="ref-5"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; deciding prior for M03. Preprint bioRxiv 10.1101/2022.09.29.509744. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
6. <a id="ref-6"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; deciding prior for M03. [wiki: pmc-5474698-vowelst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-vowelst/article.md)
7. <a id="ref-7"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
8. <a id="ref-8"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13, 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)
9. <a id="ref-9"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). Later; same group; state of the art for M03 and M12. [later] [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
10. <a id="ref-10"></a>Sato, M., Kabe, Y., Nobe, S., Yoshida, A., Inoue, M., Shimizu, M., et al. “Delineating neural contributions to electroencephalogram-based speech decoding.” *bioRxiv preprint*, 2024. doi:[10.1101/2024.05.09.591996](https://doi.org/10.1101/2024.05.09.591996). Concurrent; same group. [concurrent] [wiki: doi-10.1101-2024.05.09.591996](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.05.09.591996/article.md)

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
- [`components/M03/neural-signal-training-augmentation.csv`](../../components/M03/neural-signal-training-augmentation.csv): M03 topic "neural-signal-training-augmentation", every candidate paper with its decision (1526 slot-filled, 45 pattern match, usual design in 12, 2 read in full)
- [`components/M03/noninvasive-language-decoder-training-data-scale.csv`](../../components/M03/noninvasive-language-decoder-training-data-scale.csv): M03 topic "noninvasive-language-decoder-training-data-scale", every candidate paper with its decision (1526 slot-filled, 131 pattern match, usual design in 21, 7 read in full)
- [`components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv`](../../components/M12/articulated-speech-noninvasive-muscle-artifact-control.csv): M12 topic "articulated-speech-noninvasive-muscle-artifact-control", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 11, 4 read in full)


## More reviews in Surface EMG

- [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/) (2024). Standard throughout: the LLM merge of ten seeded EMG decoders (M07) follows acoustic N-best LLM correction; crossCon and LibriSpeech gains are validation-only. Headline 12.2% is a selected ensemble.
- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (M03, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
