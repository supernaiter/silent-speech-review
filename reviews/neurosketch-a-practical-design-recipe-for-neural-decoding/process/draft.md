# NeuroSketch: A Practical Design Recipe for Neural Decoding

Gaorui Zhang, Zhizhang Yuan, Jialan Yang, Junru Chen, Fanqi Shen, Li Meng, Yang Yang. arXiv preprint, 2025. [arXiv:2512.09524](https://arxiv.org/abs/2512.09524)

## Verdict

At first public (December 2025) NeuroSketch-Large's 65.2% top-1 accuracy on the 61-word Du-IN sEEG task [[1]](#ref-1) was level with the best prior result, 66.44% for BrainStratify [[2]](#ref-2), and no later study in the Appendix population exceeds it; without pretraining on the subject's unlabelled recordings it is the best result on the task, 8.9 points above the dataset authors' encoder trained from scratch (56.29%) [[3]](#ref-3)<!--calc-->. The paper changes the decoder, a small supervised 2D CNN, and that gain holds on 10 of 12 subjects<!--calc-->: ahead. The claim of state-of-the-art accuracy on every dataset overreaches on its speech benchmark, because neither the dataset's own decoder (62.70%) nor BrainStratify is a baseline and the re-run EEG-Conformer scores 20.5% against 45.82% in the dataset paper [[3]](#ref-3). The recipe was chosen on the same eight tasks it is evaluated on, so its generality as a design guide is untested.

## Against the field, component by component

### M06 Decoder: supervised 2D CNN instead of a pretrained transformer encoder

**Usual approach:** Both prior decoders on the task (2 of 2, Appendix) use the dataset authors' region-level transformer encoder pretrained by mask modelling on each subject's own recordings [[3]](#ref-3), [[2]](#ref-2). NeuroSketch trains a 2D CNN of 4.2M parameters with gradual widening, early downsampling and four-group convolutions from scratch on labelled trials only (Sec. 2.5).

**State of the art:** BrainStratify, 66.44% (2025) [[2]](#ref-2), with pretraining; NeuroSketch-Large is 1.2 points below at the time and today<!--calc-->. The best prior value without pretraining is 56.29% [[3]](#ref-3).

Per subject, NeuroSketch-Large (Table 8) exceeds the encoder trained from scratch on 10 of 12 subjects, by 8.9 points with a paired standard error of 3.0<!--calc-->, and the pretrained Du-IN on 8 of 12, by 2.5 points with a standard error of 2.8<!--calc-->. Splits differ: NeuroSketch trains each fold on about 53% of the trials against 80% in the dataset paper, with one seed against six [[3]](#ref-3)<!--calc-->. Fewer training trials work against NeuroSketch, so the gain is not an artefact of more labels. The design study agrees with the dataset authors, who found region-level temporal models far ahead of channel-level transformers [[3]](#ref-3): on Du-IN a Transformer reaches 8.5% against 64.7% for CNN-2D (Table 2). The weak point is the hardest subject: 18.3% on subject 10 against 27.07% for the encoder trained from scratch [[3]](#ref-3). The [concurrent] test-time adaptation model [[4]](#ref-4) re-runs Du-IN below its source (71.04% against 78.60% on subject 1) [[3]](#ref-3). Verdict: ahead by result on a matched task and condition, beyond the paired spread; no single part of the design is new.

### M12 Evaluation: comparators below their source strength

**Usual approach:** Both prior studies on the task (2 of 2, Appendix) split each subject's trials 80/10/10, repeat six seeds and report standard errors over subjects [[3]](#ref-3), [[2]](#ref-2). NeuroSketch uses a fixed 20% test set, three validation folds and seed 42, and re-runs every comparator under its own shared settings (Table 7).

**State of the art:** 66.44% (2025) [[2]](#ref-2), absent from the comparison, as is the dataset authors' 62.70% [[3]](#ref-3).

This undoes the claim of state-of-the-art performance across all evaluated datasets (Sec. 1). The re-run EEG-Conformer reaches less than half of the 45.82% it scores on the same 10-channel task in two earlier papers [[3]](#ref-3), [[2]](#ref-2)<!--calc-->. Against EEG-Conformer at that strength the lead shrinks from 25.8 to 19.4 points<!--calc-->. With two earlier studies on the task the protocol is standard, not behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public recordings: cued overt word reading, silent reading, imagined sentences, viewing, music | Cued production or perception trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject supervised training from scratch | Per-subject training; on Du-IN both prior decoders pretrain | – | standard |
| M04 Use-time action | Overt word reading (Du-IN); silent and imagined sentences (Chisco); offline | Cued overt word reading | – | standard |
| M05 Sensors | sEEG, 10 channels per subject; 122-channel EEG; ECoG | sEEG, top 10 channels per subject | – | standard |
| M06 Processing and decoding | Supervised 2D CNN: gradual widening, early downsampling, grouped convolutions; 1.4M/4.2M parameters | Region-level transformer encoder with per-subject self-supervised pretraining (2 of 2 prior decoders on the task) (2) | BrainStratify, 66.44% top-1, 61 words, 10 channels, per subject, pretrained (2025) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None (closed set of 61 words) | No lexicon | – | standard |
| M08 Output | One word label per 2.5 s trial | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted word identity | Prompt identity | – | standard |
| M12 Evaluation | Fixed 20% test set, three validation folds, seed 42; comparators re-run | Per-subject 80/10/10 split, six seeds, standard error over subjects (2 of 2 prior on the task) (2) | BrainStratify, 66.44% top-1 under six seeds (2025) [[2]](#ref-2) | standard |
| M13 Device and cost | Offline GPU training | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Design chosen on the evaluation tasks.** Each step of the recipe was picked by accuracy on per-subject 3:1:1 splits of the same eight tasks, with one seed (Sec. 2), and the paper does not state whether those splits share trials with the Section 3 test sets. The authors themselves plan broader tasks to assess generality (Sec. 4).
- **Saliency from other models.** The vSMC and STG localisation (Sec. 3.3) comes from models trained on all 115 and 90 channels of two subjects, not from the 10-channel models whose accuracy is reported.
- **Duplicated row.** The kernel-size default row (65.1%, Table 9) repeats the two-group row of Table 10, although the default is four groups (65.2%).

## What the field needs next

- **M06:** NeuroSketch-Large on the dataset's 80/10/10 splits with six seeds, beside the Du-IN encoder and BrainStratify on identical trials.
- **M03:** pretrain the CNN on the subject's unlabelled recordings; the dataset encoder gained 6.4 points from pretraining [[3]](#ref-3)<!--calc-->, and whether that adds to the CNN's gain is open.
- **M12:** choose the recipe with one task held out and report that task.

## Questions for the authors

- Do the Section 3 test trials overlap the trials used to choose the design?
- Were the ten Du-IN channels per subject selected on training trials only?
- Why does EEG-Conformer reach 20.5% here against 45.82% in the dataset paper?
- How much does the Du-IN result vary across training seeds?

## Appendix: literature search

- **M06 du-in-seeg-word-classifier-architecture.** Inclusion rule: decoders evaluated on the Du-IN sEEG 61-word reading task with per-subject models; design compared: decoder architecture and whether it is pretrained on unlabelled recordings of the same subject; models re-run as baselines inside another paper are not separate studies; reviews and papers that only cite the dataset are excluded; versions merged by title. Counts: slot-filled 7,345 unique studies; keyword matches: 6 unique studies in study summaries and 11 further records in the main text; 17 records merged into 12 studies, 4 included (target, 2 prior, 1 [concurrent]), 8 excluded (4 reviews; 4 that cite the dataset without evaluating on it or are not decoders). Usual design among prior decoders: region-level transformer encoder with per-subject self-supervised pretraining, 2 of 2 (confirmed). Decoders the target cites on other tasks (Angrick et al. 2019, Makin et al. 2020, Wilson et al. 2020, Willett et al. 2023, Metzger et al. 2023, Proix et al. 2022) report no 61-word result and are excluded. Read in full or at the deciding passage: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4). Known-item recall: 1.0 (2 of 2).
- **M12 du-in-seeg-word-evaluation-protocol.** Inclusion rule: same population; design compared: split, repeated seeds, reported spread, and whether comparators are re-run or taken from their sources. Counts: slot-filled 6,960 unique studies; same 4 included studies. Usual design among prior decoders: per-subject 80/10/10 split, six seeds, standard error over subjects, comparators on identical splits, 2 of 2 (confirmed). Read: as above. Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [neurosketch-a-practical-design-recipe-for-neural-decoding.bib](neurosketch-a-practical-design-recipe-for-neural-decoding.bib).

1. <a id="ref-1"></a>Zhang, G., Yuan, Z., Yang, J., Chen, J., Shen, F., Meng, L., et al. “NeuroSketch: A Practical Design Recipe for Neural Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.09524](https://doi.org/10.48550/arXiv.2512.09524). arXiv:[2512.09524](https://arxiv.org/abs/2512.09524). Target. v1 (2025-12-10) was titled "NeuroSketch: An Effective Framework for Neural Decoding via Systematic Architectural Optimization"; v2 2026-09-16. [wiki: arxiv-2512.09524](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.09524/article.md)
2. <a id="ref-2"></a>Zheng, H., Wang, H., Jing, Y., Lin, P., Zhao, H., Chen, W., et al. “BrainStratify: Coarse-to-Fine Disentanglement of Intracranial Neural Dynamics.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2505.20480](https://doi.org/10.48550/arXiv.2505.20480). arXiv:[2505.20480](https://arxiv.org/abs/2505.20480). Prior; best result on the 61-word task; not cited by the target. [wiki: arxiv-2505.20480](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.20480/article.md)
3. <a id="ref-3"></a>Zheng, H., Wang, H., Jiang, W., Chen, Z., He, L., Lin, P., et al. “Du-IN: Discrete units-guided mask modeling for decoding speech from Intracranial Neural signals.” *Advances in Neural Information Processing Systems*, 2024, 37, 79996–80033. doi:[10.48550/arXiv.2405.11459](https://doi.org/10.48550/arXiv.2405.11459). arXiv:[2405.11459](https://arxiv.org/abs/2405.11459). Prior; the dataset and its decoder; cited by the target. [wiki: arxiv-2405.11459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.11459/article.md)
4. <a id="ref-4"></a>Wang, S., Li, Y., Cai, S., Li, H. “A Robust Multi-Scale Framework with Test-Time Adaptation for sEEG-Based Speech Decoding.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.24700](https://doi.org/10.48550/arXiv.2509.24700). arXiv:[2509.24700](https://arxiv.org/abs/2509.24700). Concurrent; per-subject results on the 61-word task. [concurrent] [wiki: arxiv-2509.24700](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.24700/article.md)
