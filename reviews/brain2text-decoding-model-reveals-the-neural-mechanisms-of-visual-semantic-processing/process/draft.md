# Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing

Feihan Feng, Jingxin Nie. arXiv preprint, 2025. [arXiv:2503.22697](https://arxiv.org/abs/2503.22697)

## Verdict

At first public (March 2025) the decoder [[1]](#ref-1) stood below the best earlier caption decoder for NSD subject 1: its METEOR 21.56 and SPICE 14.01 trail the 29.1 and 17.7 that MindFormer reported five months earlier on 982 shared images [[2]](#ref-2), and its BLEU-4 13.07 and CIDEr 47.84 trail UMBRAE's 17.17 and 53.87 [[3]](#ref-3); only its CLIP-S of 69.14 beats every earlier value in UMBRAE's scoring (66.10), and today MindFormer still holds METEOR and SPICE while BLEU-4 has risen to 22.45 [[4]](#ref-4). Its text route (M06) is ahead by design: inverting a predicted caption sentence embedding with a trained inverter, which none of 13 earlier text decoders of viewed scenes does (Appendix). With the baselines' input, the route gains 1.80 CLIP-S and 1.91 METEOR over UMBRAE and loses 4.76 BLEU-4 and 11.85 CIDEr<!--calc-->, so the state-of-the-art claim holds for embedding-based scores only. Restricting input to higher visual cortex (M05) is standard, and its "significant" 1.24 CLIP-S gain rests on one run per input set chosen on the test images<!--calc-->. Decoding "without visual information" is not new: 4 of 13 earlier decoders trained on text-only targets (Appendix).

## Against the field, component by component

### M06 Decoding: sentence embedding inverted to text

**Usual approach:** 9 of 13 earlier text decoders of viewed scenes pass fMRI through a vision or vision-language embedding into a captioner or language model, as UMBRAE [[3]](#ref-3) and MindFormer [[2]](#ref-2) do; the other 4 use text-only targets with language-model search [[5]](#ref-5), iterative masked-language optimisation [[6]](#ref-6), nearest-neighbour retrieval [[7]](#ref-7) or a caption-trained decoder [[8]](#ref-8). The paper predicts a text-embedding-ada-002 caption embedding and inverts it with a pretrained Vec2Text model in 20 correction steps (Sec. 2.2).

**State of the art:** On NSD subject 1, MindFormer (text table added October 2024) reports METEOR 29.1, SPICE 17.7 and CIDEr 63.4 on 982 images [[2]](#ref-2), 7.54 and 3.69 points above the paper on the first two<!--calc-->; BLEU-4 is highest in BrainJanus [later], 22.45 [[4]](#ref-4). The paper's CLIP-S of 69.14 remains the highest in UMBRAE's scoring, where the [concurrent] router reports 63.13 [[9]](#ref-9).

Ahead by design: the closest earlier designs, Horikawa's iterative search [[6]](#ref-6) and VLDM's caption-trained decoder [[8]](#ref-8), use no trained inverter; the only other neural decoder in the collection with the same pair is [concurrent] intracranial work on heard speech [[10]](#ref-10) (Appendix). The result side is weaker. The encoder is UMBRAE's (Sec. 2.2), so the All-ROIs row against UMBRAE is the cleanest test of the route: small gains on embedding scores, losses on n-gram scores, as the authors concede (Sec. 4). The upper-bound (CLIP-S 80.27) and linear RidgeCV (57.28) rows of Table 1 put most of the gain in the nonlinear encoder, not the text route.

### M05 Input: higher visual cortex only

**Usual approach:** 6 of 13 earlier decoders take the whole visual cortex mask, as the paper itself notes (Sec. 2.4); 2 of 13 already compared higher with lower visual cortex for text, and DC-LDM found in 2021 that text from higher visual cortex matched image descriptions better [[11]](#ref-11).

**State of the art:** The best subject-1 caption scores, MindFormer's METEOR 29.1 in 2024, come from whole-visual-cortex input [[2]](#ref-2).

Standard. VLDM found higher visual cortex level with the whole visual cortex for text, 0.5293 against 0.5287 [[8]](#ref-8); neither prior is cited.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive viewing of natural images | Passive viewing | – | standard |
| M02 Training-only supervision | Embeddings of COCO captions as the regression target | Caption supervision | – | standard |
| M03 Training and adaptation | Joint training across four subjects with subject tokens | Per-subject or cross-subject training | – | standard |
| M04 Use-time action | Passive viewing | Passive viewing | – | standard |
| M05 Sensors | Higher-level visual cortex only (Wang atlas), 7T fMRI | Whole visual cortex input (6) | METEOR 29.1, NSD subject 1, whole visual cortex, 2024 [[2]](#ref-2) | standard |
| M06 Processing and decoding | fMRI to sentence embedding, then a trained embedding inverter (Vec2Text) | Vision or vision-language embedding bridge (9) | METEOR 29.1, SPICE 17.7, NSD subject 1, 2024 [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One sentence per image | One caption per image | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Five COCO captions; image for CLIP-S; caption-embedding upper bound | COCO captions | – | standard |
| M12 Evaluation | Ten caption metrics on 1,000 images; no repeated runs; baselines from a 982-image table | Caption metrics on the shared images | – | not reported |
| M13 Device and cost | Offline, one GPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- The higher-ROI advantage is called significant (Sec. 3.1) with one model per input set and no test. Its 1.24 CLIP-S (1.8% relative) is below the 2.20-point spread across subjects (Table C.1) and near the 1.61-point change from 4 to 8 latent channels on validation (Appendix E)<!--calc-->. In v1 the input set was chosen from this test comparison (v1 Results).
- Table 1 mixes test sets: the baseline rows equal UMBRAE's 982-image table [[3]](#ref-3), the paper's rows use 1,000 images (Sec. 2.1), and no re-run is stated.
- The state-of-the-art claim (Abstract) omits MindFormer [[2]](#ref-2) and MindSemantix, the latter cited in Sec. 1.
- The BOLD5000 replication of the ROI pattern (Sec. 3.2) rests on a decoder trained on LLM-written captions with BLEU-4 of 4e-6 for CSI1 and CLIP-S of 45.34 to 48.50 (Table C.1), with no mismatched-caption baseline.
- Shapley values replace absent regions with the training-set mean (Sec. 2.6), an input the encoder was not trained on; the authors flag only the parcellation (Sec. 4).

## What the field needs next

- M06: swap only the bridge, caption embedding plus inverter against image embedding plus captioner, on the same encoder, input and 982-image split, with several seeds.
- M05: choose the input region on held-out data and report the higher-versus-whole difference with its run spread.
- M12: report caption metrics against a mismatched-caption baseline on the standard 982-image split.

## Questions for the authors

- Were the SDRecon, OneLLM, BrainCap and UMBRAE rows recomputed on your 1,000 images or copied from a 982-image table?
- How many training runs underlie Table 1, and what is the CLIP-S spread for each input set?
- In v1, which data selected the input region and the hyperparameters?
- What CLIP-S does a mismatched caption obtain on NSD and on BOLD5000?

## Appendix: literature search

**M06 / fmri-viewed-scene-text-decoder-representation.** Inclusion rule: decoders that generate or select text describing images or video from fMRI recorded during viewing, including a viewing test of a decoder trained on another modality; image reconstruction, stimulus-identity retrieval, voxel-selectivity captioning, listening-, reading-, imagery- and inner-speech-only decoders, surveys and non-decoding studies excluded; versions count once; decoders the target cites that lie outside the collection are added. Index search over 7,388 unique studies: 28 unique studies by pattern match on the index text, plus 32 records found by a sentence pattern over the collection. After include/exclude decisions, 13 prior studies (6 in the collection, 7 cited by the target: SDRecon, Doerig et al., BrainCap, UniBrain, OneLLM, UMBRAE, MindSemantix), 2 [concurrent], 2 [later]. Design labels per study (confirmed, unique studies): vision or vision-language embedding bridge 9 of 13; text-only target or caption supervision without image features 4 of 13; trained inverter of a predicted sentence embedding 0 of 13. Across all signals, keyword matches for the inverter name or embedding inversion find 2 studies, both after the target date. Read in full: [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8) (deciding priors); [[9]](#ref-9), [[4]](#ref-4) (state of the art); UMBRAE [[3]](#ref-3) from its arXiv v1.

**M05 / fmri-viewed-scene-text-decoder-voxel-selection.** Inclusion rule: the same population as the M06 topic. Pattern match on the index text: 28 unique studies; slot-filled 7,329 unique studies. Design labels per study (confirmed, unique studies): whole visual cortex input 6 of 13 (MindFormer and BrainChat read; SDRecon, OneLLM, BrainCap and UMBRAE as stated by the target); regions or networks compared for text output 4 of 13; higher against lower visual cortex for text 2 of 13. Read in full: [[11]](#ref-11), [[8]](#ref-8) (deciding priors); [[2]](#ref-2) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [brain2text-decoding-model-reveals-the-neural-mechanisms-of-visual-semantic-processing.bib](brain2text-decoding-model-reveals-the-neural-mechanisms-of-visual-semantic-processing.bib).

1. <a id="ref-1"></a>Feng, F., Nie, J. “Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2503.22697](https://doi.org/10.48550/arXiv.2503.22697). arXiv:[2503.22697](https://arxiv.org/abs/2503.22697). Target. arXiv v1 2025-03-15, v2 2025-10-10, v3 2026-06-08. [wiki: arxiv-2503.22697](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.22697/article.md)
2. <a id="ref-2"></a>Han, I., Lee, C., Lee, J., Ye, J. C. “MindFormer: Semantic Alignment of Multi-Subject fMRI for Brain Decoding.” *arXiv preprint*, 2024. arXiv:[2405.17720](https://arxiv.org/abs/2405.17720). Prior; v1 (2024-05-28) had a different title and three authors; the fMRI-to-text table and Changsun Lee were added in v2 (2024-10-06). Not cited by the target. [wiki: arxiv-2405.17720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.17720/article.md)
3. <a id="ref-3"></a>Xia, W., de Charette, R., Oztireli, C., Xue, J. “UMBRAE: Unified Multimodal Brain Decoding.” *European Conference on Computer Vision (ECCV)*, 2024. arXiv:[2404.07202](https://arxiv.org/abs/2404.07202). Prior; cited by the target.
4. <a id="ref-4"></a>Wu, H., Zhang, Q., Yao, Z., Sun, S., Zheng, Q., Liu, M., et al. “BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language.” *arXiv preprint*, 2026. arXiv:[2606.30319](https://arxiv.org/abs/2606.30319). Later. [later] [wiki: arxiv-2606.30319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.30319/article.md)
5. <a id="ref-5"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; silent-movie test of a decoder trained on stories. Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
6. <a id="ref-6"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45), eadw1464. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). Prior (bioRxiv 10.1101/2024.04.23.590673, April 2024); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mind-captioning-evolving-descriptive-text-of-mental-content-from-human-brain-activity) [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md) [wiki: pmc-12588295-mindcap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588295-mindcap/article.md)
7. <a id="ref-7"></a>Doerig, A., Kietzmann, T. C., Allen, E., Wu, Y., Naselaris, T., Kay, K., et al. “High-level visual representations in the human brain are aligned with large language models.” *Nature Machine Intelligence*, 2025, 7(8), 1220-1234. arXiv:[2209.11737](https://arxiv.org/abs/2209.11737). Prior (arXiv 2209.11737, September 2022); cited by the target.
8. <a id="ref-8"></a>Huang, W., Yang, P., Tang, Y., Qin, F., Li, H., Wu, D., et al. “From Sight to Insight: A Multi-task Approach with the Visual Language Decoding Model.” *bioRxiv*, 2024. doi:[10.1101/2024.02.16.580578](https://doi.org/10.1101/2024.02.16.580578). Prior; not cited by the target. [wiki: doi-10.1101-2024.02.16.580578-vldm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.02.16.580578-vldm/article.md)
9. <a id="ref-9"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *arXiv preprint*, 2025. arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). Concurrent. [concurrent] [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
10. <a id="ref-10"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Interspeech 2025*, 2025, 2920-2924. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). arXiv:[2506.00381](https://arxiv.org/abs/2506.00381). Concurrent; intracranial EEG during listening, same text-embedding and inverter pair. [concurrent] [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md) [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md)
11. <a id="ref-11"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089-5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). Prior; not cited by the target. [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md)
