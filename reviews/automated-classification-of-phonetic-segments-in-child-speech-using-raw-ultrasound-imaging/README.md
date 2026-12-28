# Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging
Saja Al Ani, Joanne Cleland and Ahmed Zoha · BIOIMAGING, 2024 · [arXiv:2402.17482](https://arxiv.org/abs/2402.17482)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted speech | – |  | ● Standard (Shared task condition.) |
| M02 Teacher signal | Phonetic groups | – |  | ● Standard (Shared task condition.) |
| M03 Train / calibrate | Speaker scenarios | – |  | ● Standard (Shared task condition.) |
| M04 Use-time act | Child speech | – |  | ● Standard (Shared task condition.) |
| M05 Sensing | Tongue ultrasound | – |  | ● Standard (Shared task condition.) |
| M06 Decoding | Image and texture branches | – |  | ● Standard (Shared task condition.) |
| M07 Runtime aids | not reported | – |  | – Not applicable (Outside the classification test.) |
| M08 Output | Place group | – |  | ● Standard (Shared task condition.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside the classification test.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside the classification test.) |
| M11 Eval reference | Four phonetic groups | – |  | ● Standard (Shared task condition.) |
| M12 Evaluation | Speaker-independent precision | Offline evaluation labels | 82 of 232 | ▼ Behind (The earlier protocol specifies speaker exclusion more precisely.) |
| M13 Hardware & limits | not reported | – |  | ✕ Not reported (Outside the classification test.) |

</details>

## Verdict

FusionNet’s 82.32% precision in the speaker-independent condition and the earlier 67.00% accuracy on child ultrasound do not establish a ranking between these studies at publication or today [[1]](#ref-1), [[2]](#ref-2). The stronger comparison is inside the paper. The highest speaker-independent precision in Figure 3 is about 66% for ResNet50, well below FusionNet in Figure 4 [[1]](#ref-1). This gives a reason to test the combined system on a new child. The comparison changes the architecture along with the input, leaving the contribution of texture unresolved.

## Against the field, component by component

### M12 Evaluation

**Usual approach:** Of 232 records mentioning speaker-independent or held-out speaker evaluation across speech modalities, 82 describe offline evaluation. Offline processing tells us when the data were analyzed. It leaves a separate question about speaker independence unanswered. Did the model see anything from the test child before making a prediction?
**State of the art:** The closest historical comparison here is Ribeiro and colleagues’ 2019 study. Their speaker-independent results in Table 1 give 59.42% accuracy for a raw-image network and 67.00% when they included speaker means [[2]](#ref-2). The latter comparison shows the value of information specific to a speaker. It also changes the amount of information the system needs when a child arrives.

Al Ani and colleagues use two views of the same ultrasound image. One branch sees the image and the other sees local binary patterns derived from it [[1]](#ref-1). This makes texture attractive for a first visit because it can be computed from the image at hand. Ribeiro and colleagues use a pixel-wise mean as a second input channel and illustrate means computed over test data in Figure 2 [[2]](#ref-2). A test-set mean can depend on images that would arrive later in a live session. These choices address different sources of variation. Texture can emphasize local contrasts while a mean can reveal how the current tongue position differs from the child’s usual image.

Figure 4 reports 91.88% precision in the speaker-dependent condition and 92.12% for multiple speakers [[1]](#ref-1). Adding speakers to training and excluding the test child answer different questions. Ribeiro and colleagues specify leave-one-speaker-out evaluation [[2]](#ref-2). Their training and development speakers are disjoint from the test speakers [[2]](#ref-2). Section 3.3 of the new paper describes random image selection for testing, and Section 3.4 gives the aim of generalizing across speakers [[1]](#ref-1). Neither specifies whether children were separated before images were sampled. The reporting falls short of the earlier protocol on that point. This gap leaves the split uncertain without proving overlap.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted speech | – | – | standard |
| M02 Training-only supervision | Phonetic groups | – | – | standard |
| M03 Training and adaptation | Speaker scenarios | – | – | standard |
| M04 Use-time action | Child speech | – | – | standard |
| M05 Sensors | Tongue ultrasound | – | – | standard |
| M06 Processing and decoding | Image and texture branches | – | – | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | Place group | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Four phonetic groups | – | – | standard |
| M12 Evaluation | Speaker-independent precision | Offline evaluation labels (82) | Leave-one-speaker-out accuracy in 2019 | behind |
| M13 Device and cost | – | – | – | not reported |

## Where the claims outrun the evidence

The earlier UXTD corpus contains 58 children, while the fusion experiment uses nine [[2]](#ref-2), [[1]](#ref-1). Even if the studies used identical metrics, those samples would leave room for differences in how difficult the children were to classify. A comparison on the same held-out children would remove that ambiguity.

The paper leaves the precision averaging rule unspecified. With one predicted label per image, micro-averaged precision equals accuracy because every image contributes one prediction. Averaging precision across classes can give a different result. The authors identify dental-alveolar images as a frequent source of errors [[1]](#ref-1). A classifier that rarely predicts this group could be right on most of the occasions when it does, yet miss many true examples. A clinician interested in those misses needs recall by class and by child.

The four groups include a single category for dental, alveolar and postalveolar sounds [[1]](#ref-1). A correct group prediction leaves open whether the child produced the intended sound accurately. The reported precision therefore gives no estimate of diagnostic sensitivity.

## What the field needs next

- M12. On identical held-out children, compare an image network with a capacity-matched image and texture network. Report the paired change in precision and recall for each child.
- M12. Test both networks at first contact and after a separate calibration recording. Build speaker means from calibration images alone and keep the test utterances fixed.

## Questions for the authors

How many dental-alveolar examples does each child contribute? Does the texture branch recover more of these examples or simply reduce the number of times the classifier predicts that group?

## Appendix: literature search

### speaker-independent

Inclusion rule: mentions of speaker-independent or held-out speaker evaluation across speech modalities. Of 6,960 slot-filled records, 232 were pattern matches and 82 carried an offline evaluation label. Mentions do not confirm the split used. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Al Ani, S., Cleland, J., Zoha, A. “Automated Classification of Phonetic Segments in Child Speech Using Raw Ultrasound Imaging.” *BIOIMAGING*, 2024. arXiv:[2402.17482](https://arxiv.org/abs/2402.17482).
2. <a id="ref-2"></a>Ribeiro, M. S., Eshky, A., Richmond, K., Renals, S. “Speaker-independent classification of phonetic segments from raw ultrasound in child speech.” 2019. arXiv:[1907.01413](https://arxiv.org/abs/1907.01413). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-independent-classification-of-phonetic-segments-from-raw-ultrasound-in-child-speech)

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
- [`components/M12/speaker-independent.csv`](../../components/M12/speaker-independent.csv): M12 topic "speaker-independent", every candidate paper with its decision (6960 slot-filled, 232 pattern match, usual design in 82, 2 read in full)


## More reviews in Ultrasound & tongue imaging

- [Conformer-based Ultrasound-to-Speech Conversion](../conformer-based-ultrasound-to-speech-conversion/) (2025). The Conformer reads beam lines of one frame, missing the multi-frame context mappers have used since 2020, with no objective gain; a small naturalness gain, no intelligibility test.
- [Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks](../adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks/) (2023). STN-only adaptation closes 75-76% of the retraining gap, not the 88% the abstract states; untested against lower-layer adaptation; dev-set MSE only (evaluation behind).
- [Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training](../speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training/) (2023). DTW pseudo targets follow prior EMG target transfer; the mode discriminator is untested by its ablation; silent MCD/STOI use self-made references and 18 speakers are dropped.
- [Improved Processing of Ultrasound Tongue Videos by Combining ConvLSTM and 3D Convolutional Networks](../improved-processing-of-ultrasound-tongue-videos-by-combining-convlstm-and-3d-convolutional-networks/) (2022). ConvLSTM top layer is standard: new to ultrasound-to-speech, but a 2.1% MSE edge over BiLSTM, one speaker, no spread; later work dropped it. No MCD or listener test (evaluation behind).
- [Convolutional Neural Network-Based Age Estimation Using B-Mode Ultrasound Tongue Image](../convolutional-neural-network-based-age-estimation-using-b-mode-ultrasound-tongue-image/) (2021). Age output from tongue ultrasound is new but unproven: the random frame split shares children between training and validation, so speaker identity can explain the gain.
- [Improving Neural Silent Speech Interface Models by Adversarial Training](../improving-neural-silent-speech-interface-models-by-adversarial-training/) (2021). Standard on the adversarial loss: it predates the paper in video-to-speech and its gains are small, with no variance reported; behind on evaluation: no listening test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
