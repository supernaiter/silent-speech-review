# Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition
David Gimeno-Gómez and Carlos-D. Martínez-Hinarejos · arXiv, 2024 · [arXiv:2402.13004](https://arxiv.org/abs/2402.13004)

## Verdict

At publication and today, the relevant comparison is the reversal within LRS2-BBC. With one hour of decoder training data the hybrid system gets 38.4% word error against 100.0% for CTC/Attention, but at 223 hours CTC/Attention leads 28.0% to 29.8% [[1]](#ref-1). Auto-AVSR’s earlier 19.1% on LRS3 used a different training budget and leaves the ranking at equal resources open [[2]](#ref-2). The practical advance is a way to decide when to keep an older decoder behind a pretrained visual encoder. A single score at the largest training budget would have led a team with only a few hours of labels to the wrong choice.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** In a historical sample of 633 sentence-level visual speech studies, 291 mentioned attention or sequence-to-sequence decoding. The useful move here is to give that family and a conventional hidden Markov system the same visual representation [[1]](#ref-1).
**State of the art:** In 2023 Auto-AVSR reduced visual-only word error on LRS3 from 33.0% to 19.1% as training and pretraining grew from 818 to 3,448 hours [[2]](#ref-2). That comparison asks how far additional training material can take a recognizer. Gimeno-Gómez and Martínez-Hinarejos ask what a team can do with the features it already has.

The answer depends on the corpus. With five hours on LRS2-BBC, the hybrid and CTC/Attention systems respectively give 31.9% and 35.1% word error. On LRS3-TED the same budget gives 59.4% and 98.0% [[1]](#ref-1). Both datasets contain English speech [[1]](#ref-1). Language alone therefore fails to explain how far apart the decoders are.

With 437 hours on LRS3-TED, CTC/Attention reaches 50.0% against 53.5% for the hybrid system [[1]](#ref-1). This second reversal strengthens the case for drawing a learning curve before choosing a decoder. It also argues against treating the near tie on LRS2-BBC at ten hours as a general threshold [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Spoken sentences | – | – | standard |
| M02 Training-only supervision | Transcripts | – | – | standard |
| M03 Training and adaptation | Decoder training subsets | – | – | standard |
| M04 Use-time action | Visible speech | – | – | standard |
| M05 Sensors | Video | – | – | standard |
| M06 Processing and decoding | Hybrid versus CTC/Attention | Attention or sequence-to-sequence mentions (291) | No matched external ranking | standard |
| M07 Lexicon and LM | Language models | – | – | standard |
| M08 Output | Sentence text | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Reference transcripts | – | – | standard |
| M12 Evaluation | Word error rate | – | – | standard |
| M13 Device and cost | Training time | – | – | standard |

## Where the claims outrun the evidence

An hour of decoder training data tells us little about the total amount of speech the system has seen. The visual encoder’s pretraining included LRS3-TED [[1]](#ref-1). The five-hour result on that corpus therefore measures the cost of learning to read out an existing representation. A team collecting video for a language absent from pretraining faces a different problem.

The Spanish LIP-RTVE comparison makes the distinction concrete. Even at nine hours the hybrid system scores 66.2% word error against 89.0% for CTC/Attention [[1]](#ref-1). The authors point to the possible influence of the word-level language model [[1]](#ref-1). That matters because a dictionary and a strong text model can resolve ambiguities that the visual features leave open. The comparison bundles those resources with differences in alignment and output units. It leaves the source of the hybrid advantage unsettled.

## What the field needs next

- M06. Repeat each budget with several nested samples of the same speakers and with new speakers. Report how often each decoder wins across the samples.
- M06. Keep the visual features fixed and decode with and without external text support trained on the same transcripts. Separate errors on words seen in training from errors on new words.

## Questions for the authors

Which substitutions account for the largest part of the five-hour gap on LRS3-TED? Does the hybrid system still lead when both decoders receive the same vocabulary constraints?

## Appendix: literature search

### sentence-lipreading-sequence-objective

Inclusion rule: sentence-level or open-vocabulary speech decoding from lip or face video. Of 7,345 slot-filled studies, 633 were pattern matches. The 291 attention or sequence-to-sequence mentions are an upper bound within that sample. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [comparison-of-conventional-hybrid-and-ctc-attention-decoders-for-continuous-visual-speech-recognition.bib](comparison-of-conventional-hybrid-and-ctc-attention-decoders-for-continuous-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition.” *arXiv*, 2024. arXiv:[2402.13004](https://arxiv.org/abs/2402.13004).
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *arXiv*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels)
