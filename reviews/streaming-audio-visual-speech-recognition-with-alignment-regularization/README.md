# Streaming Audio-Visual Speech Recognition with Alignment Regularization
Pingchuan Ma, Niko Moritz, Stavros Petridis, Christian Fuegen and Maja Pantic · arXiv, 2022 · [arXiv:2211.02133](https://arxiv.org/abs/2211.02133)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Spoken sentences | – |  | ● Standard (Task condition.) |
| M02 Teacher signal | Reference labels and joint CTC alignment for audiovisual training | – |  | ● Standard (Task condition.) |
| M03 Train / calibrate | LRS3 training | – |  | ● Standard (Task condition.) |
| M04 Use-time act | Visible speech | – |  | ● Standard (Task condition.) |
| M05 Sensing | Mouth video | – |  | ● Standard (Task condition.) |
| M06 Decoding | Chunked attention, causal convolution and triggered attention | – |  | ● Standard (Several constraints change together.) |
| M07 Runtime aids | External language model unspecified | – |  | ✕ Not reported (No separate language model setting identified.) |
| M08 Output | Sentence text | – |  | ● Standard (Task condition.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside this comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside this comparison.) |
| M11 Eval reference | Reference transcripts | – |  | ● Standard (Task condition.) |
| M12 Evaluation | Word error rate | – |  | ● Standard (Task condition.) |
| M13 Hardware & limits | Streaming with bounded look-ahead | Timing reported in early online sample | 2 of 4 | ● Standard (Algorithmic timing leaves realized word delay open.) |

</details>

## Verdict

Ma and colleagues report 50.6% word error for streaming lipreading on LRS3, against 38.6% for their offline model [[1]](#ref-1). At publication and today, the earlier 58.9% result from Afouras and colleagues leaves their rank at a fixed delay unresolved [[2]](#ref-2). The important result for a camera-only interface is how differently the streaming configuration affects the two input conditions. The audiovisual score moves little while the visual-only score deteriorates sharply. The experiment changes several parts of the recognizer together, so it leaves the cost of any one change open.

## Against the field, component by component

### M13 Device and cost

**Usual approach:** Two of four reports in an early sample of online visual speech studies gave a latency, calculated delay or real-time factor. That count measures reporting practice. Ma and colleagues specify the algorithmic wait for future frames [[1]](#ref-1).
**State of the art:** The historical comparison concerns accuracy alone. In 2018 Afouras and colleagues reported 59.9% word error on LRS3-TED for their visual sequence decoder and 58.9% with an external language model [[2]](#ref-2). The streaming score in the newer study improves on both point estimates. Differences in training data, decoder and language support prevent assigning that difference to the streaming design.

The more informative comparison holds the research group and benchmark fixed. The two visual-only results differ by twelve percentage points [[1]](#ref-1) <!--calc-->. The authors suggest that later frames help resolve ambiguous mouth shapes. The streaming encoder also uses chunked attention and causal convolution, and the decoder switches to triggered attention at inference [[1]](#ref-1). A controlled look-ahead sweep would separate the effect of later frames from the rest of that configuration. Even that result allows a substantial wait. The paper assigns 580 ms of algorithmic delay to the visual encoder, including 100 ms at the front end and 480 ms from the look-ahead window [[1]](#ref-1). The triggered attention decoder adds another 480 ms, giving 1,060 ms for the streaming audiovisual design [[1]](#ref-1). The paper gives this total for the combined system. Applying it to a camera-only product would require a separate timing measurement. A user experiences the delay until a word becomes stable on screen. Encoder look-ahead measures only part of that interval.

The distinction matters because a system can process a minute of video in less than a minute and still make a person wait for each word. Throughput answers whether the system can keep up. A conversation also depends on how often the system revises words after displaying them.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spoken sentences | – | – | standard |
| M02 Training-only supervision | Reference labels and joint CTC alignment for audiovisual training | – | – | standard |
| M03 Training and adaptation | LRS3 training | – | – | standard |
| M04 Use-time action | Visible speech | – | – | standard |
| M05 Sensors | Mouth video | – | – | standard |
| M06 Processing and decoding | Chunked attention, causal convolution and triggered attention | – | – | standard |
| M07 Lexicon and LM | External language model unspecified | – | – | not reported |
| M08 Output | Sentence text | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference transcripts | – | – | standard |
| M12 Evaluation | Word error rate | – | – | standard |
| M13 Device and cost | Streaming with bounded look-ahead | Timing reported in early online sample (2) | No matched ranking at fixed delay | standard |

## Where the claims outrun the evidence

The auxiliary-loss columns in Table 1 answer a question about audiovisual training. In the offline audiovisual comparison, adding the auxiliary losses moves word error from 2.2% to 2.0%. In the streaming audiovisual comparison both entries round to 2.6% [[1]](#ref-1). Those comparisons concern a decoder with access to both streams. In Section 3, the authors align the reference labels to the joint audio and video encoder’s CTC output and use that path to supervise the two streams [[1]](#ref-1). They leave open whether a visual decoder alone would benefit from that supervision.

The LRS3 videos show TED and TEDx talks [[1]](#ref-1). Muting a video leaves the articulation of an audible utterance intact. A person deliberately mouthing the same words might use a different rhythm or range of movement. That distinction could change how much future context the decoder needs.

## What the field needs next

- M13. Vary the visual look-ahead while holding training data and search settings fixed. Report word error alongside the median and upper tail of time to the last revision of each word.
- M13. Record the same speakers reading paired sentences aloud and mouthing them silently. Compare both conditions with audio removed at identical delay budgets.

## Questions for the authors

Which words does the offline decoder rescue with later context? At the same delay, does a visual-only student trained with audiovisual alignment recover any of those words?

## Appendix: literature search

### streaming-lip-reading-decoding

Inclusion rule: video speech recognition with an online, streaming or real-time claim, with or without audio. Of 6,075 slot-filled studies, 25 were pattern matches. In the early historical subset, two of four reports supplied timing information. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ma, P., Moritz, N., Petridis, S., Fuegen, C., Pantic, M. “Streaming Audio-Visual Speech Recognition with Alignment Regularization.” *arXiv*, 2022. arXiv:[2211.02133](https://arxiv.org/abs/2211.02133).
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *arXiv*, 2018. arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition)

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
- [`components/M13/streaming-lip-reading-decoding.csv`](../../components/M13/streaming-lip-reading-decoding.csv): M13 topic "streaming-lip-reading-decoding", every candidate paper with its decision (6075 slot-filled, 25 pattern match, usual design in 5, 5 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module](../end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module/) (2022). Level with the group's 2021 design on new encoders (14.1% vs 14.5% WER); the encoder swap, not the attention module, carries most of the gain. Face attribution is never scored.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
