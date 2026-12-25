# MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models
Haojie Wu and Tianshuo Cong · arXiv, 2026 · [arXiv:2612.35017](https://arxiv.org/abs/2612.35017)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | not reported | – |  | – Not applicable (No task-specific fitting in the tested protocol.) |
| M02 Teacher signal | not reported | – |  | – Not applicable (No task-specific fitting in the tested protocol.) |
| M03 Train / calibrate | not reported | – |  | – Not applicable (No task-specific fitting in the tested protocol.) |
| M04 Use-time act | Two readings | – |  | ● Standard (Task condition.) |
| M05 Sensing | Silent video | – |  | ● Standard (Task condition.) |
| M06 Decoding | General-purpose transcription | – |  | ● Standard (Task condition.) |
| M07 Runtime aids | not reported | – |  | – Not applicable (Outside this comparison.) |
| M08 Output | Message text | – |  | ● Standard (Task condition.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside this comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside this comparison.) |
| M11 Eval reference | Reference text | – |  | ● Standard (Task condition.) |
| M12 Evaluation | Paired views of the same messages | no run spread and no confidence interval reported | 5 of 7 | ● Standard (Pairing controls wording but leaves speaker variation and separate readings unresolved.) |
| M13 Hardware & limits | not reported | – |  | – Not applicable (Outside this comparison.) |

</details>

## Verdict

At publication and today, Auto-AVSR offers no direct ranking for MotionLeak’s result of zero exact transcripts across three systems on twenty messages per silent view [[1]](#ref-1), [[2]](#ref-2). The strongest distinction from trained lipreading concerns what a general-purpose system can recover without examples or an answer list. Auto-AVSR reported 19.1% word error on LRS3 with visual input alone [[2]](#ref-2). MotionLeak tests a different question by giving the same messages to general-purpose systems at two camera distances [[1]](#ref-1). The paired views make the negative result more informative, but the experiment leaves open whether the small amount of text overlap comes from seeing articulation at all.

## Against the field, component by component

### M12 Evaluation

**Usual approach:** Five of seven earlier multilingual lipreading studies in a historical comparison reported neither variation across runs nor a confidence interval. That sample describes reporting in multilingual recognition. For this privacy test the consequential uncertainty concerns the messages themselves.
**State of the art:** The two studies lack a common test. In 2023 Auto-AVSR reached 14.6% visual-only word error on LRS2 after training and pretraining on 3,448 hours [[2]](#ref-2). Its error rate gives partial credit for getting individual words right. A single wrong word can erase an entire success under exact matching. Comparing those percentages directly would confuse a change in scoring with a change in ability.

The most useful comparison is within the system that produced any overlap. Its mean similarity reached 2.74% in the near view and 1.58% in the far view [[1]](#ref-1). The authors report that at each distance only four of the twenty messages had a nonzero score, with three messages in common [[1]](#ref-1). Moving closer left the count of messages with any overlap unchanged. All three systems fell below the paper’s 70% similarity threshold for partial disclosure on every trial in both views [[1]](#ref-1). The means alone are a poor basis for deciding whether distance protects a speaker.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | – | – | – | not applicable |
| M02 Training-only supervision | – | – | – | not applicable |
| M03 Training and adaptation | – | – | – | not applicable |
| M04 Use-time action | Two readings | – | – | standard |
| M05 Sensors | Silent video | – | – | standard |
| M06 Processing and decoding | General-purpose transcription | – | – | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | Message text | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference text | – | – | standard |
| M12 Evaluation | Paired views of the same messages | no run spread and no confidence interval reported (5) | No matched external ranking | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

A zero on exact recovery is persuasive evidence about these recordings. It gives much less guidance about other speakers. Five people divided the messages among themselves [[1]](#ref-1). Each message therefore carries the speaking habits of just one person. A difficult sentence and a difficult speaker can produce the same pattern of failures. Repeating the sentence at a different distance preserves that ambiguity.

The near view covers the lower face at about 20 cm. The far view covers the upper body at 2–3 m [[1]](#ref-1). Framing changes with distance. The recordings also come from separate readings [[1]](#ref-1). Even a reliable difference would leave changes in articulation and the size of the visible mouth as competing explanations.

The scoring unit changes with language. A Chinese character and an English word each count as one unit [[1]](#ref-1). In a collection that includes mixed-language messages, incidental overlap needs a baseline. A plausible phrase could earn credit by chance.

## What the field needs next

- M12. Pair each output with other messages of similar length in the same language. Compare the observed similarity against that distribution within each speaker. Where no suitable alternatives exist, collect additional matched readings. Test visual dependence separately by freezing the mouth region.
- M12. The authors propose broader sampling of participants and camera angles [[1]](#ref-1). Record both views simultaneously and have several speakers read each message. Report paired differences by speaker and message, including uncertainty for both sources of variation.

## Questions for the authors

Which units survived at both distances for the messages with repeat overlap? How often did those units appear in unrelated messages?

## Appendix: literature search

### multilingual-lipreading-run-spread-and-baselines

Inclusion rule: video-to-text lipreading in multiple languages or with transfer between languages. Of 6,960 slot-filled studies, nine were pattern matches. The historical classification covered seven prior studies. Five reported neither run spread nor a confidence interval. Full texts for this comparison: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, H., Cong, T. “MotionLeak: Assessing Motion-Based Privacy Leakage in the Age of Multimodal Large Language Models.” *arXiv*, 2026. arXiv:[2612.35017](https://arxiv.org/abs/2612.35017).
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
- [`components/M12/multilingual-lipreading-run-spread-and-baselines.csv`](../../components/M12/multilingual-lipreading-run-spread-and-baselines.csv): M12 topic "multilingual-lipreading-run-spread-and-baselines", every candidate paper with its decision (6960 slot-filled, 9 pattern match, usual design in 5, 1 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition](../a-robust-and-integrated-speech-recognition-tool-for-dysarthria-patients-using-lip-movement-recog/) (2026). Its 98.29% GRID lip-reading accuracy has no test split or error rate to compare; the T5 text corrector is never run on the lip reader's output, and no dysarthric speaker is tested.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
