# Dual Stream Visual Perception for High-Frame-Rate Video Understanding
Yixuan Li, Guangzhi Sun, Zhonghao Zhai and Chao Zhang · arXiv, 2026 · [arXiv:2612.21727](https://arxiv.org/abs/2612.21727)

## Verdict

At publication and today, the full system trails its own motion-free variant on LRS2 validation, with 38.5% versus 35.9% word error [[1]](#ref-1). Auto-AVSR reported 14.6% on its LRS2 benchmark, so the external ranking remains open [[2]](#ref-2). The contribution to lipreading is a way to test which parts of a general video decoder help recover speech. Adding sparse scene information to a fast visual stream improves transcription, yet adding general motion features to lip features makes it worse in the reported comparison. A designer choosing inputs for a speech interface would have good reason to keep the lip pathway and test the cost of the motion pathway separately.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** In a historical sample of 266 sentence-level visual and audiovisual speech recognizers, 262 had no recorded model compression stage. That count covers distillation and pruning. Li and colleagues economize on the sequence presented to the language model by merging frame pairs [[1]](#ref-1). A shorter sequence can leave the number of parameters unchanged.
**State of the art:** The relevant 2025 precedent is F-16, which compressed video tokens within each second by combining neighboring features [[3]](#ref-3). The new experiment asks what survives that kind of compression when the output must preserve the words a person spoke. Auto-AVSR provides a dedicated visual recognition comparison, with training labels extended through automatic transcription [[2]](#ref-2). Neither study holds the language model and training data fixed against the new design.

Two decisions are easy to conflate. The first is how often the decoder sees the mouth. The fast stream samples at 25 frames per second [[1]](#ref-1). With eight frames merged, word error reaches 44.9%, compared with 38.5% for pairs [[1]](#ref-1). This supports keeping finer temporal detail under the tested conditions. It leaves open whether the gain comes from resolving short gestures or simply giving the decoder more tokens.

The second decision is how to combine the evidence. The fast stream alone reaches 40.3% word error, compared with 38.5% when the slow stream joins it [[1]](#ref-1). But separating the streams instead of interleaving them gives 37.2%, and removing both addition and temporal merging gives 36.1% [[1]](#ref-1). The latter variant also expands the fast stream to 8,192 tokens [[1]](#ref-1). A gain from adding scene information does little to justify summing the motion and lip features before the language model sees them.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Video of speech | – | – | standard |
| M02 Training-only supervision | Transcripts | – | – | standard |
| M03 Training and adaptation | Frozen visual encoders | – | – | standard |
| M04 Use-time action | Visible speech | – | – | standard |
| M05 Sensors | Video | – | – | standard |
| M06 Processing and decoding | Paired frame merging and feature addition | No recorded recognizer compression (262) | Auto-AVSR on a separate protocol [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Language decoder | – | – | standard |
| M08 Output | Transcription | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference transcript | – | – | standard |
| M12 Evaluation | LRS2 validation | – | – | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

The best speech result among those comparisons comes from dropping motion features [[1]](#ref-1). That finding has a narrow interpretation. The lip encoder already sees moving mouths. Removing a second encoder dedicated to motion leaves temporal information available through the lip pathway. The result gives no reason to replace the video with still images.

The evaluation uses LRS2 validation clips [[1]](#ref-1). Choosing a fusion rule on those clips and reporting the winning score on them would give an optimistic estimate of the selected design. The ordering on a separate test set is the practical question.

## What the field needs next

- M06. Give the lip-only and combined systems identical token budgets and training examples. Compare addition with a learned gate and report paired word errors on untouched clips.
- M06. Keep the number of tokens fixed and shuffle the frames within each group. Separate errors on short words from errors on longer words to test whether local timing drives the gain.

## Questions for the authors

Which words become correct when motion is removed? Do those corrections cluster in clips with head turns, where the motion signal might describe the speaker’s pose better than the mouth?

## Appendix: literature search

### avsr-encoder-compression

Inclusion rule: sentence-level visual or audiovisual speech recognition classified by compression of the recognizer. Of 7,345 slot-filled studies, 83 were pattern matches. In the historical subset, 262 of 266 lacked a recorded compression stage. This count does not measure temporal token merging. Full texts: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [dual-stream-visual-perception-for-high-frame-rate-video-understanding.bib](dual-stream-visual-perception-for-high-frame-rate-video-understanding.bib).

1. <a id="ref-1"></a>Li, Y., Sun, G., Zhai, Z., Zhang, C. “Dual Stream Visual Perception for High-Frame-Rate Video Understanding.” *arXiv*, 2026. arXiv:[2612.21727](https://arxiv.org/abs/2612.21727).
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *arXiv*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels)
3. <a id="ref-3"></a>Li, Y., Tang, C., Zhuang, J., Yang, Y., Sun, G., Li, W., et al. “Improving LLM Video Understanding with 16 Frames Per Second.” *arXiv*, 2025. arXiv:[2503.13956](https://arxiv.org/abs/2503.13956).
