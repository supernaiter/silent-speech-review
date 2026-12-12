# A dual-channel language decoding from brain activity with progressive transfer training

Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., Li, C., Li, C., Zuo, Z., Chen, H. · Human Brain Mapping 2021 · [doi:10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603)

## Verdict

DC-LDM's headline, a five-subject mean Word2vec cosine similarity (WCS) of about 0.62 between decoded and annotator sentences (Fig. 10) [[1]](#ref-1), shares no measure with any other decoder: the two earlier fMRI caption generators used other data and metrics [[2]](#ref-2) [[3]](#ref-3), the dataset was never released, and today's best fMRI captioner reaches BLEU-4 22.45 on NSD, a different benchmark [[4]](#ref-4). The new component is the training schedule, which feeds training-only image features into the same language decoder and anneals their weight from 0.5 to 0; it is ahead by design, since neither earlier caption generator, nor any earlier decoder found by keyword search across every signal, trains this way (Appendix). Its gain is modest: about 0.62 against 0.58 for brain-only training, with no repeated runs (Fig. 8). The decoder is standard in bridging fMRI to text through an image pathway, but unlike both earlier systems it uses no outside image-caption knowledge: its image CNN sees 32 × 32 copies of the 2,500 training pictures (Sec. 2.3.1). The claim that earlier visual decoding produced only category tags (Sec. 1) omits sentence generation from fMRI in 2016 [[2]](#ref-2), and the choice of WCS as the best indicator rests on a normalisation that favours low-variance metrics (Sec. 3.2).

## Against the field, component by component

### M03 Training: image channel annealed out of the decoder input

**Usual approach:** both earlier fMRI caption generators fit the brain map separately to a fixed feature space, VGGNet image features [[2]](#ref-2) or a text latent space [[3]](#ref-3), and leave the caption generator untouched (Appendix); in other signals a training-only modality enters as a frozen teacher, as in lip reading distilled from ASR [[5]](#ref-5) [[6]](#ref-6). DC-LDM mixes image-encoder and brain-encoder outputs at the decoder input and moves the weight from 0.5 to 0 over the first 200 of 400 epochs, then tests on brain features alone (Sec. 2.5).

**State of the art:** no later fMRI caption decoder in the collection anneals an image input; the best today, BrainJanus (2026), reaches BLEU-4 22.45 on NSD [[4]](#ref-4) [later], on a scale that does not convert to WCS on private data.

None of the keyword hits across the collection anneals a paired input out of a shared decoder (Appendix). The schedule beats both fixed schedules in all five subjects: read from the bars, mean WCS is about 0.62 against 0.58 with the image weight held at 0 and 0.50 with it held at 0.5 (Fig. 8), a gain of about 0.04, or 7%, over brain-only training<!--calc-->. The authors credit the idea to progressive growing GANs (Sec. 4). Verdict: ahead by design. The gain comes from one split with no repeated runs, so its size against run-to-run spread is unknown.

### M06 Decoder: an image pathway with no outside knowledge

**Usual approach:** both earlier systems map fMRI into one fixed pretrained space and reuse a caption generator trained elsewhere, in Matsuo et al. on 168,000 image-caption pairs [[2]](#ref-2); Takada et al. call image-feature generation the conventional route (Abstract) [[3]](#ref-3). DC-LDM keeps the image bridge but trains every part from scratch on 2,500 images (Secs. 2.1, 2.3.1).

**State of the art:** the field kept the bridge and made it pretrained: of 14 fMRI caption decoders first public up to 2024-10, DC-LDM included, 9 map fMRI into one pretrained space before a caption generator (Appendix); BrainJanus (2026) reaches BLEU-4 22.45 on NSD [[4]](#ref-4) [later].

The cosine term aligning the two encoders adds about 0.02<!--calc--> to mean WCS (Fig. 7). Verdict: standard: the bridge matches earlier practice, and the effect of dropping outside caption knowledge is untested (Sec. 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing 2,750 ImageNet images | Passive viewing | – | standard |
| M02 Training-only supervision | Annotator sentences; image as training-only input | Reference captions | – | standard |
| M03 Training and adaptation | Image features annealed out of the decoder input over 200 epochs | Brain map fitted separately, fixed caption generator (2) | BrainJanus, BLEU-4 22.45, NSD (other benchmark) [[4]](#ref-4) | ahead |
| M04 Use-time action | Passive viewing | Passive viewing | – | standard |
| M05 Sensors | Six visual areas, 2,000 voxels each, 14 s | Visual-cortex voxels | – | standard |
| M06 Processing and decoding | Image and brain channels trained from scratch, cosine alignment | One fixed pretrained space, then a caption generator (2) | BrainJanus, BLEU-4 22.45, NSD [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Short sentences | Captions | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Five annotator sentences per image | Human captions | – | standard |
| M12 Evaluation | WCS vs training-text reference; five subjects | Captioning metrics | – | standard |
| M13 Device and cost | 278 M parameters; data not released | Offline system | – | not applicable |

## Where the claims outrun the evidence

- **WCS chosen by a biased normalisation.** Decoding scores are centred on the training-text reference and divided by its variance, not its standard deviation (Sec. 3.2), which inflates a low-spread metric by one over its standard deviation<!--calc-->. The conclusion that WCS is the best indicator (Abstract; Fig. 6) does not follow, and Figs. 7, 8 and 10 are all scored with it.
- **No external comparator.** No earlier decoder and no brain-free sentence generator is run on the data; decoded test text is compared only with training texts (Sec. 3.2).
- **Missed earlier work.** Sentence generation from fMRI of viewed scenes dates from 2016 [[2]](#ref-2) [[3]](#ref-3); Sec. 1 cites neither.
- **Split.** The 2,750 ImageNet images are split at random (Sec. 2.1) with no statement of category overlap, so sentences may reflect the category alone.

## What the field needs next

- M03: rerun the annealing schedule against a frozen-teacher distillation baseline and a two-stage regression baseline on a public dataset such as NSD, with several seeds.
- M06: test whether a pretrained image captioner as the image channel changes the transfer gain.
- M12: score against standard captioning metrics and a brain-free language baseline, so the result can be placed against other decoders.

## Questions for the authors

- How many ImageNet categories are in the 2,750 images, and do test categories appear in training?
- Was the F-score voxel selection fitted on training data only (Sec. 2.1)?
- What is the run-to-run spread of WCS for Strategies II and III?
- Why divide by the variance rather than the standard deviation of the baseline vector (Sec. 3.2)?

## Appendix: literature search

**M03, paired-modality input annealed out during decoder training (paired-modality-input-annealed-out-during-decoder-training).** Inclusion rule: fMRI decoders that generate free text describing viewed images or videos; prior = first public before 2021-01, [concurrent] 2021-01 to 2022-01, [later] after 2022-01 (target 2021-07); design compared: how a training-only paired stimulus enters training (brain map fitted separately to a fixed space; frozen teacher distillation; paired features blended into the decoder input with a weight annealed to zero); language-stimulus, retrieval-only, imagery-only, EEG, MEG and intracranial decoders, reviews and neuroscience studies excluded; versions merged; caption generators outside the collection added. Counts: 1,526 unique studies slot-filled for the training component; 32 unique studies by pattern match on study records, plus 3 more by keyword matches only; 44 candidates decided<!--calc-->: 2 prior included (both outside the collection: [[2]](#ref-2), merged with [[7]](#ref-7); [[3]](#ref-3)), 1 [concurrent] [[8]](#ref-8), 9 [later], 4 merged, 28 excluded. Designs among the 2 prior (confirmed, unique studies): fitted separately to a fixed space 2; annealed paired input 0. Cross-signal keyword matches (main text, whole collection): 6 and 8 hits for two term sets, none with the same design before the target. Read at the design passage: [[2]](#ref-2), [[3]](#ref-3) (abstract), [[5]](#ref-5), [[6]](#ref-6); state of the art [[4]](#ref-4). Known-item recall 1.0 (1 of 1 seed).

**M06, fMRI caption decoders of viewed images (fmri-viewed-image-caption-decoder-modality-fusion).** Inclusion rule as above for the population, design compared: the space the brain features are trained against. Counts: 7,345 unique studies slot-filled for the decoder component; 15 unique studies by pattern match on study records. At the target's date: 2 prior unique studies, both one fixed pretrained space then a caption generator. Topic table population (first public up to 2024-10, DC-LDM included, all others after it): 14 unique studies, 9 with one pretrained space then a caption generator (confirmed). State of the art [[4]](#ref-4). Known-item recall 1.0 (1 of 1 seed).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training.bib](a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training.bib).

1. <a id="ref-1"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089-5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). Target; published online 2021-07-27. [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md) [wiki: pmc-8449118-dualchanlang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8449118-dualchanlang/article.md)
2. <a id="ref-2"></a>Matsuo, E., Kobayashi, I., Nishimoto, S., Nishida, S., Asoh, H. “Generating Natural Language Descriptions for Semantic Representations of Human Brain Activity.” *Proceedings of the ACL 2016 Student Research Workshop*, 2016, 22-29. doi:[10.18653/v1/P16-3004](https://doi.org/10.18653/v1/P16-3004).
3. <a id="ref-3"></a>Takada, S., Togo, R., Ogawa, T., Haseyama, M. “Generation of Viewed Image Captions From Human Brain Activity Via Unsupervised Text Latent Space.” *2020 IEEE International Conference on Image Processing (ICIP)*, 2020, 2521-2525. doi:[10.1109/ICIP40778.2020.9191262](https://doi.org/10.1109/ICIP40778.2020.9191262).
4. <a id="ref-4"></a>Wu, H., Zhang, Q., Yao, Z., Sun, S., Zheng, Q., Liu, M., et al. “BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language.” *arXiv preprint*, 2026. arXiv:[2606.30319](https://arxiv.org/abs/2606.30319). [later] [wiki: arxiv-2606.30319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.30319/article.md)
5. <a id="ref-5"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34, 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *ICASSP 2020 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
7. <a id="ref-7"></a>Matsuo, E., Kobayashi, I., Nishimoto, S., Nishida, S., Asoh, H. “Describing Semantic Representations of Brain Activity Evoked by Visual Stimuli.” *arXiv preprint*, 2018. arXiv:[1802.02210](https://arxiv.org/abs/1802.02210).
8. <a id="ref-8"></a>Huang, W., Yan, H., Cheng, K., Wang, C., Li, J., Wang, Y., et al. “A neural decoding algorithm that generates language from visual activity evoked by natural images.” *Neural Networks*, 2021, 144, 90-100. doi:[10.1016/j.neunet.2021.08.006](https://doi.org/10.1016/j.neunet.2021.08.006). [concurrent]
