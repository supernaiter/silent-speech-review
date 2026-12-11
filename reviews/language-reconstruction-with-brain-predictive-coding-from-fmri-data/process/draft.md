# Language Reconstruction with Brain Predictive Coding from fMRI Data

Congchi Yin, Ziyi Ye, Piji Li. ACL 2026 (Long Papers), first public as arXiv 2405.11597 (2024). [DOI 10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949) · [arXiv 2405.11597](https://arxiv.org/abs/2405.11597)

## Verdict

When it appeared (arXiv, 2024-05) PredFT gave the best reported BLEU-1 on the leakage-free cross-subject Narratives split, 27.80 for 60 s windows against 21.76 for UniCoRN re-run by the authors [[1]](#ref-1), [[2]](#ref-2); no later study reports this split (Appendix), so it still stands, against baselines the authors ran themselves. The gain comes from the side network (M06), a second encoder over a cortical subset fused into the decoder: none of 32 earlier brain-to-language decoders fuses region-specific encoders (Appendix), and removing it costs 5.6 to 9.8 BLEU-1 in all six settings<!--calc-->, so M06 is ahead. The predictive-coding reading is not supported: in the paper's own grid a side target starting at the current frame comes within 1.8 BLEU-1 of the best future offset<!--calc-->, so the future-word target (M02) is standard in effect. The main overreach is tuning with no named selection set: the loss weight alone moves one subject's BLEU-1 by 13.2 points, twice the side-network gain<!--calc-->.

## Against the field, component by component

### M06 Processing: region-specific side encoder fused into the text decoder

**Usual approach:** one encoder over all recorded channels or voxels feeding a text decoder or a language-model search, in 32 of 32 earlier brain-signal language decoders (Appendix), among them Wang and Ji's EEG-to-text model [[3]](#ref-3), Tang et al. [[4]](#ref-4) and UniCoRN [[2]](#ref-2). PredFT adds a second encoder over prediction-related regions, attended by each decoder layer through a mask admitting only later frames (Sec. 3.3).

**State of the art:** PredFT itself (2024): 27.80 BLEU-1 at 60 s on Narratives and 34.95 for LeBel subject 1 at 20 s [[1]](#ref-1); no later study reports either protocol (Appendix).

Tang et al. partitioned cortex into three networks but decoded each separately to show redundancy, not to combine them [[4]](#ref-4). Over two datasets, three subjects and three window lengths, without the side network BLEU-1 falls from 24.73, 25.98 and 27.80 to 18.08, 20.37 and 18.01 on Narratives, and from 34.95, 32.46 and 33.22 to 27.91, 26.23 and 26.89 on LeBel (Tables 1, 2); the prediction-region branch also beats a whole-cortex branch in all six settings, e.g. 27.80 against 24.67 at 60 s (Table 10). Ahead by design and by matched result. Which regions matter stays open: the set is defined three ways (Sec. 4.3; App. A.4, the auditory region for LeBel; App. C.1).

### M02 Training-only supervision: future-word target for the side branch

**Usual approach:** no future-word target in 32 of 32 earlier decoders (Appendix); the closest training-only targets are concurrent speech features in Makin et al. [[5]](#ref-5) and Brain2Char [[6]](#ref-6), discarded at test as PredFT's side decoder is (Sec. 3.3).

**State of the art:** the paper's own subject-averaged LeBel grid peak, 29.9 BLEU-1 (2024, Fig. 7); later decoders in the population do not use a future-word target (Appendix).

With prediction length 4 and distance 0, so that the side target begins with words of the current frame, the grid mean is 28.1 BLEU-1 against 29.9 for the best future offset (Fig. 7); in the same row the next distance drops to 24.4, a swing twice the 1.8-point advantage of looking ahead<!--calc-->, and no cell is repeated. An auxiliary word target on a second region encoder helps; that predicting upcoming words does is not shown, so the verdict is standard. The authors concede that unexpected content may defeat the mechanism (Limitations).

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

- **Selection on reported data (M12).** No selection set is named for loss weight, prediction length or distance (App. A.2, A.4). For LeBel subject 2 the loss weight alone moves BLEU-1 from 19.23 to 32.46 (Table 5), a 13.2-point spread against a 6.2-point side-network gain<!--calc-->. Table 1 averages 33.54 BLEU-1, above every cell of the subject-averaged grid (maximum 29.9, Fig. 7)<!--calc-->, so the configuration was chosen per subject or in another run. This undoes the "solid evidence" claim for the side network (App. E): the gain is consistent in sign but not shown to exceed the tuning spread.
- **Baseline protocol.** All baselines were re-run by the authors (App. A.4). On the same split and 10-frame windows the same group's [concurrent] benchmark reports UniCoRN at 22.83 BLEU-1 with teacher forcing and 16.85 without [[7]](#ref-7); the re-run here gives 20.64 (Table 2) with no protocol stated, while PredFT decodes free-running (Sec. 3.3), so the size of the lead is undetermined.
- **Brain-driven share.** With fMRI frame order shuffled PredFT still reaches 18.96 to 20.34 BLEU-1 (Table 6, Table 7): brain input adds 4.8 points on Narratives at 15 s and 14.6 for LeBel subject 1<!--calc-->.
- **Inconsistencies.** The subject-2 row for loss weight 0.75 equals the subject-1 random-region row digit for digit (Table 5, Table 9); subject-2 BERTScore is 83.52 or 82.52 (Table 1, Table 6).

## What the field needs next

- M02: train the same region encoder on current-frame, future and shuffled future words, three seeds each.
- M12: select loss weight, length and distance on validation subjects and stories; report the test set once with run spread.
- M06: re-run baselines free-running with shuffled-input controls on the Yin et al. split; fix one region definition.

## Questions for the authors

- Which prediction length and distance produced each Table 1 row, chosen on which data?
- Was UniCoRN decoded with teacher forcing, and why does its 10-frame score (20.64) differ from 22.83 in Yin et al.?
- Which duplicated row in Tables 5 and 9 is correct, and which regions form the LeBel branch?

## Appendix: literature search

Population for both topics: brain-signal decoders with multi-word language output, any recording modality, versions merged (the population of the region-grouped encoder topic table). Timing: prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv v1); [later] after 2024-11. Prior population: 32 unique studies, each labelled for both designs.

**M06 / brain-region-grouped-multi-view-encoder.** Inclusion rule: brain-signal language decoders (any recording modality; multi-word language output; versions merged); design compared: channels or voxels grouped by region and encoded by separate region-specific encoders whose outputs are fused, versus one encoder over all channels; channel selection or attention weights within one encoder and separate encoders per recording modality do not count. Counts: 7,345 unique studies slot-filled; 688 unique keyword matches for the population. Usual design: one encoder over all channels or voxels, 32 of 32 prior studies (keyword match, references removed); region-specific encoders fused into one decoder, 0 of 32. Read in full: Tang et al. [[4]](#ref-4) (prior; separate decoders per cortical network, not fused). Known-item recall: 6 of 6 known fMRI language-decoding studies found (1.0).

**M02 / future-word-auxiliary-target-brain-to-text.** Inclusion rule: same population; design compared: a training-only loss that makes a brain-signal branch predict words after the current time step or window, versus no such target; a language model's next-word prediction over decoded text does not count; training-only targets on concurrent speech features are recorded as the closest design. Counts: 31 unique studies slot-filled; 688 unique keyword matches for the population; 24 main-text keyword matches for future-word terms over the whole collection, none a brain-signal decoder apart from the target. Usual design: no future-word target, 32 of 32 prior studies (keyword match, 4 studies with matches inspected); training-only targets on concurrent speech features, 2 of 32. Read in full: Makin et al. [[5]](#ref-5) and Brain2Char [[6]](#ref-6) (prior). Known-item recall: 6 of 6 (1.0).

**Standing check.** Studies in the population that cite the split of Yin et al. [[7]](#ref-7): the target and one [later] retrieval study with a different task; no later study reports BLEU on the Narratives leakage-free split or on LeBel 20 s windows. The Narratives tables of arXiv v1 (2024-05) carry the same values as the ACL version.

## References

Numbered by first citation. BibTeX in the same order and keys: [language-reconstruction-with-brain-predictive-coding-from-fmri-data.bib](language-reconstruction-with-brain-predictive-coding-from-fmri-data.bib).

1. <a id="ref-1"></a>Yin, C., Ye, Z., Li, P. “Language Reconstruction with Brain Predictive Coding from fMRI Data.” *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2026, 20720–20743. doi:[10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949). arXiv:[2405.11597](https://arxiv.org/abs/2405.11597). arXiv v1 2024-05-19 [wiki: acl2026-pred-fmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl2026-pred-fmri/article.md)
2. <a id="ref-2"></a>Xi, N., Zhao, S., Wang, H., Liu, C., Qin, B., Liu, T. “UniCoRN: Unified Cognitive Signal ReconstructioN bridging cognitive signals and human language.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 13277–13291. doi:[10.18653/v1/2023.acl-long.741](https://doi.org/10.18653/v1/2023.acl-long.741). arXiv:[2307.05355](https://arxiv.org/abs/2307.05355).
3. <a id="ref-3"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-to-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350–5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
4. <a id="ref-4"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
5. <a id="ref-5"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575–582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md)
6. <a id="ref-6"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md)
7. <a id="ref-7"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). arXiv v1 titled "Data Contamination Issues in Brain-to-Text Decoding"; values from v4 [concurrent] [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
