# Language Reconstruction with Brain Predictive Coding from fMRI Data

Congchi Yin, Ziyi Ye, Piji Li. ACL 2026 (Long Papers), first public as arXiv 2405.11597 (2024). [DOI 10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949) · [arXiv 2405.11597](https://arxiv.org/abs/2405.11597)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive story listening | Perceived speech |  | ● Standard (Public LeBel and Narratives recordings.) |
| M02 Teacher signal | Future-word side decoder | No future-word target | 32 of 32 | ● Standard (New target; current-frame target within 1.8 BLEU-1.) |
| M03 Train / calibrate | From scratch; leakage-free split | Per-subject or pooled |  | ● Standard (Narratives split of Yin et al.) |
| M04 Use-time act | Passive listening | Perceived speech |  | ● Standard (Same task as baselines.) |
| M05 Sensing | 3T fMRI, public datasets | fMRI, EEG or MEG |  | ● Standard (Region subset feeds the side branch.) |
| M06 Decoding | Region side encoder, cross-attention | One encoder, all channels | 32 of 32 | ▲ Ahead (Design new among 32 prior; gain lost at worst loss weight in 3 of 6.) |
| M07 Runtime aids | No pretrained LM | Pretrained LM |  | ● Standard (Tokenizer only.) |
| M08 Output | Word sequence per window | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Window transcript | Stimulus transcript |  | ● Standard (Unchanged.) |
| M12 Evaluation | No selection set or reruns | Validation-selected |  | ✕ Not reported (Tuning spread exceeds side-branch gain.) |
| M13 Hardware & limits | Offline, ~200M parameters | Offline GPU model |  | ● Standard (Not a deployment study.) |

</details>

## Verdict

When it appeared (arXiv, 2024-05) PredFT gave the best reported BLEU-1 on the leakage-free cross-subject Narratives split, 27.80 for 60 s windows against 21.76 for UniCoRN re-run by the authors [[1]](#ref-1), [[2]](#ref-2), with a loss weight matching the test-best value at each window; a [later] decoder reports beating its baselines on a subject- and stimulus-disjoint fMRI split [[3]](#ref-3) with no Narratives BLEU-1 to set against 27.80, so whether it still leads is open. The side network (M06), a second encoder over a cortical subset fused into the decoder, is ahead by design: none of 32 earlier brain-to-language decoders fuses region-specific encoders (Appendix). Its ablation gain of 5.6 to 9.8 BLEU-1<!--calc--> does not survive the least favourable loss weight in 3 of 6 settings (Tables 4, 5). The predictive-coding reading is not supported: a side target starting at the current frame comes within 1.8 BLEU-1 of the best future offset (Fig. 7)<!--calc-->, so the future-word target (M02) is standard in effect.

## Against the field, component by component

### M06 Processing: region-specific side encoder fused into the text decoder

**Usual approach:** one encoder over all channels or voxels, in 32 of 32 earlier brain-signal language decoders (Appendix), among them Wang and Ji [[4]](#ref-4) and Tang et al. [[5]](#ref-5); UniCoRN [[2]](#ref-2) has the same design. The [concurrent] EEG2Text fuses ten scalp-region encoders [[6]](#ref-6), so the design appeared twice within a month. PredFT's decoder attends to the side encoder through a mask admitting only later frames (Sec. 3.3).

**State of the art:** PredFT itself (2024): 27.80 BLEU-1 at 60 s on Narratives [[1]](#ref-1); its LeBel results date from 2026; no later study in the population reports either protocol (Appendix).

Tang et al. split cortex into three networks but decoded each separately, not fused [[5]](#ref-5). Without the side network BLEU-1 falls from 24.73, 25.98 and 27.80 to 18.08, 20.37 and 18.01 on Narratives, and from 34.95, 32.46 and 33.22 to 27.91, 26.23 and 26.89 on LeBel (Tables 1, 2); the prediction-region branch beats a whole-cortex branch in all six settings (Tables 9, 10). The gain is not robust: at the least favourable loss weight the side network loses in 3 of 6 settings (Tables 4, 5), and the model without it scores below the shuffled-frame control at 15 s and 60 s (Table 7)<!--calc-->. Ahead by design only; the region set itself is defined three ways (Sec. 4.3; App. A.4; App. C.1).

### M02 Training-only supervision: future-word target for the side branch

**Usual approach:** no future-word target in 32 of 32 earlier decoders (Appendix); the closest training-only targets are concurrent speech features in Makin et al. [[7]](#ref-7) and Brain2Char [[8]](#ref-8), discarded at test like PredFT's side decoder (Sec. 3.3).

**State of the art:** the paper's own subject-averaged LeBel grid peak, 29.9 BLEU-1 (2026, Fig. 7); no later decoder in the population uses a future-word target (Appendix).

With length 4 and distance 0, so that the side target starts with words of the current frame, the subject-averaged cell is 28.1 BLEU-1 against 29.9 for the best future offset (Fig. 7). Because the mask lets each token see only later frames (Fig. 4), the side branch then supplies later frames' heard words rather than anticipated ones, and does as well; the next cell in the row drops to 24.4, a swing twice the 1.8-point advantage of looking ahead<!--calc-->. A word target on a second encoder helps; that predicting upcoming words does is not shown: standard. The authors concede that unexpected content may defeat the mechanism (Limitations).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive story listening | Perceived speech | – | standard |
| M02 Training-only supervision | Future-word side decoder | No future-word target (32) | – | standard |
| M03 Training and adaptation | From scratch; leakage-free split | Per-subject or pooled | – | standard |
| M04 Use-time action | Passive listening | Perceived speech | – | standard |
| M05 Sensors | 3T fMRI, public datasets | fMRI, EEG or MEG | – | standard |
| M06 Processing and decoding | Region side encoder, cross-attention | One encoder, all channels (32) | 27.80 BLEU-1, Narratives 60 s [[1]](#ref-1) | ahead |
| M07 Lexicon and LM | No pretrained LM | Pretrained LM | – | standard |
| M08 Output | Word sequence per window | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Window transcript | Stimulus transcript | – | standard |
| M12 Evaluation | No selection set or reruns | Validation-selected | – | not reported |
| M13 Device and cost | Offline, ~200M parameters | Offline GPU model | – | standard |

## Where the claims outrun the evidence

- **Selection on reported data (M12).** The split has a validation set (App. A.2), but the paper does not say settings were chosen on it (App. A.4). For Narratives the loss weight is set per window (App. A.4) to the test-best value (Table 4); at 60 s the other values give 20.28 to 26.73 BLEU-1, two of them below re-run UniCoRN's 21.76 (Table 2). On LeBel it moves subject 2 from 19.23 to 32.46 (Table 5). Table 1 averages 33.54 BLEU-1, above every cell of the subject-averaged grid (maximum 29.9, Fig. 7)<!--calc-->, so Table 1 cannot come from one shared grid setting. This undoes the headline lead (Sec. 4.2) and the "solid evidence" claim for the side network (App. E) as stated.
- **Baseline protocol.** On the same split and 10-frame windows the same group's [concurrent] benchmark reports UniCoRN at 22.83 BLEU-1 with teacher forcing and 16.85 without [[9]](#ref-9); the re-run here gives 20.64 (Table 2) under the original settings (App. A.4) with no decoding mode stated, while PredFT decodes free-running (Sec. 3.3).
- **Order-shuffled floor.** With frame order shuffled within each window PredFT still reaches 18.96 to 20.34 BLEU-1 (Table 6, Table 7); ordered input adds 4.8 to 14.6 points<!--calc-->. Re-run UniCoRN at 30 s (18.02) and the model without side network at 60 s (18.01) fall below this floor (Table 2).
- **Inconsistencies.** A subject-2 loss-weight row equals the subject-1 random-region row digit for digit (Table 5, Table 9); subject-2 BERTScore is 83.52 or 82.52 (Table 1, Table 6).

## What the field needs next

- M02: train the region encoder on current-frame, future and shuffled future words, three seeds each.
- M12: select settings on validation subjects and stories; report the test set once with run spread.
- M06: re-run baselines free-running with shuffled-input controls on the Yin et al. split.

## Questions for the authors

- Which prediction length and distance produced each Table 1 row, chosen on which data?
- Was UniCoRN decoded with teacher forcing, and why does its 10-frame score (20.64) differ from 22.83 in Yin et al.?
- Which duplicated row in Tables 5 and 9 is correct?

## Appendix: literature search

Population for both topics: brain-signal decoders with multi-word language output, any recording modality, versions merged (the population of the region-grouped encoder topic table). Timing: prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11. Prior population: 32 unique studies, each labelled for both designs.

**M06 / brain-region-grouped-multi-view-encoder.** Inclusion rule: brain-signal language decoders (any recording modality; multi-word language output; versions merged); design compared: channels or voxels grouped by region and encoded by separate region-specific encoders whose outputs are fused, versus one encoder over all channels; channel selection or attention weights within one encoder and separate encoders per recording modality do not count. Counts: 7,345 unique studies slot-filled; 688 unique keyword matches for the population. Usual design: one encoder over all channels or voxels, 32 of 32 prior studies (keyword match, references removed); region-specific encoders fused into one decoder, 0 of 32. Read in full: Tang et al. [[5]](#ref-5) (prior; separate decoders per cortical network, not fused). Known-item recall: 6 of 6 known fMRI language-decoding studies found (1.0).

**M02 / future-word-auxiliary-target-brain-to-text.** Inclusion rule: same population; design compared: a training-only loss that makes a brain-signal branch predict words after the current time step or window, versus no such target; a language model's next-word prediction over decoded text does not count; training-only targets on concurrent speech features are recorded as the closest design. Counts: 31 unique studies slot-filled; 688 unique keyword matches for the population; 24 main-text keyword matches for future-word terms over the whole collection, none a brain-signal decoder apart from the target. Usual design: no future-word target, 32 of 32 prior studies (keyword match, 4 studies with matches inspected); training-only targets on concurrent speech features, 2 of 32. Read in full: Makin et al. [[7]](#ref-7) and Brain2Char [[8]](#ref-8) (prior). Known-item recall: 6 of 6 (1.0).

**Standing check.** Studies in the population that cite the split of Yin et al. [[9]](#ref-9): the target and one [later] retrieval study with a different task. Outside the population, [later] Lv et al. [[3]](#ref-3) use a subject- and stimulus-disjoint fMRI split with a pretrained language model and report beating their baselines; dataset, window and BLEU-1 values are not given in the abstract. The Narratives tables of arXiv v1 (2024-05) carry the same values as the ACL version; the LeBel results, Fig. 7 and Tables 5, 6, 9 first appear in v2 (2026-04).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yin, C., Ye, Z., Li, P. “Language Reconstruction with Brain Predictive Coding from fMRI Data.” *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2026, 20720–20743. doi:[10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949). arXiv:[2405.11597](https://arxiv.org/abs/2405.11597). arXiv v1 2024-05-19 [wiki: acl2026-pred-fmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl2026-pred-fmri/article.md)
2. <a id="ref-2"></a>Xi, N., Zhao, S., Wang, H., Liu, C., Qin, B., Liu, T. “UniCoRN: Unified Cognitive Signal ReconstructioN bridging cognitive signals and human language.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 13277–13291. doi:[10.18653/v1/2023.acl-long.741](https://doi.org/10.18653/v1/2023.acl-long.741). arXiv:[2307.05355](https://arxiv.org/abs/2307.05355).
3. <a id="ref-3"></a>Lv, C., Li, X., Wang, W. “An End-to-End Framework for Reconstructing Continuous Language from fMRI Data.” *2025 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)*, 2025, 3904–3907. doi:[10.1109/BIBM66473.2025.11356045](https://doi.org/10.1109/BIBM66473.2025.11356045). [later]
4. <a id="ref-4"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-to-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350–5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
5. <a id="ref-5"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824–1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). arXiv v1 titled "EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer" [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575–582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md)
8. <a id="ref-8"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md)
9. <a id="ref-9"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). arXiv v1 titled "Data Contamination Issues in Brain-to-Text Decoding"; values from v4 [concurrent] [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)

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
- [`components/M02/future-word-auxiliary-target-brain-to-text.csv`](../../components/M02/future-word-auxiliary-target-brain-to-text.csv): M02 topic "future-word-auxiliary-target-brain-to-text", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/brain-region-grouped-multi-view-encoder.csv`](../../components/M06/brain-region-grouped-multi-view-encoder.csv): M06 topic "brain-region-grouped-multi-view-encoder", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 32, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
