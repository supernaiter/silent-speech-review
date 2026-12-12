# BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models

Huang, W., Ma, K., Xie, T., Wang, H. · arXiv preprint 2024 (later version in ICASSP 2025) · [arXiv:2406.07584](https://arxiv.org/abs/2406.07584) · [doi:10.1109/ICASSP49660.2025.10889434](https://doi.org/10.1109/ICASSP49660.2025.10889434)

## Verdict

On NSD captioning, BrainChat's subject-1 METEOR of 15.5 (percent) was below the 16.9 its own Table II copies for the earlier UniBrain [[1]](#ref-1) [[2]](#ref-2), and today Ye et al. reach METEOR 20.71 and BLEU-4 21.92 on subject 1 against BrainChat's 15.5 and 12.4, or 14.30 and 10.70 as that paper lists it, with the scorer not shown to be the same [[3]](#ref-3)<!--calc-->. The state-of-the-art claim (Abstract) rests on ROUGE-L and on a 2-way CLIP score of the fMRI embedding, not the caption (§IV-D). The changed decoder, trained against image and text embeddings with a caption loss, is standard: two of nine earlier caption decoders already used both targets (Appendix), and the image arm shows no measurable gain (Table V). The question-answering output is standard: the paper claims it "for the first time" (Abstract), but three earlier decoders from one group already answered visual questions from fMRI of viewed images (Appendix) [[4]](#ref-4) [[5]](#ref-5), and BrainChat's accuracy of 0.385 to 0.417 across ten settings has no question-only reference (Table IV).

## Against the field, component by component

### M06 Decoder: image and text targets with a caption loss

**Usual approach:** five of nine earlier fMRI caption decoders of viewed images map activity into one pretrained feature space; two, SDRecon and UniBrain, train against image and text targets together (Appendix). BrainChat takes the second route with CoCa targets (Fig. 2).

**State of the art:** in 2025, Ye et al. reach METEOR 20.71 and BLEU-4 21.92 (percent) on NSD subject 1 [[3]](#ref-3) [later], against BrainChat's 15.5 and 12.4 on the same scale (Table III), a gap of 5.2 METEOR and 9.5 BLEU-4 points, or 6.4 and 11.2 against the BrainChat row listed there<!--calc-->.

UniBrain already conditioned captions on fMRI-derived image and text conditions [[2]](#ref-2). Dropping the fMRI-image loss (Table V, ID 7) moves BLEU-4 from 0.124 to 0.119, while METEOR rises from 0.155 to 0.157 and CIDEr from 0.307 to 0.314. With no spread reported, the six metrics the full model wins (§IV-G) do not separate the settings. Verdict: standard.

### M08 Output: answers to questions about the viewed image

**Usual approach:** 10 of 14 earlier fMRI decoders of viewed images output a caption and take no question (Appendix), for example DC-LDM's phrases and short sentences [[6]](#ref-6). Three, from one group, already answered visual questions from such fMRI: free-form VQA in 2020 [[4]](#ref-4), a multi-subject version [[7]](#ref-7), and brain-specific attention in 2023 [[5]](#ref-5).

**State of the art:** in 2025, MindLLM reports 52.14% VQA-v2 accuracy from subject-1 fMRI on its own test split, with a BrainChat baseline at 40.02% in the same table (Table 2) [[8]](#ref-8) [later].

BrainChat moves the task to NSD and VQA v2 questions, but the output is not new (Appendix), and on MindLLM's test it sits 12 points below the best system<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | NSD: viewing COCO natural images | Viewing natural images in NSD | – | standard |
| M02 Training-only supervision | COCO captions, CoCa embeddings, VQA answers | Reference captions of the viewed image | – | standard |
| M03 Training and adaptation | Masked brain modelling on HCP and NSD, then contrastive and caption losses | Pretrained encoder, then supervised mapping | – | standard |
| M04 Use-time action | Passive viewing | Passive viewing | – | standard |
| M05 Sensors | 7T fMRI, NSD subject 1, 15,724 voxels | NSD visual-cortex voxels, one to four subjects | – | standard |
| M06 Processing and decoding | fMRI encoder aligned to CoCa image and text embeddings, caption loss | One pretrained feature space, then a caption generator (5) | Ye et al. 2025: METEOR 20.71, BLEU-4 21.92 (percent), NSD subject 1 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | No separate language model at use time | Trained decoder or pretrained language model | – | standard |
| M08 Output | Captions and answers to VQA questions | Caption or description only (10) | MindLLM 2025: 52.14% VQA-v2 accuracy, subject 1, its own test split [[8]](#ref-8) | standard |
| M09 Confirmation | None (offline) | None (offline) | – | not applicable |
| M10 Correction | None (offline) | None (offline) | – | not applicable |
| M11 Reference construction | COCO captions and VQA v2 answers | Dataset captions | – | standard |
| M12 Evaluation | One subject; no spread; no question-only control | Per-subject scores against prior rows | – | not reported |
| M13 Device and cost | Offline, 7T scanner | Offline | – | not applicable |

## Where the claims outrun the evidence

- **"For the first time" (Abstract, §II).** The claim fails against three earlier question-answering decoders (Appendix); the paper cites the same group's caption work but not these.
- **Answers without a brain-free reference (Table IV).** Without pretraining, ID 5 halves captioning BLEU-4 against the default ID 7 (0.058 vs 0.124, Table III) while answer accuracy moves from 0.385 to 0.391, and ID 10 drops BLEU-4 to 0.090 while accuracy rises to 0.417, the pattern expected if answers come mostly from the question and the VQA answer prior<!--calc-->. The robustness reading (§IV-F) and the claim of using "both fMRI and question information" (§IV-E) need a question-only or shuffled-fMRI score.
- **Generation or classification (§III, §IV-E).** §III generates answers autoregressively; §IV-E uses a linear classifier on the decoder output.
- **The high-level metric (§IV-D, Table II).** The 2-way CLIP score compares the fMRI embedding with text embeddings, which the contrastive loss trains, so 91.363 against the [concurrent] MindEye2's 63.8 [[9]](#ref-9) does not compare captions. The stated "27.6% improvement" is a 27.6-point difference, about 43% relative<!--calc-->.
- **Mixed scorers (Table II, §IV-D).** BrainChat's ROUGE-L (0.476) is above its ROUGE-1 (0.300) while UniBrain's is below (0.222 vs 0.245), so the two rows were scored differently and the ROUGE-L lead is not like-for-like<!--calc-->.
- **Limited data (§IV-G).** The fMRI-text setting keeps the same fMRI data, so it does not test "limited fMRI data".
- **Spread (§IV-D).** The promised variance of five repeated evaluations is absent. Two later papers list BrainChat at BLEU-4 10.70 and METEOR 14.30 [[8]](#ref-8) [[3]](#ref-3), below this version's 0.124 and 0.155.

## What the field needs next

- M12: question-only and shuffled-fMRI baselines for every fMRI question-answering result, per question type.
- M08: balanced question sets where the question alone does not give the answer.
- M06: an image-target ablation with repeated runs and more subjects.

## Questions for the authors

- What accuracy does the decoder reach with shuffled or zeroed fMRI, and what does a question-only model reach?
- Was Table IV produced by generation or by the linear classifier, over how many answer classes, with exact-match or VQA soft accuracy?
- Were the UniBrain and MindEye2 rows in Table II rescored with your scorer or copied, and for which subjects?

## Appendix: literature search

**M06, fMRI caption decoders of viewed images (fmri-viewed-image-caption-decoder-modality-fusion).** Inclusion rule: fMRI decoders whose output is free text describing viewed natural images, scored against reference descriptions, first public before 2023-12-10 (target first public 2024-06-10; [concurrent] 2023-12-10 to 2024-12-10); language-stimulus decoders, retrieval without generated text, image reconstruction, EEG, MEG and intracranial decoders, reviews and datasets excluded; versions merged; caption decoders the target cites screened by the same rule. Counts: 7,345 unique studies slot-filled for the decoder component; 15 unique studies by pattern match on study records. Prior population: 9 unique studies (Takada 2020, DC-LDM 2021, Huang 2021, Zhang 2022, SDRecon 2022, BrainCap 2023, UniBrain 2023, MindGPT 2023, OneLLM 2023-12-06), 1 in the collection. Designs (confirmed, unique studies): one pretrained feature space then a caption generator 5; image and text targets together 2; trained encoder-decoder without a pretrained target 1; router over projection experts 1. Read at the passage that states the design or value: [[2]](#ref-2); state of the art: [[3]](#ref-3), [[8]](#ref-8). Known-item recall 1.0 (1 of 1 seed).

**M08, question answering from fMRI of viewed images (fmri-viewed-image-question-answering).** Inclusion rule: fMRI decoders of activity evoked by viewed natural images whose output is language (generated or retrieved captions, descriptions, or answers to questions), first public before 2023-12-10; image reconstruction and category or feature decoding, language-stimulus decoders, EEG, MEG and intracranial decoders, yes/no communication by mental tasks, reviews and datasets excluded; versions merged; every decoder the target cites, and the earlier papers of the group behind its caption reference by Takada, screened. Counts: 3,268 unique studies slot-filled for the output component; 15 unique studies by pattern match on study records; keyword matches (main text, whole collection) for question answering or VQA near fMRI or brain-activity terms: 5 unique studies, 4 besides the target, all read at the matching passage, none with the same design. Decisions: 14 prior included, 6 [concurrent], 6 [later], 3 merged, 13 excluded. Designs among the 14 prior (confirmed, unique studies): caption or description only 10; retrieved caption 1; answers to questions 3 (Takada ICIP 2020, Takada GCCE 2020, Shichida ICASSP 2023, none in the collection). Read at the passage that states the output: [[6]](#ref-6), [[2]](#ref-2), OneLLM; abstracts: [[4]](#ref-4), [[7]](#ref-7), [[5]](#ref-5). State of the art: [[8]](#ref-8). Known-item recall 1.0 (1 of 1 seed).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Huang, W., Ma, K., Xie, T., Wang, H. “BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models.” *arXiv preprint (later version: ICASSP 2025)*, 2024. doi:[10.1109/ICASSP49660.2025.10889434](https://doi.org/10.1109/ICASSP49660.2025.10889434). arXiv:[2406.07584](https://arxiv.org/abs/2406.07584). Target; arXiv:2406.07584v1, 2024-06-10. Later version: ICASSP 2025, "BrainChat: Interactive Semantic Information Decoding from fMRI Using Large-Scale Vision-Language Pretrained Models". [wiki: arxiv-2406.07584](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.07584/article.md)
2. <a id="ref-2"></a>Mai, W., Zhang, Z. “UniBrain: Unify Image Reconstruction and Captioning All in One Diffusion Model from Human Brain Activity.” *arXiv preprint*, 2023. arXiv:[2308.07428](https://arxiv.org/abs/2308.07428). Values as listed in the target's Table II.
3. <a id="ref-3"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026. doi:[10.48550/arXiv.2505.10356](https://doi.org/10.48550/arXiv.2505.10356). arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). NSD subject 1 results from the current version. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-the-multimodal-mind-generalizable-brain-to-text-translation-via-multimodal-alignment-and-adaptive-routing) [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
4. <a id="ref-4"></a>Takada, S., Togo, R., Ogawa, T., Haseyama, M. “Estimation of Visual Contents Based on Question Answering from Human Brain Activity.” *2020 IEEE International Conference on Image Processing (ICIP)*, 2020. doi:[10.1109/ICIP40778.2020.9191015](https://doi.org/10.1109/ICIP40778.2020.9191015). Prior.
5. <a id="ref-5"></a>Shichida, R., Togo, R., Maeda, K., Ogawa, T., Haseyama, M. “Estimation of Visual Contents from Human Brain Signals via VQA Based on Brain-Specific Attention.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096890](https://doi.org/10.1109/ICASSP49357.2023.10096890). Prior.
6. <a id="ref-6"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089-5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). Prior. [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md)
7. <a id="ref-7"></a>Takada, S., Togo, R., Ogawa, T., Haseyama, M. “Question Answering for Estimation of Seen Image Contents from Multi-subject fMRI Responses.” *2020 IEEE 9th Global Conference on Consumer Electronics (GCCE)*, 2020. doi:[10.1109/GCCE50665.2020.9291860](https://doi.org/10.1109/GCCE50665.2020.9291860). Prior.
8. <a id="ref-8"></a>Qiu, W., Huang, Z., Hu, H., Feng, A., Yan, Y., Ying, R. “MindLLM: A Subject-Agnostic and Versatile Model for fMRI-to-Text Decoding.” *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, 2025. arXiv:[2502.15786](https://arxiv.org/abs/2502.15786). [later]
9. <a id="ref-9"></a>Scotti, P. S., Tripathy, M., Villanueva, C. K. T., Kneeland, R., Chen, T., Narang, A., et al. “MindEye2: Shared-Subject Models Enable fMRI-To-Image With 1 Hour of Data.” *Proceedings of the 41st International Conference on Machine Learning (ICML 2024)*, 2024. arXiv:[2403.11207](https://arxiv.org/abs/2403.11207). Values as listed in the target's Table II. [concurrent]
