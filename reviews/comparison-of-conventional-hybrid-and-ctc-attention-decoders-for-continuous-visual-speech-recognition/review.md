# Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition
David Gimeno-Gómez and Carlos-D. Martínez-Hinarejos · arXiv, 2024 · [arXiv:2402.13004](https://arxiv.org/abs/2402.13004)

## Verdict

The clearest finding is a reversal on LRS2-BBC between two complete systems. Their language models and alignment procedures differ, so the comparison cannot isolate decoder architecture [[1]](#ref-1). With one hour of decoder training data the hybrid neural network and hidden Markov model (DNN-HMM) gets 38.4% word error against 100.0% for CTC/Attention, but at 223 hours CTC/Attention has the lower point estimate, 28.0% to 29.8% [[1]](#ref-1). Auto-AVSR’s earlier 19.1% on LRS3 used a different training budget and leaves the ranking at equal resources unresolved both at publication and today [[2]](#ref-2). For a team with a pretrained encoder and few hours of decoder training data, the hybrid system is worth testing even when the full-data comparison favors CTC/Attention.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** In 633 records matched by the search in the Appendix, 291 contained references to attention or sequence-to-sequence decoding. The useful move here is to give that family and a conventional hidden Markov system the same visual representation [[1]](#ref-1).
**State of the art:** As a historical comparison, in 2023 Auto-AVSR reduced visual-only word error on LRS3 from 33.0% to 19.1% as training and pretraining grew from 818 to 3,448 hours [[2]](#ref-2). That comparison asks how far additional training material can take a recognizer. Gimeno-Gómez and Martínez-Hinarejos ask what a team can do with the features it has.

Tables 1–3 report hours used to train the systems, then word error and training time for DNN-HMM followed by CTC/Attention [[1]](#ref-1). With five hours on LRS2-BBC, the hybrid and CTC/Attention systems respectively give 31.9% and 35.1% word error [[1]](#ref-1). On LRS3-TED the same budget gives 59.4% and 98.0% [[1]](#ref-1). Both datasets contain English speech [[1]](#ref-1). Even within one language the gap varies sharply.

With 437 hours on LRS3-TED, CTC/Attention reaches 50.0% against 53.5% for the hybrid system [[1]](#ref-1). At ten hours, LRS2-BBC is nearly tied (31.5% versus 31.7%), while LRS3-TED still favors the hybrid (57.4% versus 67.2%) [[1]](#ref-1). The paper reports 95% confidence intervals for individual scores [[1]](#ref-1). The change in their order does not establish a precise crossover or a significant difference between systems.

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

An hour of decoder training data tells us little about the total amount of speech the system has seen. The visual encoder’s pretraining included LRS3-TED [[1]](#ref-1). Five hours on that corpus describes the decoder training budget alone. A team collecting video for a language absent from pretraining faces a different problem.

For Spanish LIP-RTVE, the authors adapted the encoder using one hour of Spanish data [[1]](#ref-1). Even at nine hours the hybrid system scores 66.2% word error against 89.0% for CTC/Attention [[1]](#ref-1). When the authors fine-tuned the entire end-to-end system on the full training set, word error fell to around 60% [[1]](#ref-1). That run took more than six times as long to train as the hybrid [[1]](#ref-1). The authors point to the possible influence of the word-level language model [[1]](#ref-1). That matters because a dictionary and a strong text model can resolve ambiguities that the visual features leave open. Both systems use a Transformer language model, but the hybrid also uses a word trigram before rescoring [[1]](#ref-1). It leaves the source of the hybrid advantage unsettled.

## What the field needs next

- M06. Repeat each budget with several nested samples of the same speakers and with new speakers. Report how often each decoder wins across the samples.
- M06. Keep the visual features fixed and decode with and without external text support trained on the same transcripts. Separate errors on words seen in training from errors on new words.

## Questions for the authors

Which substitutions account for the largest part of the five-hour gap on LRS3-TED? Does the hybrid system still lead when both decoders receive the same vocabulary constraints?

## Appendix: literature search

### sentence-lipreading-sequence-objective

Inclusion rule: sentence-level or open-vocabulary speech decoding from lip or face video. Of 7,345 slot-filled studies, 633 were pattern matches. The 291 attention or sequence-to-sequence mentions set an upper bound on confirmed uses among those hits because a mention may describe prior work. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. “Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition.” *arXiv*, 2024. arXiv:[2402.13004](https://arxiv.org/abs/2402.13004).
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *arXiv*, 2023. arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels)
