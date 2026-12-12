# A dual-channel language decoding from brain activity with progressive transfer training

Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., Li, C., Li, C., Zuo, Z., Chen, H. · Human Brain Mapping 2021 · [doi:10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Viewing 2,750 ImageNet images | Passive viewing |  | ● Standard (As in earlier caption work.) |
| M02 Teacher signal | Annotator sentences; image as training-only input | Reference captions |  | ● Standard (See M03.) |
| M03 Train / calibrate | Image features annealed out of the decoder input over 200 epochs | Brain map fitted separately, fixed caption generator | 2 of 2 | ● Standard (Scheduled form of a hard encoder swap and of mixed-modality training; about 0.62 vs 0.58 WCS, no repeated runs.) |
| M04 Use-time act | Passive viewing | Passive viewing |  | ● Standard (Perception only.) |
| M05 Sensing | Six visual areas, 2,000 voxels each, 14 s | Visual-cortex voxels |  | ● Standard (Selection data not stated.) |
| M06 Decoding | Image and brain channels trained from scratch, cosine alignment | One fixed pretrained space, then a caption generator | 2 of 2 | ● Standard (No outside caption knowledge.) |
| M07 Runtime aids | None | None |  | ● Standard (–) |
| M08 Output | Short sentences | Captions |  | ● Standard (Existed since 2016.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | Offline | Offline |  | – Not applicable (–) |
| M11 Eval reference | Five annotator sentences per image | Human captions |  | ● Standard (Not released.) |
| M12 Evaluation | WCS vs training-text reference; five subjects | Captioning metrics |  | ● Standard (WCS chosen by a biased normalisation.) |
| M13 Hardware & limits | 278 M parameters; data not released | Offline system |  | – Not applicable (–) |

</details>

## Verdict

DC-LDM's headline, a five-subject mean Word2vec cosine similarity (WCS) of about 0.62 between decoded and annotator sentences (Fig. 10), set against a training-text reference shown only as histograms (Fig. 5) [[1]](#ref-1), has no numeric counterpart on a shared measure: the two earlier fMRI caption generators used other data and metrics [[2]](#ref-2) [[3]](#ref-3), the data were not released with the paper (Data availability), and the best fMRI captioner found today reaches BLEU-4 22.45 against COCO captions on NSD (Table 2) [[4]](#ref-4). The changed training schedule feeds training-only image features into the same language decoder and anneals their weight from 0.5 to 0; it is standard, a scheduled version of Matsuo et al.'s hard swap from image to brain encoder [[2]](#ref-2) and of the mixed-modality and scheduled-sampling training already used in lip reading [[5]](#ref-5). It beats holding the image weight at 0 in all five subjects, about 0.62 against 0.58, significant by the authors' paired t test but with no repeated runs (Fig. 8; Sec. 3.4). The decoder's image bridge is standard, but unlike both earlier systems it uses no outside image-caption knowledge: its image CNN sees 32 × 32 copies of the 2,500 training pictures (Sec. 2.3.1). The claim that earlier visual decoding produced only category tags (Sec. 1) omits sentence generation from fMRI in 2016 [[2]](#ref-2).

## Against the field, component by component

### M03 Training: image channel annealed out of the decoder input

**Usual approach:** both earlier fMRI caption generators fit the brain map separately to a fixed feature space, VGGNet image features [[2]](#ref-2) or a text latent space [[3]](#ref-3) (Appendix). Matsuo et al. train the captioner on images and then replace its image encoder with the brain map [[2]](#ref-2). DC-LDM makes that hand-over gradual: it mixes image-encoder and brain-encoder outputs at the decoder input, moves the image weight from 0.5 to 0 over the first 200 of 400 epochs, and tests on brain features alone (Sec. 2.5).

**State of the art:** no later fMRI caption decoder in the population anneals an image input; BrainJanus (2026) reaches BLEU-4 22.45 against COCO captions on NSD (Table 2) [[4]](#ref-4) [later].

WLAS fed one shared decoder audio, lips or both, chosen at random per training example, and raised a scheduled-sampling probability in steps from 0 to 0.25 [[5]](#ref-5); the authors credit progressive growing GANs (Sec. 4). The same group's [concurrent] PT-LDM, a "progressive transfer" model with an image encoder, an fMRI encoder and a language decoder, shares the idea [[6]](#ref-6). Read from the bars, the schedule gives mean WCS about 0.62 against 0.58 with the image weight held at 0 and 0.50 with it held at 0.5 (Fig. 8), a gain of about 0.04, or 7%, over the zero-weight run<!--calc-->. Verdict: standard. The exact blend has no earlier match among the studies screened (Appendix), but it schedules known designs, and its gain is small and shown on one split.

### M06 Decoder: an image pathway with no outside knowledge

**Usual approach:** both earlier systems map fMRI into one fixed pretrained space and reuse a caption generator trained elsewhere, in Matsuo et al. on 168,000 image-caption pairs [[2]](#ref-2); Takada et al. call image-feature generation the conventional route (Abstract) [[3]](#ref-3). DC-LDM keeps the image bridge but trains every part from scratch on 2,500 images (Secs. 2.1, 2.3.1).

**State of the art:** the field kept the bridge and made it pretrained: of 14 fMRI caption decoders first public up to 2024-10, DC-LDM included, 9 map fMRI into one pretrained space before a caption generator (Appendix); BrainJanus (2026) reaches BLEU-4 22.45 on NSD under the conditions above [[4]](#ref-4) [later].

The cosine term aligning the two encoders adds about 0.02<!--calc--> to mean WCS (Fig. 7), with the authors' paired t test at p < .05 (Sec. 3.3). Verdict: standard: the bridge matches earlier practice, and the effect of dropping outside caption knowledge is untested (Sec. 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Viewing 2,750 ImageNet images | Passive viewing | – | standard |
| M02 Training-only supervision | Annotator sentences; image as training-only input | Reference captions | – | standard |
| M03 Training and adaptation | Image features annealed out of the decoder input over 200 epochs | Brain map fitted separately, fixed caption generator (2) | – | standard |
| M04 Use-time action | Passive viewing | Passive viewing | – | standard |
| M05 Sensors | Six visual areas, 2,000 voxels each, 14 s | Visual-cortex voxels | – | standard |
| M06 Processing and decoding | Image and brain channels trained from scratch, cosine alignment | One fixed pretrained space, then a caption generator (2) | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Short sentences | Captions | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Five annotator sentences per image | Human captions | – | standard |
| M12 Evaluation | WCS vs training-text reference; five subjects | Captioning metrics | – | standard |
| M13 Device and cost | 278 M parameters; data not released | Offline system | – | not applicable |

## Where the claims outrun the evidence

- **WCS as the best indicator.** The authors choose WCS from the frequency histograms (Fig. 5; Sec. 4). The confirming comparison divides by the variance rather than the standard deviation (Sec. 3.2), so its ranking across metrics is not scale-free<!--calc-->, and separation from a training-text reference does not by itself show that a metric tracks description quality.
- **No external comparator.** No earlier decoder and no brain-free sentence generator is run on the data; decoded test text is compared only with training texts (Sec. 3.2).
- **Missed earlier work.** Sentence generation from fMRI of viewed scenes dates from 2016 [[2]](#ref-2) [[3]](#ref-3); Sec. 1 cites neither.
- **Split.** The 2,750 ImageNet images are split at random (Sec. 2.1) with no statement of category overlap, so sentences may reflect the category alone.

## What the field needs next

- M03: rerun the annealing schedule against Matsuo-style two-stage training and a random per-example modality mix on a public dataset such as NSD, with several seeds.
- M06: test whether a pretrained image captioner as the image channel changes the transfer gain.
- M12: score against standard captioning metrics and a brain-free language baseline, so the result can be placed against other decoders.

## Questions for the authors

- How many ImageNet categories are in the 2,750 images, and do test categories appear in training?
- Was the F-score voxel selection fitted on training data only (Sec. 2.1)?
- What is the run-to-run spread of WCS for Strategies II and III?
- Why divide by the variance rather than the standard deviation of the baseline vector (Sec. 3.2)?

## Appendix: literature search

**M03, paired-modality input annealed out during decoder training (paired-modality-input-annealed-out-during-decoder-training).** Inclusion rule: fMRI decoders that generate free text describing viewed images or videos; prior = first public before 2021-01, [concurrent] 2021-01 to 2022-01, [later] after 2022-01 (target 2021-07); design compared: how a training-only paired stimulus enters training (brain map fitted separately to a fixed space, including a hard encoder swap; paired features blended into the decoder input with a weight annealed to zero); language-stimulus, retrieval-only, imagery-only, EEG, MEG and intracranial decoders, reviews and neuroscience studies excluded; versions merged; caption generators outside the collection added. Counts: 1,526 unique studies (slot-filled); 32 unique studies (pattern match on study records), plus 3 more by keyword matches only; 44 candidates decided<!--calc-->: 2 prior included (both outside the collection: [[2]](#ref-2), merged with [[7]](#ref-7); [[3]](#ref-3)), 1 [concurrent] [[6]](#ref-6), 9 [later], 4 merged, 28 excluded. Designs among the 2 prior (confirmed, unique studies): fitted separately to a fixed space 2 (one with a hard encoder swap); annealed paired input 0. Cross-signal keyword matches (main text, whole collection) for annealed or progressively removed paired inputs: 6 and 8 hits for two term sets, none with an annealed paired input before the target; for scheduled sampling or a teacher-forcing ratio: 19 hits, 5 unique studies first public by 2021, all annealing the decoder's own previous outputs, not a paired modality. Read at the design passage: [[2]](#ref-2), [[3]](#ref-3) (abstract), [[5]](#ref-5); state of the art [[4]](#ref-4). Known-item recall 1.0 (1 of 1).

**M06, fMRI caption decoders of viewed images (fmri-viewed-image-caption-decoder-modality-fusion).** Inclusion rule as above for the population, design compared: the space the brain features are trained against. Counts: 7,345 unique studies (slot-filled); 15 unique studies (pattern match on study records). At the target's date: 2 prior unique studies, both one fixed pretrained space then a caption generator. Topic table population (first public up to 2024-10, DC-LDM included, all others after it): 14 unique studies, 9 with one pretrained space then a caption generator (confirmed). State of the art [[4]](#ref-4). Known-item recall 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089-5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). Target; published online 2021-07-27. [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md) [wiki: pmc-8449118-dualchanlang](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8449118-dualchanlang/article.md)
2. <a id="ref-2"></a>Matsuo, E., Kobayashi, I., Nishimoto, S., Nishida, S., Asoh, H. “Generating Natural Language Descriptions for Semantic Representations of Human Brain Activity.” *Proceedings of the ACL 2016 Student Research Workshop*, 2016, 22-29. doi:[10.18653/v1/P16-3004](https://doi.org/10.18653/v1/P16-3004).
3. <a id="ref-3"></a>Takada, S., Togo, R., Ogawa, T., Haseyama, M. “Generation of Viewed Image Captions From Human Brain Activity Via Unsupervised Text Latent Space.” *2020 IEEE International Conference on Image Processing (ICIP)*, 2020, 2521-2525. doi:[10.1109/ICIP40778.2020.9191262](https://doi.org/10.1109/ICIP40778.2020.9191262).
4. <a id="ref-4"></a>Wu, H., Zhang, Q., Yao, Z., Sun, S., Zheng, Q., Liu, M., et al. “BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language.” *arXiv preprint*, 2026. arXiv:[2606.30319](https://arxiv.org/abs/2606.30319). [later] [wiki: arxiv-2606.30319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.30319/article.md)
5. <a id="ref-5"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
6. <a id="ref-6"></a>Huang, W., Yan, H., Cheng, K., Wang, C., Li, J., Wang, Y., et al. “A neural decoding algorithm that generates language from visual activity evoked by natural images.” *Neural Networks*, 2021, 144, 90-100. doi:[10.1016/j.neunet.2021.08.006](https://doi.org/10.1016/j.neunet.2021.08.006). Published online 2021-08-12. [concurrent]
7. <a id="ref-7"></a>Matsuo, E., Kobayashi, I., Nishimoto, S., Nishida, S., Asoh, H. “Describing Semantic Representations of Brain Activity Evoked by Visual Stimuli.” *arXiv preprint*, 2018. arXiv:[1802.02210](https://arxiv.org/abs/1802.02210).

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
- [`components/M03/paired-modality-input-annealed-out-during-decoder-training.csv`](../../components/M03/paired-modality-input-annealed-out-during-decoder-training.csv): M03 topic "paired-modality-input-annealed-out-during-decoder-training", every candidate paper with its decision (1526 slot-filled, 32 pattern match, usual design in 2, 4 read in full)
- [`components/M06/fmri-viewed-image-caption-decoder-modality-fusion.csv`](../../components/M06/fmri-viewed-image-caption-decoder-modality-fusion.csv): M06 topic "fmri-viewed-image-caption-decoder-modality-fusion", every candidate paper with its decision (7345 slot-filled, 15 pattern match, usual design in 6, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A note on decoding elicited and self-generated inner speech](../a-note-on-decoding-elicited-and-self-generated-inner-speech/) (2021). First decoder trained on cued inner speech and scored on syllables the participant chose: 47% for 3 consonants or vowels (chance 33%); significance rests on 50 test trials.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder and word addition are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
