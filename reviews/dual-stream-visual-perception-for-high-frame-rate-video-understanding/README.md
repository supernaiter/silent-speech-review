# Dual Stream Visual Perception for High-Frame-Rate Video Understanding
Yixuan Li, Guangzhi Sun, Zhonghao Zhai and Chao Zhang · arXiv, 2026 · [arXiv:2612.21727](https://arxiv.org/abs/2612.21727)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Video of speech | – |  | ● Standard (Task condition.) |
| M02 Teacher signal | Transcripts | – |  | ● Standard (Task condition.) |
| M03 Train / calibrate | Frozen visual encoders | – |  | ● Standard (Task condition.) |
| M04 Use-time act | Visible speech | – |  | ● Standard (Task condition.) |
| M05 Sensing | Video | – |  | ● Standard (Task condition.) |
| M06 Decoding | Paired frame merging and feature addition | Language-model decoder in historical sample | 2 of 445 | ● Standard (Pairwise merging has precedents. The speech and action results favor different variants.) |
| M07 Runtime aids | Language decoder | – |  | ● Standard (Task condition.) |
| M08 Output | Transcription | – |  | ● Standard (Task condition.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside this comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside this comparison.) |
| M11 Eval reference | Reference transcript | – |  | ● Standard (Task condition.) |
| M12 Evaluation | LRS2 validation | – |  | ● Standard (Task condition.) |
| M13 Hardware & limits | not reported | – |  | – Not applicable (Outside this comparison.) |

</details>

## Verdict

At publication and today, the 38.5% word error rate on LRS2 validation has no direct ranking against Auto-AVSR’s 14.6% under a separate recognition protocol [[1]](#ref-1), [[2]](#ref-2). Li and colleagues report a lower error rate of 35.9% when they remove the general motion encoder and retain the lip encoder [[1]](#ref-1). The useful result for lipreading is that a system built for several video tasks can give up speech accuracy to retain action recognition. The experiment leaves open whether motion itself hurts transcription or whether the way the two representations share a limited sequence of tokens costs the decoder useful detail.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** A historical survey of 445 visual and audiovisual recognizers identified two language-model decoders. One removed redundant features according to content and the other used a fixed projection rate. Li and colleagues fix the grouping at two frames per token for the fast pathway [[1]](#ref-1). This choice gives a brief mouth closure the same share of the sequence as an equally long pause.
**State of the art:** The design precedent from 2025 is F-16, which compressed video tokens within each second by combining neighboring features [[3]](#ref-3). The new experiment asks what survives that kind of compression when the output must preserve the words a person spoke. Auto-AVSR used automatic transcription to extend its training labels [[2]](#ref-2). It also supplies the lip encoder in the new experiment [[1]](#ref-1). A comparison with the original recognizer therefore mixes changes in training with changes in how the decoder uses a related visual representation. Neither study holds the language model and training data fixed against the new design.

Two decisions are easy to conflate. The first is how often the decoder sees the mouth. The fast stream targets 25 frames per second, capped at 4,096 frames [[1]](#ref-1). With eight frames merged, word error reaches 44.9%, compared with 38.5% for pairs [[1]](#ref-1). This supports keeping finer temporal detail under the tested conditions. It leaves open whether the gain comes from resolving short gestures or simply giving the decoder more tokens.

The second decision is how to combine the evidence. The fast stream alone reaches 40.3% word error, compared with 38.5% when the slow stream joins it [[1]](#ref-1). But separating the streams instead of interleaving them gives 37.2%, and removing both addition and temporal merging gives 36.1% [[1]](#ref-1). The latter variant allows 8,192 fast tokens against a maximum of 2,048 in the full system [[1]](#ref-1). A gain from adding scene information does little to justify summing the motion and lip features before the language model sees them.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Video of speech | – | – | standard |
| M02 Training-only supervision | Transcripts | – | – | standard |
| M03 Training and adaptation | Frozen visual encoders | – | – | standard |
| M04 Use-time action | Visible speech | – | – | standard |
| M05 Sensors | Video | – | – | standard |
| M06 Processing and decoding | Paired frame merging and feature addition | Language-model decoder in historical sample (2) | F-16 for temporal grouping [[3]](#ref-3). No matched speech ranking. | standard |
| M07 Lexicon and LM | Language decoder | – | – | standard |
| M08 Output | Transcription | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference transcript | – | – | standard |
| M12 Evaluation | LRS2 validation | – | – | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

The authors’ motion-free variant also drops from 82.6% to 45.1% event-level captioning accuracy on FineGym [[1]](#ref-1). For speech, its 35.9% word error is only slightly lower than the 36.1% obtained without addition or merging [[1]](#ref-1). Paired uncertainty estimates would help distinguish them. Removing a second encoder dedicated to motion leaves temporal information available through the lip pathway. The result gives no reason to replace the video with still images.

The evaluation uses LRS2 validation clips [[1]](#ref-1). Choosing a fusion rule on those clips and reporting the winning score on them would give an optimistic estimate of the selected design. The ordering on a separate test set is the practical question.

## What the field needs next

- M06. Give the lip-only and combined systems identical token budgets and training examples. Compare addition with a learned gate and report paired word errors on untouched clips.
- M06. Keep the number of tokens fixed and shuffle the frames within each group. Separate errors on short words from errors on longer words to test whether local timing drives the gain.

## Questions for the authors

Which words become correct when motion is removed? Do those corrections cluster in clips with head turns, where the motion signal might describe the speaker’s pose better than the mouth?

## Appendix: literature search

### llm-avsr-token-rate-elasticity

Inclusion rule: visual and audiovisual speech recognition with a reported error rate or accuracy, classified by decoder input length. Of 7,345 slot-filled studies, 740 were pattern matches. In the historical subset of 445, eight mentions of language-model decoders resolved to two systems. Historical known-item recall was 1.0. Full texts: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, Y., Sun, G., Zhai, Z., Zhang, C. “Dual Stream Visual Perception for High-Frame-Rate Video Understanding.” *arXiv*, 2026. arXiv:[2612.21727](https://arxiv.org/abs/2612.21727).
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *arXiv*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels)
3. <a id="ref-3"></a>Li, Y., Tang, C., Zhuang, J., Yang, Y., Sun, G., Li, W., et al. “Improving LLM Video Understanding with 16 Frames Per Second.” *arXiv*, 2025. arXiv:[2503.13956](https://arxiv.org/abs/2503.13956).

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
- [`components/M06/llm-avsr-token-rate-elasticity.csv`](../../components/M06/llm-avsr-token-rate-elasticity.csv): M06 topic "llm-avsr-token-rate-elasticity", every candidate paper with its decision (7345 slot-filled, 740 pattern match, usual design in 2, 6 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Robust and Integrated Speech Recognition Tool for Dysarthria Patients Using Lip Movement Recognition](../a-robust-and-integrated-speech-recognition-tool-for-dysarthria-patients-using-lip-movement-recog/) (2026). Its 98.29% GRID lip-reading accuracy has no test split or error rate to compare; the T5 text corrector is never run on the lip reader's output, and no dysarthric speaker is tested.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
