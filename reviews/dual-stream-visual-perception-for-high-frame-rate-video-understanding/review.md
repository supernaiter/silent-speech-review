# Dual Stream Visual Perception for High-Frame-Rate Video Understanding
Yixuan Li, Guangzhi Sun, Zhonghao Zhai and Chao Zhang · arXiv, 2026 · [arXiv:2612.21727](https://arxiv.org/abs/2612.21727)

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
