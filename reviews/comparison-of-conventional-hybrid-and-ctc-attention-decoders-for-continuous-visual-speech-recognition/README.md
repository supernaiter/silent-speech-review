# Comparison of Conventional Hybrid and CTC/Attention Decoders for Continuous Visual Speech Recognition
David Gimeno-Gómez and Carlos-D. Martínez-Hinarejos · arXiv, 2024 · [arXiv:2402.13004](https://arxiv.org/abs/2402.13004)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Spoken sentences | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M02 Teacher signal | Transcripts | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M03 Train / calibrate | Decoder training subsets | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M04 Use-time act | Visible speech | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M05 Sensing | Video | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M06 Decoding | Hybrid versus CTC/Attention | Attention or sequence-to-sequence mentions | 291 of 633 | ● Standard (Established decoders change order as training data grow.) |
| M07 Runtime aids | Language models | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M08 Output | Sentence text | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M09 Confirmation | not reported | – |  | – Not applicable (Outside this comparison.) |
| M10 Correction | not reported | – |  | – Not applicable (Outside this comparison.) |
| M11 Eval reference | Reference transcripts | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M12 Evaluation | Word error rate | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |
| M13 Hardware & limits | Training time | – |  | ● Standard (Descriptive task condition shared by the two comparison arms. No external ranking inferred.) |

</details>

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
- [`components/M06/sentence-lipreading-sequence-objective.csv`](../../components/M06/sentence-lipreading-sequence-objective.csv): M06 topic "sentence-lipreading-sequence-objective", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AudioVSR: Enhancing Video Speech Recognition with Audio Data](../audiovsr-enhancing-video-speech-recognition-with-audio-data/) (2024). Below the best LRS3 lip reading at 433 labelled hours without a language model (26.0% vs 24.4%, BRAVEn 20.9% with more unlabelled data); zero-shot it trails OpenSR, and the generator saw LRS2 video.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
