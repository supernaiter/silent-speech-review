# Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading
Samar Daou, Achraf Ben-Hamadou, Ahmed Rekik and Abdelaziz Kallel · arXiv, 2024 · [arXiv:2402.11520](https://arxiv.org/abs/2402.11520)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Spoken words | – |  | ● Standard (Task condition.) |
| M02 Teacher signal | Word labels | – |  | ● Standard (Task condition.) |
| M03 Train / calibrate | Supervised training | – |  | ● Standard (Task condition.) |
| M04 Use-time act | Visible speech | – |  | ● Standard (Task condition.) |
| M05 Sensing | Video | – |  | ● Standard (Task condition.) |
| M06 Decoding | Cross-attention between image and landmark features | 3D convolution and residual trunk mentions | 106 of 156 | ● Standard (Established image pathway. The advantage over separate attention is small.) |
| M07 Runtime aids | Fixed vocabulary | – |  | ● Standard (Task condition.) |
| M08 Output | Word class | – |  | ● Standard (Task condition.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside this comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside this comparison.) |
| M11 Eval reference | Target word labels | – |  | ● Standard (Task condition.) |
| M12 Evaluation | Clip accuracy | – |  | ● Standard (Task condition.) |
| M13 Hardware & limits | not reported | – |  | – Not applicable (Outside this comparison.) |

</details>

## Verdict

At publication and today, external standing on LRW-AR remains unresolved. The closest internal comparison gives FusionNet 85.85% accuracy against 85.4% with separate attention on the same 33 landmarks [[1]](#ref-1). The contribution is a test of which landmark sets help when the decoder also sees mouth images. The reported advantage over separate attention is small. A more revealing finding is that the landmark set that works best on its own loses its lead when paired with pixels.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** In a historical sample of 156 studies on English and Mandarin word lipreading benchmarks, 106 mentioned three-dimensional convolution followed by a residual network. Daou and colleagues use this familiar visual front end and give the decoder a second representation of the same video [[1]](#ref-1).
**State of the art:** The 2023 Auto-AVSR result provides a historical example of data scaling. It showed how scaling training data with automatic transcripts could bring visual-only word error on LRS3 down from 33.0% to 19.1% [[2]](#ref-2). That experiment changes the amount of training material. The Arabic comparison changes what the network receives from each clip. Word error on English sentences and accuracy on Arabic word classes give no common ranking.

The useful control starts with the 83.45% image baseline [[1]](#ref-1). Even this pathway uses landmarks to align the face before cropping the mouth [[1]](#ref-1). What the extra branch buys is continued access to coordinates after alignment. Calling the result a gain from using landmarks would miss the distinction between a preprocessing aid and a feature the classifier can use directly.

With coordinates alone, accuracy rises from 62.33% for 33 points to 65.45% for 68. With cross-attention, the order reverses, with 85.85% for 33 points and 84.0% for 68 [[1]](#ref-1). A designer selecting landmarks by their standalone score would pick the weaker of those two combinations. The reversal makes complementarity worth testing. It leaves open whether the extra coordinates repeat what the image branch knows or make the joint model harder to train.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spoken words | – | – | standard |
| M02 Training-only supervision | Word labels | – | – | standard |
| M03 Training and adaptation | Supervised training | – | – | standard |
| M04 Use-time action | Visible speech | – | – | standard |
| M05 Sensors | Video | – | – | standard |
| M06 Processing and decoding | Cross-attention between image and landmark features | 3D convolution and residual trunk mentions (106) | No matched external ranking | standard |
| M07 Lexicon and LM | Fixed vocabulary | – | – | standard |
| M08 Output | Word class | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Target word labels | – | – | standard |
| M12 Evaluation | Clip accuracy | – | – | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

Concatenating the 33 points with image features gives 83.75% accuracy [[1]](#ref-1). The gain is 2.10 percentage points over concatenation but only 0.45 points over separate attention <!--calc-->. The latter comparison better isolates the choice of attention mechanism, although the parameter budgets could still differ. A paired count of which clips each model gets right would tell us whether the difference rests on a few speakers or recurs across the sample.

LRW-AR contains 20,000 clips covering 100 word classes from 36 speakers [[1]](#ref-1). The reported division allocates 80% to training and 10% each to validation and test [[1]](#ref-1). If the split is exact, the test set contains 2,000 clips and each correct prediction changes pooled accuracy by 0.05 percentage points <!--calc-->. The reported 62.33% for landmarks alone falls between those steps [[1]](#ref-1). An average across runs or a different denominator could explain the discrepancy. Without the underlying counts, small margins deserve caution.\n\nThese proportions tell us little about recognition of an unfamiliar face. A model can exploit stable facial geometry whenever the same speaker appears on both sides of a split. The protocol leaves that possibility unresolved.

## What the field needs next

- M06. Hold out entire speakers and compare the two attention designs with the same parameter budget and several training seeds. Report paired differences for each speaker.
- M06. Replace each landmark trajectory with its average shape over the clip. Then subtract that average from the original trajectory and test the residual movement alone. These controls test static shape and changing geometry separately. Movement patterns can still identify a speaker.

## Questions for the authors

Which word pairs account for the reversal between the two landmark sets? Does it persist when the frames surrounding the target word are removed?

## Appendix: literature search

### word-lipreading-visual-frontend

Inclusion rule: studies naming LRW or LRW-1000 and its CAS-VSR-W1K alias, classified by front-end mentions. Of 7,345 slot-filled studies, 156 were pattern matches. The 106 matches include related-work mentions. At most that many of the matched reports used the design. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading.” *arXiv*, 2024. arXiv:[2402.11520](https://arxiv.org/abs/2402.11520).
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *arXiv*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels)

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
- [`components/M06/word-lipreading-visual-frontend.csv`](../../components/M06/word-lipreading-visual-frontend.csv): M06 topic "word-lipreading-visual-frontend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AudioVSR: Enhancing Video Speech Recognition with Audio Data](../audiovsr-enhancing-video-speech-recognition-with-audio-data/) (2024). Below the best LRS3 lip reading at 433 labelled hours without a language model (26.0% vs 24.4%, BRAVEn 20.9% with more unlabelled data); zero-shot it trails OpenSR, and the generator saw LRS2 video.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition](../comparison-of-conventional-hybrid-and-ctc-attention-decoders-for-continuous-visual-speech-recognition/) (2024). The hybrid decoder leads with little training data. With the full English sets the order reverses, and the crossover differs between corpora.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
