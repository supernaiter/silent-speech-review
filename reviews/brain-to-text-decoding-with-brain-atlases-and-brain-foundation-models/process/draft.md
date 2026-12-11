# Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models

Haruka Akama, Ryo Yoshida, Max Müller-Eberstein, Yohei Oseki. CMCL @ LREC 2026, 2026. [doi:10.63317/2g3i568sqo6p](https://doi.org/10.63317/2g3i568sqo6p)

## Verdict

At publication (2026-05) the paper's best Narratives score, 0.1282 BLEU-1 with a frozen GPT-2 small decoder (0.1276 for atlas region means alone) [[1]](#ref-1), stood below the 0.1375 that BrainLLM reported with Llama-2 7B on a random split of 28 participants [[2]](#ref-2), and it still does today; it beats BrainLLM's GPT-2 small run (0.1111), but on other splits and stories. The changed input stage (M06), 424 atlas region means instead of PCA, is ahead by design: none of 13 earlier fMRI language decoders feeds region means to the text generator (Appendix). Its gain is weaker than claimed: both PCA inputs score at or below the paper's brain-free controls, and with BrainLLM's projection warm-up the atlas lead over PCA-1000 shrinks to 0.0022 BLEU-1, not significant (Table 3)<!--calc-->. The frozen foundation encoder (M03) is standard and adds no measurable gain: 0.1282 against 0.1276, not significant (Table 1). The claim that expert-driven compression is "a more effective design choice" is not supported; what the paper shows is that region means let the smallest decoder use the brain signal without warm-up.

## Against the field, component by component

### M06 Signal processing: how voxels become the decoder input

**Usual approach:** 8 of 13 earlier fMRI language decoders feed selected voxels, most often the 10,000 cortical voxels with the best encoding performance [[3]](#ref-3), [[4]](#ref-4); only 1 of 13 uses PCA (BrainLLM [[2]](#ref-2)), so "prior work has primarily relied on" PCA (Sec. 1) describes the baseline, not the field (Appendix). The paper feeds the means of 424 AAL atlas regions.

**State of the art:** BrainLLM (2023; journal 2025), 0.1375 BLEU-1 on Narratives with Llama-2 7B, PCA input and warm-up [[2]](#ref-2); the atlas arm is 0.0099 lower on another split, then and today<!--calc-->.

No earlier fMRI text decoder uses region means as its input (Appendix). The closest priors are Brain2Word, which gives each of 333 atlas regions its own learned layer and measured the grouping at 0.8268 to 0.8336 pairwise accuracy on one validation subject, and Tang and Huth, who average 33 regions only to predict word rate [[5]](#ref-5), [[4]](#ref-4). The verdict is ahead by design.

The gain is smaller than the headline. Without warm-up, PCA-1000 (0.1092) and PCA-424 (0.1148) do not beat the language-model-only control (0.1154) or random input (0.1148) (Table 1), as the authors note for PCA-1000 (Sec. 6.1); the +16.9% is measured against an input with no measurable brain information. The fair margins are atlas over the brain-free control, 0.0122 BLEU-1 (10.6% relative), and over random input, 0.0128; the latter is about BrainLLM's 0.0106 over permuted brain input with Llama-2 7B, while BrainLLM's GPT-2 small run gained only 0.0012 [[2]](#ref-2)<!--calc-->. With warm-up, which BrainLLM found significant on Narratives, PCA-1000 reaches 0.1243 and the atlas 0.1265, with no significant difference (Table 3); the authors concede that alignment "can partially substitute for encoder quality" (App. A.2). Atlas means remove the need for warm-up; they are not shown to add information.

### M03 Training: frozen brain foundation encoder

**Usual approach:** none of the 13 earlier fMRI language decoders pre-trains its brain encoder without labels (Appendix), but EEG2Text did so for EEG by masked reconstruction [[6]](#ref-6). The paper adds a frozen encoder pre-trained on about 6,700 hours of non-linguistic fMRI [[7]](#ref-7).

**State of the art:** this paper (2026) is the one matched fMRI comparison among the decoders screened (Appendix): 0.1282 against 0.1276.

The null is informative: the encoder's 200-timepoint chunks include later story content, which the authors flag as leakage (Sec. 8), yet with warm-up it falls below the region means (0.1255 vs 0.1265, Table 3). Standard: the design has precedent and does not change the result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening, 5 Narratives stories, 27 subjects | Perceived speech | – | standard |
| M02 Training-only supervision | Next-segment stimulus text | Stimulus text | – | standard |
| M03 Training and adaptation | Frozen pre-trained fMRI encoder in one arm | No label-free pre-training, 13 of 13 prior fMRI decoders | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | 3T fMRI, TR 1.5 s | fMRI | – | standard |
| M06 Processing and decoding | 424 atlas ROI means | Selected voxels or a voxel subset, 8 of 13 prior fMRI decoders; PCA 1 of 13 | 0.1375 BLEU-1, Narratives, Llama-2 7B, random split [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | Frozen GPT-2 small | Pretrained language model | – | standard |
| M08 Output | Generated continuation | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Stimulus transcript | Stimulus transcript | – | standard |
| M12 Evaluation | Brain-free and random-input controls; one run per arm | Brain-free or permuted reference | – | standard |
| M13 Device and cost | Offline; 13M frozen encoder plus GPT-2 small | Offline | – | standard |

## Where the claims outrun the evidence

- "Establish expert-driven compression as a more effective design choice" (Sec. 1) rests on runs without warm-up, where neither PCA arm beats the brain-free controls (Table 1); with warm-up no difference is significant (Table 3, App. A.2).
- "Has not yet been investigated in prior work" (Sec. 3) is contradicted by Brain2Word's atlas ablation [[5]](#ref-5) and BrainLLM's PCA sizes from 500 to 4000 and single-region inputs [[2]](#ref-2).
- "Closely reproduce" (Sec. 8) sets a PCA-1000 run without warm-up (0.1092) against BrainLLM's GPT-2 small run with warm-up (0.1111) on another split; the authors' warm-up run (0.1243) exceeds it by 0.0132, so split and stories move the score more than the encoder<!--calc-->.
- One training run per arm and no subject-level variance (Sec. 8, conceded) leave the 0.0006 BLEU-1 between foundation encoder and atlas uninterpretable<!--calc-->.

## What the field needs next

- M06: compare atlas means with the field's default, the 10,000 best-predicted voxels (8 of 13, Appendix), which the paper never tests, and with PCA, warm-up on and off, over several seeds, scored as the margin over the brain-free control.
- M03: pre-train or fine-tune the foundation encoder on listening fMRI with causal windows.
- M07: repeat with Llama-2 7B, where BrainLLM gains most from brain input [[2]](#ref-2).

## Questions for the authors

- Which decoding rule and output length per TR produced Tables 1 and 3?
- Were models trained per subject or pooled across the 27 subjects?
- BrainLLM reports "a learning rate of 1 × 10−4 and a batch size of 8" [[2]](#ref-2); where do batch size 1 and learning rate 10−3 come from?

## Appendix: literature search

M06, topic fmri-text-decoder-voxel-feature-reduction. Inclusion rule: fMRI decoders of language stimuli whose output is multi-word language (generated word sequences, language-model candidates selected by a brain model, or sentence retrieval), versions merged. Design compared: how voxels become the decoder's input feature vector. Boundary: captioning of image- or video-evoked activity, EEG, MEG and intracranial decoders excluded; region subsets used only for analysis do not count; fMRI models outside language decoding that take atlas region means, such as the foundation encoder the target tests [[7]](#ref-7), are outside the population. Prior means first public before 2025-11; [concurrent] 2025-11 to 2026-11. Counts: 7345 slot-filled unique studies at this slot; 47 unique studies by keyword match on the fMRI language-decoding pattern, plus 39 by keyword match in the main text. After screening there are 13 prior decoders, each labelled at the passage stating its input (tier: confirmed): voxel selection or subset 8, learned encoder over the full volume 2, PCA 1, atlas-grouped voxels with learned per-region layers 1, not stated 1, atlas region means 0. One further 2025 decoder with unresolved month uses voxel-wise encoding models. Pereira et al. 2018, cited by the target, is not in the collection and is not classified. Read at the deciding passage: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0 (4 of 4).

M03, topic brain-encoder-self-supervised-pretraining-for-text-decoding. Inclusion rule: brain-signal language decoders; design compared: a brain encoder pre-trained without labels before supervised text decoding. For this review the population is the same 13 prior fMRI decoders, each checked by keyword match in the main text: 0 of 13 have the design. The topic table's all-signal counts: 1526 slot-filled unique studies, 688 by keyword match. Deciding prior across signals, read at the passage: [[6]](#ref-6) (2024-05). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models.bib](brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models.bib).

1. <a id="ref-1"></a>Akama, H., Yoshida, R., Müller-Eberstein, M., Oseki, Y. “Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models.” *Proceedings of the 15th Workshop on Cognitive Modeling and Computational Linguistics (CMCL) @ LREC 2026*, 2026, 124–144. doi:[10.63317/2g3i568sqo6p](https://doi.org/10.63317/2g3i568sqo6p). [wiki: cmcl-2026-akama-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmcl-2026-akama-brain2text/article.md)
2. <a id="ref-2"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8(1), 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). arXiv 2311.09889 (BrainLLM: Generative Language Decoding from Brain Recordings); values from arXiv v6 [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
3. <a id="ref-3"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
4. <a id="ref-4"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35, 1023–1032. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md)
5. <a id="ref-5"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824–1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Caro, J. O., de Oliveira Fonseca, A. H., Rizvi, S. A., Rosati, M., Averill, C., Cross, J. L., et al. “BrainLM: A foundation model for brain activity recordings.” *The Twelfth International Conference on Learning Representations (ICLR)*, 2024. doi:[10.1101/2023.09.12.557460](https://doi.org/10.1101/2023.09.12.557460). bioRxiv 10.1101/2023.09.12.557460
