# Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing

Feihan Feng, Jingxin Nie. arXiv preprint, 2025. [arXiv:2503.22697](https://arxiv.org/abs/2503.22697)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive viewing of natural images | Passive viewing |  | ● Standard (NSD, four subjects.) |
| M02 Teacher signal | Embeddings of COCO captions as the regression target | Caption supervision |  | ● Standard (Text-only targets predate it (5 of 16).) |
| M03 Train / calibrate | Joint training across four subjects with subject tokens | Per-subject or cross-subject training |  | ● Standard (Encoder taken from UMBRAE.) |
| M04 Use-time act | Passive viewing | Passive viewing |  | ● Standard (Perception only.) |
| M05 Sensing | Higher-level visual cortex only (Wang atlas), 7T fMRI | Whole visual cortex input | 6 of 16 | ● Standard (Higher vs lower cortex compared since 2021 (2 of 13).) |
| M06 Decoding | fMRI to sentence embedding, then a trained embedding inverter (Vec2Text) | Vision or vision-language embedding bridge | 11 of 16 | ● Standard (Same route as DreamCatcher (2023); new only in the pretrained inverter.) |
| M07 Runtime aids | None | None |  | – Not applicable (No use-time vocabulary or rescoring.) |
| M08 Output | One sentence per image | One caption per image |  | ● Standard (Plus category and SHAP analyses.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Five COCO captions; image for CLIP-S; caption-embedding upper bound | COCO captions |  | ● Standard (BOLD5000 uses LLM-written captions.) |
| M12 Evaluation | Ten caption metrics on 1,000 images; no repeated runs; baselines from a 982-image table | Caption metrics on the shared images |  | ✕ Not reported (Run spread and test set of the baselines not given.) |
| M13 Hardware & limits | Offline, one GPU | Offline |  | – Not applicable (No device or latency claim.) |

</details>

## Verdict

At first public (March 2025) the decoder [[1]](#ref-1) stood below the best earlier caption decoder for NSD subject 1: its METEOR 21.56 trails MindEye2's 24.8 on the same 1,000 test images [[2]](#ref-2), and its BLEU-4 13.07 and CIDEr 47.84 trail UMBRAE's 17.17 and 53.87 [[3]](#ref-3), while its SPICE 14.01 and CLIP-S 69.14 beat every strictly earlier value (12.5 and 66.44); today [concurrent] work holds METEOR 29.1 [[4]](#ref-4) and BLEU-4 21.92 [[5]](#ref-5). Its text route (M06) is standard: DreamCatcher already inverted a predicted OpenAI caption embedding of NSD fMRI with a trained decoder in 2023 [[6]](#ref-6) (Appendix). With the baselines' input, the route gains 1.80 CLIP-S and 1.91 METEOR over UMBRAE and loses 4.76 BLEU-4 and 11.85 CIDEr<!--calc-->, so the state-of-the-art claim holds for embedding-based scores only. Restricting input to higher visual cortex (M05) is standard, and its "significant" 1.24 CLIP-S gain rests on one run per input set; in the first version that input set was chosen from the test comparison<!--calc-->. Decoding "without visual information" is not new: 5 of 16 earlier decoders trained on text-only targets (Appendix).

## Against the field, component by component

### M06 Decoding: sentence embedding inverted to text

**Usual approach:** 11 of 16 earlier text decoders of viewed scenes pass fMRI through a vision or vision-language embedding into a captioner or language model, as UMBRAE [[3]](#ref-3) and MindEye2 [[2]](#ref-2) do; the other 5 use text-only targets with language-model search [[7]](#ref-7), iterative masked-language optimisation [[8]](#ref-8), nearest-neighbour retrieval [[9]](#ref-9), a caption-trained decoder [[10]](#ref-10) or a trained embedding inverter [[6]](#ref-6). The paper predicts a text-embedding-ada-002 caption embedding and inverts it with a pretrained Vec2Text model in 20 correction steps (Sec. 2.2).

**State of the art:** The best strictly earlier METEOR on NSD subject 1 is MindEye2's 24.8 on 1,000 images (2024) [[2]](#ref-2); MindFormer's caption table, added in October 2024 and so [concurrent], reports METEOR 29.1 and SPICE 17.7 on 982 images [[4]](#ref-4), 7.54 and 3.69 points above the paper<!--calc-->. The paper's CLIP-S of 69.14 stays highest in UMBRAE's scoring ([concurrent] router 63.13 [[5]](#ref-5)).

Standard: the route is DreamCatcher's, a 1536-dimensional caption embedding predicted from NSD fMRI and decoded by a trained network [[6]](#ref-6); the paper swaps in a pretrained iterative inverter, shown once without a matched comparison. DreamCatcher's METEOR 0.323 on subject 1 has no stated test split and is not comparable; [concurrent] intracranial work on heard speech uses the same pair [[11]](#ref-11). With UMBRAE's encoder (Sec. 2.2), the All-ROIs row against UMBRAE gains on embedding scores and loses on n-gram scores, as the authors concede (Sec. 4). The upper-bound (CLIP-S 80.27) and linear RidgeCV (57.28) rows of Table 1 suggest that most of the gain comes from the nonlinear encoder; no row swaps the route on a fixed encoder.

### M05 Input: higher visual cortex only

**Usual approach:** 6 of 16 earlier decoders take the whole visual cortex mask, as the paper itself notes (Sec. 2.4); 2 of 16 already compared higher with lower visual cortex for text, and DC-LDM found in 2021 that text from higher visual cortex matched image descriptions better [[12]](#ref-12).

**State of the art:** The best strictly earlier subject-1 caption score, MindEye2's METEOR 24.8 in 2024, comes from whole-visual-cortex input [[2]](#ref-2).

Standard. VLDM found higher visual cortex level with the whole for text, 0.5293 against 0.5287 [[10]](#ref-10); neither prior is cited.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive viewing of natural images | Passive viewing | – | standard |
| M02 Training-only supervision | Embeddings of COCO captions as the regression target | Caption supervision | – | standard |
| M03 Training and adaptation | Joint training across four subjects with subject tokens | Per-subject or cross-subject training | – | standard |
| M04 Use-time action | Passive viewing | Passive viewing | – | standard |
| M05 Sensors | Higher-level visual cortex only (Wang atlas), 7T fMRI | Whole visual cortex input (6) | METEOR 24.8, NSD subject 1, whole visual cortex, 2024 [[2]](#ref-2) | standard |
| M06 Processing and decoding | fMRI to sentence embedding, then a trained embedding inverter (Vec2Text) | Vision or vision-language embedding bridge (11) | METEOR 24.8, NSD subject 1, 1,000 images, 2024 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One sentence per image | One caption per image | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Five COCO captions; image for CLIP-S; caption-embedding upper bound | COCO captions | – | standard |
| M12 Evaluation | Ten caption metrics on 1,000 images; no repeated runs; baselines from a 982-image table | Caption metrics on the shared images | – | not reported |
| M13 Device and cost | Offline, one GPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- The higher-ROI advantage is called significant (Sec. 3.1) with one model per input set and no test. Its 1.24 CLIP-S (1.8% relative) is below the 2.20-point spread across subjects (Table C.1) and near the 1.61-point change from 4 to 8 latent channels on validation (Appendix E)<!--calc-->.
- Table 1 mixes test sets: the baseline rows equal UMBRAE's 982-image table [[3]](#ref-3), the paper's rows use 1,000 images (Sec. 2.1), and no re-run is stated.
- The state-of-the-art claim (Abstract) omits MindEye2 [[2]](#ref-2), whose METEOR on the same 1,000 images is higher, and MindSemantix, cited in Sec. 1.
- The BOLD5000 replication of the ROI pattern (Sec. 3.2) rests on a decoder with BLEU-4 of 4e-6 for CSI1 and CLIP-S of 45.34 to 48.50 (Table C.1), trained on LLM-written captions, with no mismatched-caption baseline.
- Shapley values replace absent regions with the training-set mean (Sec. 2.6), a mean-filled input unlike any training sample, so attributions can reflect distribution shift; the authors flag only the parcellation (Sec. 4).

## What the field needs next

- M06: swap only the bridge, caption embedding plus inverter against image embedding plus captioner, on the same encoder, input and 982-image split, with several seeds.
- M05: choose the input region on held-out data and report the higher-versus-whole difference with its run spread.
- M12: report caption metrics, with their scorer, against a mismatched-caption baseline.

## Questions for the authors

- Were the baseline rows recomputed on your 1,000 images or copied from UMBRAE's 982-image table?
- How many training runs underlie Table 1, and what is the CLIP-S spread for each input set?
- How does the route compare with DreamCatcher's pipeline on the same split?
- What CLIP-S does a mismatched caption obtain on NSD and on BOLD5000?

## Appendix: literature search

**M06 / fmri-viewed-scene-text-decoder-representation.** Inclusion rule: decoders that generate or select text describing images or video from fMRI recorded during viewing, including a viewing test of a decoder trained on another modality; image reconstruction, stimulus-identity retrieval, voxel-selectivity captioning, listening-, reading-, imagery- and inner-speech-only decoders, surveys and non-decoding studies excluded; versions count once; decoders the target cites, and earlier decoders found through citations, that lie outside the collection are added. Index search over 7,388 unique studies: 28 unique studies by pattern match on the index text, plus 32 records found by a sentence pattern over the collection. After include/exclude decisions, 16 prior studies (6 in the collection; 10 outside it: SDRecon, Doerig et al., BrainCap, UniBrain, OneLLM, UMBRAE, MindSemantix, DreamCatcher, MindEye2, Neuro-Vision to Language), 2 [concurrent], 2 [later]. Design labels per study (confirmed, unique studies): vision or vision-language embedding bridge 11 of 16; text-only target or caption supervision without image features 5 of 16; trained inverter of a predicted sentence embedding 1 of 16 (DreamCatcher). Across all signals, keyword matches for the inverter name or embedding inversion find 2 studies in the collection, both after the target date. Read in full: [[8]](#ref-8), [[4]](#ref-4), [[10]](#ref-10) (deciding priors); [[5]](#ref-5), [[13]](#ref-13) (state of the art); UMBRAE [[3]](#ref-3), DreamCatcher [[6]](#ref-6), MindEye2 [[2]](#ref-2) and Neuro-Vision to Language [[14]](#ref-14) from arXiv.

**M05 / fmri-viewed-scene-text-decoder-voxel-selection.** Inclusion rule: the same population as the M06 topic. Pattern match on the index text: 28 unique studies; slot-filled 7,329 unique studies. Design labels per study (confirmed, unique studies): whole visual cortex input 6 of 16 (MindFormer and BrainChat read; SDRecon, OneLLM, BrainCap and UMBRAE as stated by the target); regions or networks compared for text output 4 of 16; higher against lower visual cortex for text 2 of 16. Read in full: [[12]](#ref-12), [[10]](#ref-10) (deciding priors); [[4]](#ref-4) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Feng, F., Nie, J. “Brain2Text Decoding Model Reveals the Neural Mechanisms of Visual Semantic Processing.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2503.22697](https://doi.org/10.48550/arXiv.2503.22697). arXiv:[2503.22697](https://arxiv.org/abs/2503.22697). Target. arXiv v1 2025-03-15 (titled 'From Eye to Mind: brain2text Decoding Reveals the Neural Mechanisms of Visual Semantic Processing'), v2 2025-10-10, v3 2026-06-08. [wiki: arxiv-2503.22697](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.22697/article.md)
2. <a id="ref-2"></a>Scotti, P. S., Tripathy, M., Torrico Villanueva, C. K., Kneeland, R., Chen, T., Narang, A., et al. “MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data.” *International Conference on Machine Learning (ICML)*, 2024. arXiv:[2403.11207](https://arxiv.org/abs/2403.11207). Prior; not cited by the target.
3. <a id="ref-3"></a>Xia, W., de Charette, R., Oztireli, C., Xue, J. “UMBRAE: Unified Multimodal Brain Decoding.” *European Conference on Computer Vision (ECCV)*, 2024. arXiv:[2404.07202](https://arxiv.org/abs/2404.07202). Prior; cited by the target.
4. <a id="ref-4"></a>Han, I., Lee, C., Lee, J., Ye, J. C. “MindFormer: Semantic Alignment of Multi-Subject fMRI for Brain Decoding.” *arXiv preprint*, 2024. arXiv:[2405.17720](https://arxiv.org/abs/2405.17720). First public 2024-05; the fMRI-to-text table and Changsun Lee were added in v2 (2024-10-06), within six months of the target, so the caption result is concurrent. Not cited by the target. [wiki: arxiv-2405.17720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.17720/article.md)
5. <a id="ref-5"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *arXiv preprint*, 2025. arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). Concurrent. [concurrent] [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
6. <a id="ref-6"></a>Chatterjee, S., Samanta, D. “DreamCatcher: Revealing the Language of the Brain with fMRI using GPT Embedding.” *arXiv preprint*, 2023. arXiv:[2306.10082](https://arxiv.org/abs/2306.10082). Prior; not cited by the target.
7. <a id="ref-7"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; silent-movie test of a decoder trained on stories. Not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
8. <a id="ref-8"></a>Horikawa, T. “Mind captioning: Evolving descriptive text of mental content from human brain activity.” *Science Advances*, 2025, 11(45), eadw1464. doi:[10.1126/sciadv.adw1464](https://doi.org/10.1126/sciadv.adw1464). Prior (bioRxiv 10.1101/2024.04.23.590673, April 2024); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mind-captioning-evolving-descriptive-text-of-mental-content-from-human-brain-activity) [wiki: doi-10.1101-2024.04.23.590673-mindcaption](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.04.23.590673-mindcaption/article.md) [wiki: doi-10.1126-sciadv.adw1464](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1126-sciadv.adw1464/article.md) [wiki: pmc-12588295-mindcap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12588295-mindcap/article.md)
9. <a id="ref-9"></a>Doerig, A., Kietzmann, T. C., Allen, E., Wu, Y., Naselaris, T., Kay, K., et al. “High-level visual representations in the human brain are aligned with large language models.” *Nature Machine Intelligence*, 2025, 7(8), 1220-1234. doi:[10.1038/s42256-025-01072-0](https://doi.org/10.1038/s42256-025-01072-0). arXiv:[2209.11737](https://arxiv.org/abs/2209.11737). Prior (arXiv 2209.11737, September 2022); cited by the target.
10. <a id="ref-10"></a>Huang, W., Yang, P., Tang, Y., Qin, F., Li, H., Wu, D., et al. “From Sight to Insight: A Multi-task Approach with the Visual Language Decoding Model.” *bioRxiv*, 2024. doi:[10.1101/2024.02.16.580578](https://doi.org/10.1101/2024.02.16.580578). Prior; not cited by the target. [wiki: doi-10.1101-2024.02.16.580578-vldm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.02.16.580578-vldm/article.md)
11. <a id="ref-11"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Interspeech 2025*, 2025, 2920-2924. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). arXiv:[2506.00381](https://arxiv.org/abs/2506.00381). Concurrent; intracranial EEG during listening, same text-embedding and inverter pair. [concurrent] [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md) [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md)
12. <a id="ref-12"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089-5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). Prior; not cited by the target. [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md)
13. <a id="ref-13"></a>Wu, H., Zhang, Q., Yao, Z., Sun, S., Zheng, Q., Liu, M., et al. “BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language.” *arXiv preprint*, 2026. arXiv:[2606.30319](https://arxiv.org/abs/2606.30319). Later. [later] [wiki: arxiv-2606.30319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.30319/article.md)
14. <a id="ref-14"></a>Shen, G., Zhao, D., He, X., Feng, L., Dong, Y., Wang, J., et al. “Neuro-Vision to Language: Enhancing Brain Recording-based Visual Reconstruction and Language Interaction.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. arXiv:[2404.19438](https://arxiv.org/abs/2404.19438). Prior; not cited by the target.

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
- [`components/M05/fmri-viewed-scene-text-decoder-voxel-selection.csv`](../../components/M05/fmri-viewed-scene-text-decoder-voxel-selection.csv): M05 topic "fmri-viewed-scene-text-decoder-voxel-selection", every candidate paper with its decision (7329 slot-filled, 28 pattern match, usual design in 6, 3 read in full)
- [`components/M06/fmri-viewed-scene-text-decoder-representation.csv`](../../components/M06/fmri-viewed-scene-text-decoder-representation.csv): M06 topic "fmri-viewed-scene-text-decoder-representation", every candidate paper with its decision (7345 slot-filled, 28 pattern match, usual design in 11, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
