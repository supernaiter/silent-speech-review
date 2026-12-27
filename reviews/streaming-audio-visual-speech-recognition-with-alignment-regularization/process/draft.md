# Streaming Audio-Visual Speech Recognition with Alignment Regularization
Pingchuan Ma, Niko Moritz, Stavros Petridis, Christian Fuegen and Maja Pantic · arXiv, 2022 · [arXiv:2211.02133](https://arxiv.org/abs/2211.02133)

## Verdict

At publication and today, the clearest measure of the cost of streaming is the authors’ LRS3 comparison: visual-only word error rises from 38.6% offline to 50.6% online [[1]](#ref-1). The earlier 58.9% visual-only result from Afouras and colleagues has no matching delay constraint, leaving the external ranking open [[2]](#ref-2). The useful advance for a speech interface is a concrete estimate of how much recognition suffers when the decoder has to commit with limited future context. The paper’s low audiovisual error rate hides the scale of that problem for someone relying on the camera alone.

## Against the field, component by component

### M13 Device and cost

**Usual approach:** Two of four reports in an early sample of online visual speech studies gave a latency, calculated delay or real-time factor. Both reports covered the same system. Ma and colleagues give enough timing detail to separate the wait for future frames from the time spent computing an answer [[1]](#ref-1).
**State of the art:** In 2018 Afouras and colleagues reported 59.9% word error on LRS3-TED for their visual sequence decoder and 58.9% with an external language model [[2]](#ref-2). The streaming score in the newer study improves on both point estimates. Differences in training data, decoder and language support prevent assigning that difference to the streaming design.

The more informative comparison holds the research group and benchmark fixed. Moving to streaming costs twelve percentage points of visual-only word error <!--calc-->. Even that result allows a substantial wait. The paper assigns 580 ms of algorithmic delay to the visual encoder, including 100 ms at the front end and 480 ms from the look-ahead window [[1]](#ref-1). The triggered attention decoder adds another 480 ms, giving 1,060 ms for the streaming audiovisual design [[1]](#ref-1). A user experiences the delay until a word becomes stable on screen. Encoder look-ahead measures only part of that interval.

The distinction matters because a system can process a minute of video in less than a minute and still make a person wait for each word. Throughput answers whether the system can keep up. A conversation also depends on how often the system revises words after displaying them.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spoken sentences | – | – | standard |
| M02 Training-only supervision | Transcript labels | – | – | standard |
| M03 Training and adaptation | LRS3 training | – | – | standard |
| M04 Use-time action | Visible speech | – | – | standard |
| M05 Sensors | Mouth video | – | – | standard |
| M06 Processing and decoding | Chunked attention and causal convolution | – | – | standard |
| M07 Lexicon and LM | Triggered attention | – | – | standard |
| M08 Output | Sentence text | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference transcripts | – | – | standard |
| M12 Evaluation | Word error rate | – | – | standard |
| M13 Device and cost | Streaming with bounded look-ahead | Timing reported in early online sample (2) | No matched ranking at fixed delay | standard |

## Where the claims outrun the evidence

The alignment result changes meaning when audio disappears. In the offline audiovisual comparison, adding the auxiliary losses moves word error from 2.2% to 2.0%. In the streaming audiovisual comparison both entries round to 2.6% [[1]](#ref-1). Those comparisons concern a decoder with access to both streams. The alignment targets draw on joint audiovisual evidence [[1]](#ref-1). They leave open whether a visual decoder alone would benefit from that supervision.

There is another change of conditions between the benchmark and a silent interface. Muting a video leaves the articulation of an audible utterance intact. A person deliberately mouthing the same words might use a different rhythm or range of movement. That distinction could change how much future context the decoder needs.

## What the field needs next

- M13. Vary the visual look-ahead while holding training data and search settings fixed. Report word error alongside the median and upper tail of time to the last revision of each word.
- M13. Record the same speakers reading paired sentences aloud and mouthing them silently. Compare both conditions with audio removed at identical delay budgets.

## Questions for the authors

Which words does the offline decoder rescue with later context? At the same delay, does a visual-only student trained with audiovisual alignment recover any of those words?

## Appendix: literature search

### streaming-lip-reading-decoding

Inclusion rule: video speech recognition with an online, streaming or real-time claim, with or without audio. Of 6,075 slot-filled studies, 25 were pattern matches. In the early historical subset, two of four reports supplied timing information. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [streaming-audio-visual-speech-recognition-with-alignment-regularization.bib](streaming-audio-visual-speech-recognition-with-alignment-regularization.bib).

1. <a id="ref-1"></a>Ma, P., Moritz, N., Petridis, S., Fuegen, C., Pantic, M. “Streaming Audio-Visual Speech Recognition with Alignment Regularization.” *arXiv*, 2022. arXiv:[2211.02133](https://arxiv.org/abs/2211.02133).
2. <a id="ref-2"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *arXiv*, 2018. arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition)
