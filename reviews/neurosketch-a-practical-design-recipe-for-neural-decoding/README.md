# NeuroSketch: A Practical Design Recipe for Neural Decoding

Gaorui Zhang, Zhizhang Yuan, Jialan Yang, Junru Chen, Fanqi Shen, Li Meng, Yang Yang. arXiv preprint, 2025. [arXiv:2512.09524](https://arxiv.org/abs/2512.09524)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Public recordings: cued overt word reading, silent reading, imagined sentences, viewing, music | Cued production or perception trials |  | ● Standard (Protocols of the source datasets.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (Audio not used as a target.) |
| M03 Train / calibrate | Per-subject supervised training from scratch | Per-subject training; on Du-IN both prior decoders pretrain |  | ● Standard (No pretraining.) |
| M04 Use-time act | Overt word reading (Du-IN); silent and imagined sentences (Chisco); offline | Cued overt word reading |  | ● Standard (3 of 8 tasks are speech.) |
| M05 Sensing | sEEG, 10 channels per subject; 122-channel EEG; ECoG | sEEG, top 10 channels per subject |  | ● Standard (Channel lists not given.) |
| M06 Decoding | Supervised 2D CNN: gradual widening, early downsampling, grouped convolutions; 1.4M/4.2M parameters | Region-level encoder with per-subject self-supervised pretraining (3 of 3 prior decoders on the task) | 3 of 3 | ▲ Ahead (65.2% vs 58.24% for the same-channel encoder from scratch; 10 of 12 subjects; augmentation differs.) |
| M07 Runtime aids | None (closed set of 61 words) | No lexicon |  | ● Standard (Closed-set classification.) |
| M08 Output | One word label per 2.5 s trial | Word label |  | ● Standard (No sequence output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word identity | Prompt identity |  | ● Standard (Labels from the cue.) |
| M12 Evaluation | Fixed 20% test set, three validation folds, seed 42; comparators re-run | Per-subject 80/10/10 split, six seeds, standard error over subjects (2 of 2 prior with source text) | 2 of 2 | ● Standard (EEG-Conformer 20.5% vs 45.82% at source; strongest priors omitted.) |
| M13 Hardware & limits | Offline GPU training | Offline analysis |  | ● Standard (No online use.) |

</details>

## Verdict

At first public (December 2025) NeuroSketch-Large's 65.2% top-1 accuracy on the 61-word Du-IN sEEG task [[1]](#ref-1) was level with the best prior result, 66.35% for BrainStratify on the same ten channels [[2]](#ref-2), and the Appendix population has no later result on the task; among systems without pretraining on the subject's unlabelled recordings it is the best result, 7.0 points above BrainStratify's encoder trained from scratch (58.24%) [[2]](#ref-2)<!--calc-->. The paper changes the decoder, a small supervised 2D CNN trained with heavy augmentation, and that system-level gain holds on 10 of 12 subjects<!--calc-->: ahead. The claim of state-of-the-art accuracy on every dataset overreaches on its speech benchmark, because neither the dataset's own decoder (62.70%) nor BrainStratify is a baseline and the re-run EEG-Conformer scores 20.5% against 45.82% in the dataset paper [[3]](#ref-3). The recipe was chosen on the same eight tasks it is evaluated on, so its generality as a design guide is untested.

## Against the field, component by component

### M06 Decoder: supervised 2D CNN instead of a pretrained transformer encoder

**Usual approach:** All three prior decoders on the task (3 of 3, Appendix) come from the dataset authors' group and use region-level encoders pretrained by mask modelling on each subject's own recordings [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2). NeuroSketch trains a 2D CNN of 4.2M parameters with gradual widening, early downsampling and four-group convolutions from scratch on labelled trials only (Sec. 2.5).

**State of the art:** BrainStratify, 66.35% on ten channels (2025) [[2]](#ref-2), with pretraining; NeuroSketch-Large is 1.2 points below at the time and today<!--calc-->. The best prior value without pretraining is 58.24%, the same encoder trained from scratch [[2]](#ref-2).

Per subject, NeuroSketch-Large (Table 8) exceeds that from-scratch encoder on 10 of 12 subjects, by 7.0 points with a paired standard error of 2.6 [[2]](#ref-2)<!--calc-->, and the pretrained Du-IN on 8 of 12, by 2.5 points with a standard error of 2.8 [[3]](#ref-3)<!--calc-->. Splits differ: NeuroSketch trains each fold on about 53% of the trials against 80% in the dataset paper, with one seed against six [[3]](#ref-3)<!--calc-->. Labels therefore favour the comparators, but training does not: NeuroSketch uses shift, noise, channel and time masking and mixup for 500 epochs (Table 7), where the dataset paper's encoder gets a temporal shift only [[3]](#ref-3). The gain is a system result, architecture plus recipe. As the dataset authors found [[3]](#ref-3), transformers over channel-level tokens fail here: 8.5% against 64.7% for CNN-2D (Table 2). The weak point is the hardest subject: 18.3% on subject 10 against 30.59% for the encoder trained from scratch [[2]](#ref-2). Verdict: ahead by system-level result on a matched task, labels and channels, beyond the paired spread; no single part of the design is new.

### M12 Evaluation: comparators below their source strength

**Usual approach:** Both prior studies on the task with source text (2 of 2, Appendix) split each subject's trials 80/10/10, repeat six seeds and report standard errors over subjects [[3]](#ref-3), [[2]](#ref-2). NeuroSketch uses a fixed 20% test set, three validation folds and seed 42, and re-runs every comparator under its own shared settings (Table 7).

**State of the art:** 66.35% (2025) [[2]](#ref-2), absent from the comparison, as is the dataset authors' 62.70% [[3]](#ref-3).

This undoes the claim of state-of-the-art performance across all evaluated datasets (Sec. 1). The re-run EEG-Conformer reaches less than half of the 45.82% it scores on the same 10-channel task in two earlier papers [[3]](#ref-3), [[2]](#ref-2)<!--calc-->, and the [concurrent] study re-runs it at about 46% over its 12 subjects [[5]](#ref-5)<!--calc-->. The lead over the strongest re-run baseline is 25.8 points (ConvFormer); over EEG-Conformer at its published 45.82% it is 19.4 points<!--calc-->. With two earlier studies the protocol is standard, not behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public recordings: cued overt word reading, silent reading, imagined sentences, viewing, music | Cued production or perception trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject supervised training from scratch | Per-subject training; on Du-IN both prior decoders pretrain | – | standard |
| M04 Use-time action | Overt word reading (Du-IN); silent and imagined sentences (Chisco); offline | Cued overt word reading | – | standard |
| M05 Sensors | sEEG, 10 channels per subject; 122-channel EEG; ECoG | sEEG, top 10 channels per subject | – | standard |
| M06 Processing and decoding | Supervised 2D CNN: gradual widening, early downsampling, grouped convolutions; 1.4M/4.2M parameters | Region-level encoder with per-subject self-supervised pretraining (3 of 3 prior decoders on the task) (3) | BrainStratify, 66.35% top-1, 61 words, 10 channels, per subject, pretrained (2025) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None (closed set of 61 words) | No lexicon | – | standard |
| M08 Output | One word label per 2.5 s trial | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word identity | Prompt identity | – | standard |
| M12 Evaluation | Fixed 20% test set, three validation folds, seed 42; comparators re-run | Per-subject 80/10/10 split, six seeds, standard error over subjects (2 of 2 prior with source text) (2) | BrainStratify, 66.35% top-1 under six seeds (2025) [[2]](#ref-2) | standard |
| M13 Device and cost | Offline GPU training | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Design chosen on the evaluation tasks.** Each step of the recipe was picked by accuracy on per-subject 3:1:1 splits of the same eight tasks, with one seed (Sec. 2), and the paper does not state whether those splits share trials with the Section 3 test sets. The authors plan broader tasks themselves (Sec. 4).
- **Saliency from other models.** The vSMC and STG maps (Sec. 3.3) come from models trained on all 115 and 90 channels of two subjects, not the 10-channel models scored.
- **Duplicated row.** Table 9's default row (65.1%) repeats Table 10's two-group row; the default is four groups (65.2%).

## What the field needs next

- **M06:** NeuroSketch-Large on the dataset's 80/10/10 splits with six seeds, beside the Du-IN encoder trained under the Table 7 augmentation and schedule, so architecture and recipe are separated.
- **M03:** pretrain the CNN on the subject's unlabelled recordings; the dataset encoder gained 6.4 points from pretraining [[3]](#ref-3)<!--calc-->, and whether that adds to the CNN's gain is open.
- **M12:** choose the recipe with one task held out.

## Questions for the authors

- Do the Section 3 test trials overlap the trials used to choose the design?
- Why does EEG-Conformer reach 20.5% here against 45.82% in the dataset paper?

## Appendix: literature search

- **M06 du-in-seeg-word-classifier-architecture.** Inclusion rule: decoders evaluated on the Du-IN sEEG 61-word reading task with per-subject models; design compared: decoder architecture and whether it is pretrained on unlabelled recordings of the same subject; models re-run as baselines inside another paper are not separate studies; reviews and papers that only cite the dataset are excluded; versions merged by title. Counts: slot-filled 7,345 unique studies; keyword matches: 6 unique studies in study summaries and 11 further records in the main text; 17 records merged into 12 studies, plus 1 prior from the dataset authors' group outside the collection: 5 included (target, 3 prior, 1 [concurrent]), 8 excluded (3 reviews; 5 that cite the dataset without evaluating on it or are not decoders). The added prior, Du-IN-v2 [[4]](#ref-4), has no source text; its design (region-level tokens, codex-guided mask-modelling pretraining) is taken from its abstract, and its 61-word value is not available. Usual design among prior decoders: region-level encoder with per-subject self-supervised pretraining, 3 of 3 (confirmed; 1 from its abstract). Decoders the target cites on other tasks (Angrick et al. 2019, Makin et al. 2020, Wilson et al. 2020, Willett et al. 2023, Metzger et al. 2023, Proix et al. 2022) report no 61-word result and are excluded. Read in full or at the deciding passage: [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5). Known-item recall: 1.0 (2 of 2).
- **M12 du-in-seeg-word-evaluation-protocol.** Inclusion rule: same population; design compared: split, repeated seeds, reported spread, and whether comparators are re-run or taken from their sources. Counts: slot-filled 6,960 unique studies; same 5 included studies. Usual design among prior decoders with source text: per-subject 80/10/10 split, six seeds, standard error over subjects, comparators on identical splits, 2 of 2 (confirmed). Read: as above. Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, G., Yuan, Z., Yang, J., Chen, J., Shen, F., Meng, L., et al. “NeuroSketch: A Practical Design Recipe for Neural Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.09524](https://doi.org/10.48550/arXiv.2512.09524). arXiv:[2512.09524](https://arxiv.org/abs/2512.09524). Target. v1 (2025-12-10) was titled "NeuroSketch: An Effective Framework for Neural Decoding via Systematic Architectural Optimization"; v2 2026-09-16. [wiki: arxiv-2512.09524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.09524/article.md)
2. <a id="ref-2"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Prior; best result on the 61-word task; not cited by the target. [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
3. <a id="ref-3"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.52202/079017-2542](https://doi.org/10.52202/079017-2542). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Prior; the dataset and its decoder; cited by the target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
4. <a id="ref-4"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN-v2: Unleashing the Power of Vector Quantization for Decoding Cognitive States from Intracranial Neural Signals.” *bioRxiv preprint*, 2024. doi:[10.1101/2024.10.16.618686](https://doi.org/10.1101/2024.10.16.618686). Prior; same group; 61-word task; abstract only.
5. <a id="ref-5"></a>Wang, S., Li, Y., Cai, S., Li, H. “A Robust Multi-Scale Framework with Test-Time Adaptation for sEEG-Based Speech Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.24700](https://doi.org/10.48550/arXiv.2509.24700). arXiv:[2509.24700](https://arxiv.org/abs/2509.24700). Concurrent; per-subject results on the 61-word task. [concurrent] [wiki: arxiv-2509.24700](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.24700/article.md)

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
- [`components/M06/du-in-seeg-word-classifier-architecture.csv`](../../components/M06/du-in-seeg-word-classifier-architecture.csv): M06 topic "du-in-seeg-word-classifier-architecture", every candidate paper with its decision (7345 slot-filled, 6 pattern match, usual design in 3, 3 read in full)
- [`components/M12/du-in-seeg-word-evaluation-protocol.csv`](../../components/M12/du-in-seeg-word-evaluation-protocol.csv): M12 topic "du-in-seeg-word-evaluation-protocol", every candidate paper with its decision (6960 slot-filled, 6 pattern match, usual design in 2, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
