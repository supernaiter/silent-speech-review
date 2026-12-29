# BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics

Hui Zheng, Hai-Teng Wang, Yi-Tao Jing, Pei-Yang Lin, Han-Qing Zhao, Wei Chen, Peng-Hu Wei, Yong-Zhi Shan, Guo-Guang Zhao, Yun-Zhe Liu. arXiv preprint, 2025. [arXiv:2505.20480](https://arxiv.org/abs/2505.20480)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt word reading (sEEG); word reading by one participant with ALS (epidural ECoG); movie listening | Cued word reading trials |  | ● Standard (Public sEEG datasets plus one new ECoG participant.) |
| M02 Teacher signal | Word labels; syllable sequences for CTC | Class labels |  | ● Standard (No audio or articulatory targets.) |
| M03 Train / calibrate | Per-subject self-supervised pretraining (Du-IN lineage) | Per-subject self-supervised pretraining |  | ● Standard (Du-IN lineage.) |
| M04 Use-time act | Overt reading (sEEG); ECoG task stated as both overt and attempted; listening; offline | Cued overt word reading |  | ● Standard (ECoG task wording inconsistent.) |
| M05 Sensing | Attention-based channel groups, chosen by downstream accuracy | Supervised top 10 channels on this task; label-free grouping existed in PopT |  | ● Standard (57.79% vs 58.24% supervised, both without pretraining; group-selection split not stated.) |
| M06 Decoding | Du-IN encoder; multi-codex quantizer plus partial-correlation penalty | Per-subject quantized pretraining; one codebook or four product-quantized codexes | 2 of 2 | ● Standard (Words: 66.35% vs 64.53%, under two paired standard errors; syllables: +0.8, beyond the paired spread but below single-subject seed spread.) |
| M07 Runtime aids | None (closed word set; syllable CTC without a language model) | No lexicon or language model |  | ● Standard (Closed set.) |
| M08 Output | Word label per trial; syllable sequence | Word label |  | ● Standard (Syllables scored as 1 minus syllable error rate.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word identity | Prompt identity |  | ● Standard (Cued trials.) |
| M12 Evaluation | 80/10/10 split, six seeds; baselines re-run | Per-subject 80/10/10 split, six seeds |  | ● Standard (Brain Treebank tables cover 7 of 10 subjects; PopT window changed.) |
| M13 Hardware & limits | Offline GPU training; wireless ECoG implant | Offline analysis |  | ● Standard (Decoding reported offline only.) |

</details>

## Verdict

At first public (arXiv v1, 2025) BrainStratify's 66.35% top-1 accuracy on the 61-word Du-IN sEEG task [[1]](#ref-1) was level with the best prior result, 64.53% for the same group's Du-IN-v2 under the same reported protocol (training-set top-10 channels, 80/10/10 split, six seeds) [[2]](#ref-2): 1.8 points higher, on 8 of 12 subjects, under two paired standard errors<!--calc-->; it is still the highest reported value, above the [later] NeuroSketch's 65.2% on a different split and one seed [[3]](#ref-3). The quantizer presented as new is Du-IN-v2's product quantization plus a partial-correlation term whose removal costs little (App. I); Du-IN-v2 is not cited, so the comparison with Du-IN at 62.70% [[4]](#ref-4) credits the paper with a 3.65-point gain of which 1.8 points were already published<!--calc-->. The label-free channel grouping matches supervised top-10 selection (57.79% against 58.24% without pretraining) without beating it. Both changed components are standard.

## Against the field, component by component

### M06 Decoder: multi-codex pretraining quantizer

**Usual approach:** Both prior decoders on the task (2 of 2, Appendix) pretrain a region-level encoder per subject by quantized reconstruction and then mask modelling over the codes: Du-IN with one codebook [[4]](#ref-4), Du-IN-v2 with 4 parallel codexes of 128 codes [[2]](#ref-2). BrainStratify keeps both and adds a partial-correlation penalty between sub-quantizers (Sec. 3.3).

**State of the art:** BrainStratify itself, 66.35% (2025), against 64.53% for Du-IN-v2 (2024); the [later] NeuroSketch's 65.2% uses another split [[3]](#ref-3).

Per subject, BrainStratify exceeds Du-IN-v2 on 8 of 12 subjects, by a mean of 1.8 points (paired standard error 0.9)<!--calc-->. On 49 syllables (one minus syllable error rate) the gain is 0.8 points, 75.54 against 74.72, on 10 of 12 subjects, with a paired standard error of 0.23<!--calc-->. Removing the quantizer "reduces BrainStratify-Fine to Du-IN" (App. I), a step Du-IN-v2 had taken before [[2]](#ref-2); the one new part, the partial-correlation term, causes "only minor performance drops" when removed, which the authors attribute to separate initialization of the sub-quantizer projections mimicking it (App. I). Verdict: standard: the design is the group's earlier one; the word gain is under twice its paired spread, and the syllable gain, though beyond it, is smaller than most single-subject seed standard deviations (App. K.3)<!--calc-->.

### M05 Sensors: label-free channel grouping

**Usual approach:** On this task both prior decoders rank channels by learned spatial weights on labelled training trials and keep the top 10 [[4]](#ref-4), [[2]](#ref-2); elsewhere, single-channel ranking by decoding (BrainBERT, Sec. 1) and label-free connectivity from a pretrained model (PopT [[5]](#ref-5)) preceded the target. BrainStratify clusters channels by the attention of a spatial-context model pretrained without labels, then keeps the groups that decode best (Sec. 3.2).

**State of the art:** supervised top-10 selection, 64.53% with Du-IN-v2 (2024) [[2]](#ref-2); with BrainStratify's decoder grouping gives 66.44% against 66.35%, level then and now.

Without pretraining (Table 2), grouping gives 57.79% against 58.24% for supervised selection, above PopT connectivity clustered by the authors (53.51%) and the forecasting clusterers DUET (45.14%) and CCM (29.42%). The motivation is label scarcity (Sec. 1, Fig. 1), yet grouping is tested only with all labels (Table 2), and choosing groups "based on their performance in specific downstream tasks" (Sec. 3.2) uses labels again while Table 2 marks the method unsupervised. Verdict: standard: label-free grouping existed in PopT, and here it equals the supervised default, with the label-scarce case untested.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt word reading (sEEG); word reading by one participant with ALS (epidural ECoG); movie listening | Cued word reading trials | – | standard |
| M02 Training-only supervision | Word labels; syllable sequences for CTC | Class labels | – | standard |
| M03 Training and adaptation | Per-subject self-supervised pretraining (Du-IN lineage) | Per-subject self-supervised pretraining | – | standard |
| M04 Use-time action | Overt reading (sEEG); ECoG task stated as both overt and attempted; listening; offline | Cued overt word reading | – | standard |
| M05 Sensors | Attention-based channel groups, chosen by downstream accuracy | Supervised top 10 channels on this task; label-free grouping existed in PopT | Supervised top-10, 64.53% with Du-IN-v2 (2024) [[2]](#ref-2) | standard |
| M06 Processing and decoding | Du-IN encoder; multi-codex quantizer plus partial-correlation penalty | Per-subject quantized pretraining; one codebook or four product-quantized codexes (2) | 66.35% (this paper); best prior 64.53%, Du-IN-v2 (2024) [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None (closed word set; syllable CTC without a language model) | No lexicon or language model | – | standard |
| M08 Output | Word label per trial; syllable sequence | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word identity | Prompt identity | – | standard |
| M12 Evaluation | 80/10/10 split, six seeds; baselines re-run | Per-subject 80/10/10 split, six seeds | – | standard |
| M13 Device and cost | Offline GPU training; wireless ECoG implant | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Uncited closest prior.** State-of-the-art performance "in all speech decoding tasks" (Sec. 1) is measured against Du-IN at 62.70% (Table 3), not against Du-IN-v2 at 64.53% on the same protocol, which had already introduced the multi-codex quantizer and the 49-syllable task [[2]](#ref-2).
- **Group choice.** The split used to score and combine groups is not stated (Sec. 3.2; Sec. 4.3); on the test split, the 66.44% row would include selection on scored data.
- **ECoG.** The coarse stage is not run on the ECoG data (Table 3), so the gain over Du-IN there (58.50% against 52.63%, one participant) rests on the fine stage alone; App. A says both "attempts to speak" and "speak the word aloud"; App. B.3 says "attempts to speak".
- **Brain Treebank.** The window is narrowed from PopT's 5 s to 4 s for all models (App. B.2), and per-subject tables cover 7 of the 10 subjects in Table 1<!--calc-->; no Table 4 value, including 0.95 against 0.90 sentence-onset ROC-AUC, is comparable with PopT's published results.

## What the field needs next

- **M06:** BrainStratify-Fine against Du-IN-v2 with a paired per-subject test, and the partial-correlation term ablated with shared sub-quantizer initialization.
- **M05:** grouping against supervised top-10 at reduced fractions of labelled trials, with groups chosen on the validation split.

## Questions for the authors

- Why is Du-IN-v2 neither cited nor compared?
- On which split are channel groups scored and combined?

## Appendix: literature search

- **M06 du-in-seeg-word-classifier-architecture.** Inclusion rule: decoders evaluated on the Du-IN sEEG 61-word reading task with per-subject models; design compared: how pretraining quantizes neural tokens (one codebook or several product-quantized codexes) and whether the encoder is pretrained on unlabelled recordings of the same subject; models re-run as baselines inside another paper are not separate studies; reviews and papers that only cite the dataset are excluded; versions merged by title. Counts: slot-filled 7,345 unique studies; keyword matches: 6 unique studies in study summaries and 11 further records in the main text; 17 records merged into 12 studies, plus Du-IN-v2 [[2]](#ref-2) outside the collection: 13 studies, 4 included for this target (target, 2 prior, 1 [concurrent]: MDM-Tent, arXiv 2509.24700, whose 12 per-subject means average 59.1% against 52.0% for its own Du-IN re-run<!--calc-->) and 1 [later] [[3]](#ref-3); 8 excluded (3 reviews; 5 that cite the dataset without evaluating on it or are not decoders). Window: prior before 2024-11-26, [concurrent] to 2025-11-26. Usual design among prior decoders: region-level encoder with per-subject quantized-reconstruction and mask-modelling pretraining, 2 of 2 (confirmed); one codebook in Du-IN, four product-quantized codexes in Du-IN-v2. Decoders the target cites on other tasks (Moses et al. 2021, Metzger et al. 2023, Willett et al. 2023, Fan et al. 2023, Feng et al. 2023, H2DiLR, BrainBERT, PopT, LaBraM, CBraMod, EEG-Conformer) report no 61-word result of their own and are excluded. Read in full or at the deciding passage: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3). Known-item recall: 1.0 (2 of 2).
- **M05 du-in-seeg-word-channel-selection.** Inclusion rule: same population; design compared: how the channel subset is chosen (supervised ranking on labelled trials, unsupervised grouping, or the dataset's fixed subset) and from which data; channel-selection baselines re-run inside another paper are not separate studies. Counts: slot-filled 7,329 unique studies; same keyword matches and the same 13 studies. Usual design among prior decoders on the task: top 10 channels ranked by learned spatial weights on the training set, 2 of 2 (confirmed); the [later] NeuroSketch uses the dataset's 10 channels. The count covers this task only. Label-free grouping before the target, from its own comparisons: PopT [[5]](#ref-5) (2024-06, listening data); DUET (arXiv 2412.10859, 2024-12) falls in the [concurrent] window; CCM and BrainBERT are also cited. Read: [[4]](#ref-4), [[2]](#ref-2). Known-item recall: 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Target. [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
2. <a id="ref-2"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN-v2: Unleashing the Power of Vector Quantization for Decoding Cognitive States from Intracranial Neural Signals.” *bioRxiv preprint*, 2024. doi:[10.1101/2024.10.16.618686](https://doi.org/10.1101/2024.10.16.618686). Prior; same group; best prior result on the 61-word task; not cited by the target.
3. <a id="ref-3"></a>Zhang, G., Yuan, Z., Yang, J., Chen, J., Shen, F., Meng, L., et al. “NeuroSketch: A Practical Design Recipe for Neural Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.09524](https://doi.org/10.48550/arXiv.2512.09524). arXiv:[2512.09524](https://arxiv.org/abs/2512.09524). Later; 61-word result on the same dataset. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neurosketch-a-practical-design-recipe-for-neural-decoding) [wiki: arxiv-2512.09524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.09524/article.md)
4. <a id="ref-4"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Prior; the dataset and its decoder; cited by the target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
5. <a id="ref-5"></a>Chau, G., Wang, C., Talukder, S., Subramaniam, V., Soedarmadji, S., Yue, Y., et al. “Population Transformer: Learning Population-level Representations of Neural Activity.” *International Conference on Learning Representations (ICLR 2025)*, 2025. doi:[10.48550/arXiv.2406.03044](https://doi.org/10.48550/arXiv.2406.03044). arXiv:[2406.03044](https://arxiv.org/abs/2406.03044). Prior (arXiv v1 2024-06-05); source of the spatial-context objective; cited by the target.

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
- [`components/M05/du-in-seeg-word-channel-selection.csv`](../../components/M05/du-in-seeg-word-channel-selection.csv): M05 topic "du-in-seeg-word-channel-selection", every candidate paper with its decision (7329 slot-filled, 6 pattern match, usual design in 2, 3 read in full)
- [`components/M06/du-in-seeg-word-classifier-architecture.csv`](../../components/M06/du-in-seeg-word-classifier-architecture.csv): M06 topic "du-in-seeg-word-classifier-architecture", every candidate paper with its decision (7345 slot-filled, 6 pattern match, usual design in 3, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
