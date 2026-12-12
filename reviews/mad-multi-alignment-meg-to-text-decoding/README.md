# MAD: Multi-Alignment MEG-to-Text Decoding

Yang Y, Jo H, Duan Y, Zhang Q, Zhou J, Hu X, Lee WH, Xu R, Xiong H. arXiv preprint, 2024. [arXiv:2406.01512](https://arxiv.org/abs/2406.01512)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening to four English stories | Listening to speech or stories |  | ● Standard (Perception task; the authors note it differs from silent speech (v1 Sec. 5).) |
| M02 Teacher signal | Mel CLIP loss and MMD to Whisper encoder states of the heard audio; text loss dropped in the best model | Text labels only | 2 of 3 | ● Standard (Speech-derived auxiliary target for a text decoder exists on ECoG (Makin et al. 2020); 0 of 3 earlier listened-speech text decoders; no text-only row with the same trainable module.) |
| M03 Train / calibrate | 27 listeners pooled; brain module trained; encoder described as AdaLoRA-tuned (Sec. 3.1) but listed as untrained in Tables 2 and 4; 5 epochs | Pooled or per-subject training |  | ● Standard (LoRA on the encoder overfits, as the authors report (Sec. 4.5).) |
| M04 Use-time act | Perception only | Perception |  | – Not applicable (Offline listening study.) |
| M05 Sensing | MEG-MASC MEG, 1-40 Hz, 100 Hz | Laboratory MEG or EEG |  | ● Standard (Dataset as released.) |
| M06 Decoding | Brain module of Défossez et al. feeding a pretrained Whisper encoder-decoder | Recogniser trained on brain features |  | ● Standard (Same route as the group's [concurrent] NeuSpeech; brain module from Défossez et al.) |
| M07 Runtime aids | Whisper decoder, no external language model | No external language model |  | ● Standard (Generation without word timings.) |
| M08 Output | Open-vocabulary text from 4-second windows | Text |  | ● Standard (Window text, not sentence-aligned output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Story transcripts aligned to 4-second windows | Stimulus transcripts |  | ● Standard (No sentence overlap between train and test stories (Table 1).) |
| M12 Evaluation | Held-out story, noise input and random-sentence baselines, no teacher forcing; no repeated runs | Test text seen in training, no brain-free control | 2 of 3 | ● Standard (Margin over random sentences 1.00 BLEU-1 (rescored MAD row against v1 baselines); ROUGE-1, BERTScore and CER below random sentences.) |
| M13 Hardware & limits | Laboratory MEG, offline | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

As its authors claim (v1 Sec. 1), MAD [[1]](#ref-1) was the first decoder to generate text from listened MEG on unseen text without word timings; the one earlier listened-MEG text decoder needs word timings [[2]](#ref-2) (Appendix). It reported 10.44 BLEU-1 in June 2024 (v1 Abstract) and reports 6.86 now against 5.86 for random test sentences (Table 2); the best result under the same condition is the group's [concurrent] NeuGPT at 12.92 BLEU-1, whose CER of 99.8 is worse than random sentences (87.30) [[3]](#ref-3). The changed component, the training target (M02), is standard: a speech-derived auxiliary target for a text decoder dates from ECoG work in 2020 [[4]](#ref-4) and is new only among listened-speech decoders (0 of 3, Appendix). The headline does not support "significantly outperforming" (Abstract): MAD leads random sentences by 1.00 BLEU-1<!--calc--> and trails them on ROUGE-1, BERTScore and CER, and v2 rescored only the MAD rows (10.44 to 6.86) while the baselines kept their v1 values (v1 and v2 Table 2). The claim that speech alignment beats text alignment (Sec. 1) lacks a text-only row on the same trainable module (Table 4).

## Against the field, component by component

### M02 Training-only supervision: speech-derived alignment targets

**Usual approach:** Two of the 3 earlier decoders that generate language from listened scalp EEG or MEG train on text labels only, both from one lab on a fixed sentence set [[5]](#ref-5), [[6]](#ref-6); the third aligns MEG contrastively to language-model word embeddings, with word timings given [[2]](#ref-2) (Appendix). MAD aligns to the heard audio's Mel spectrogram and Whisper encoder states and drops the text loss (Sec. 3.2, Table 4).

**State of the art:** On the same split without word timings, the group's [concurrent] NeuGPT (2024) reports 12.92 BLEU-1 and lists MAD at 6.94 [[3]](#ref-3).

A speech-derived target for a text decoder predates MAD in another signal: Makin et al. trained an ECoG encoder "to emit values close to the target MFCCs" of read-aloud speech as an auxiliary loss discarded at test [[4]](#ref-4) (Appendix). MAD moves it to listened MEG and Whisper states, reusing the retrieval alignment of Défossez et al. [[7]](#ref-7) and the Whisper route of the [concurrent] NeuSpeech [[8]](#ref-8). Verdict: standard, since the design exists elsewhere and its transfer is not shown above chance (M12).

Adding the Mel loss to the encoder-state loss gives +0.44 BLEU-1, called "marginal but consistent" (Sec. 4.5) on one comparison<!--calc-->; adding the text loss lowers BLEU-1 to 4.35 or 4.29 (Table 4). The "superiority of aligning with speech over text" (Sec. 1) rests on these rows and on NeuSpeech, which trains LoRA; no text-only row trains the brain module (Tables 2 and 4). v1 concluded the opposite, "with the triplet loss playing a crucial role" (v1 Sec. 6), against its own Table 4 (10.09 to 6.15).

### M12 Evaluation: margin over brain-free baselines

**Usual approach:** Two of the 3 earlier listened-speech text decoders test on sentences also in training, with no brain-free control [[5]](#ref-5), [[6]](#ref-6); the third holds out a session and scores against language-model-only nulls [[2]](#ref-2) (Appendix).

**State of the art:** NeuGPT [concurrent] (12.92 BLEU-1, above). With word onsets given, Jayalath et al. (2025, [later]) reach 0.18 BLEU against 0.07 for MAD and 0.06 for random sentences quoted in the same table [[9]](#ref-9), but their split is described two ways (Table 6) and a [later] analysis finds word-onset gains "largely reproducible without any brain data" [[10]](#ref-10).

Wang et al. already scored held-out text against a brain-free null [[2]](#ref-2), so the protocol is standard. The controls still undo the main conclusion: against random sentences MAD gains 1.00 BLEU-1 (17% relative<!--calc-->) and loses on ROUGE-1 (6.93 vs 7.20), BERTScore (83.39 vs 83.73) and CER (89.82 vs 87.30, Table 2). The noise control (3.87) falls below random sentences, so it bounds only a degenerate decoder. No row reports repeated runs (Sec. 4.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening to four English stories | Listening to speech or stories | – | standard |
| M02 Training-only supervision | Mel CLIP loss and MMD to Whisper encoder states of the heard audio; text loss dropped in the best model | Text labels only, of 3 earlier listened-speech text decoders (2) | NeuGPT 12.92 BLEU-1, same split, no word timings, 2024 [concurrent] [[3]](#ref-3) | standard |
| M03 Training and adaptation | 27 listeners pooled; brain module trained; encoder described as AdaLoRA-tuned (Sec. 3.1) but listed as untrained in Tables 2 and 4; 5 epochs | Pooled or per-subject training | – | standard |
| M04 Use-time action | Perception only | Perception | – | not applicable |
| M05 Sensors | MEG-MASC MEG, 1-40 Hz, 100 Hz | Laboratory MEG or EEG | – | standard |
| M06 Processing and decoding | Brain module of Défossez et al. feeding a pretrained Whisper encoder-decoder | Recogniser trained on brain features | – | standard |
| M07 Lexicon and LM | Whisper decoder, no external language model | No external language model | – | standard |
| M08 Output | Open-vocabulary text from 4-second windows | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Story transcripts aligned to 4-second windows | Stimulus transcripts | – | standard |
| M12 Evaluation | Held-out story, noise input and random-sentence baselines, no teacher forcing; no repeated runs | Test text seen in training, no brain-free control, of 3 (2) | NeuGPT 12.92 BLEU-1, CER 99.8, no word timings, 2024 [concurrent] [[3]](#ref-3) | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- The headline BLEU-1 fell from 10.44 (v1 Table 2) to 6.86 (v2 Table 2), a 34% drop<!--calc-->, while random sentences (5.86), NeuSpeech (5.49), the noise control (3.87) and the teacher-forced rows kept their v1 values and every BLEU-1 in Table 4 changed; NeuGPT lists 6.94 [[3]](#ref-3), so the margins may mix two scorers.
- "Significantly surpasses the previous state-of-the-art" (Sec. 1): no significance test, and NeuSpeech at 5.49 is below random sentences (Table 2).
- The encoder is "fine-tuned efficiently using AdaLoRA" (Sec. 3.1), yet Tables 2 and 4 list only the brain module as trainable for the best model.
- The Lm+Le row gives Self-BLEU 85.66 in Table 2 and 85.28 in Table 4; the CER citation is a 1991 phylogenetics study (Sec. 6, reference 18).

## What the field needs next

- M12: all metrics against random sentences under one scorer, with seeds and shuffled MEG.
- M02: a text-loss-only model with the same trainable module.

## Questions for the authors

- Why did only the MAD BLEU-1 values change between versions, and were the baselines rescored with the same implementation and tokenisation?
- Is the Whisper encoder trained in the best model, and how many runs underlie each row?

## Appendix: literature search

- M02 listened-speech-text-decoder-speech-derived-training-target. Inclusion rule: decoders of listened (heard) speech from scalp EEG or MEG whose output is generated language or acoustic speech; closed-set classification or retrieval, envelope reconstruction, attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets, re-evaluations, reviews and neurophysiology excluded; versions merged by title; works the target cites screened by the same rule. Prior = first public before 2023-12; [concurrent] 2023-12 to 2024-12; [later] after. Population from the topic table listened-speech-noninvasive-text-decoding-route: slot-filled 7,345 unique studies scanned, keyword matches 95 unique studies (main text), 356 records all decided; Krishna et al. 2020 (arXiv 2001.00501) excluded as production (spoken data sets A and B); 4 prior studies, 3 with text output. Designs among the 3: text labels only 2 (one lab, same sentence set), contrastive alignment to language-model word embeddings 1 [[2]](#ref-2), speech-derived target 0. [concurrent]: NeuSpeech, text labels through Whisper [[8]](#ref-8); NeuGPT [[3]](#ref-3). Any signal: keyword matches (main text, first public before 2024) 30 non-invasive and 28 intracranial studies, none with the design; a known cross-signal item has it: Makin et al. 2020, MFCC auxiliary loss for an ECoG text decoder of read-aloud sentences [[4]](#ref-4). Retrieval with a speech-model target: [[7]](#ref-7). Read at the deciding passages: [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3). Known-item recall 1.0 (8 of 8).
- M12 listened-speech-text-generation-test-controls. Inclusion rule: the same population and window as M02. Keyword matches 95 unique studies (main text). Designs among the 3 prior text decoders: test text also in training without a brain-free control 2, held-out session with a language-model-only null 1, random-sentence baseline 0, repeated runs 0. Read at the deciding passages: [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[3]](#ref-3), [[9]](#ref-9), [[10]](#ref-10). Known-item recall 1.0 (8 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv preprint*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Target. First public as arXiv:2406.01512v1 (3 Jun 2024); compared with v2 (26 Dec 2025), which revises the headline BLEU-1. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
2. <a id="ref-2"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
3. <a id="ref-3"></a>Yang, Y., Duan, Y., Jo, H., Zhang, Q., Xu, R., Parker Jones, O., et al. “NeuGPT: Unified multi-modal Neural GPT.” *arXiv preprint*, 2024. arXiv:[2410.20916](https://arxiv.org/abs/2410.20916). Same group as the target. [concurrent] [wiki: arxiv-2410.20916](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.20916/article.md)
4. <a id="ref-4"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md)
5. <a id="ref-5"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
6. <a id="ref-6"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
7. <a id="ref-7"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
8. <a id="ref-8"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Same group as the target; cited by it as [8]. [concurrent] [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
9. <a id="ref-9"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
10. <a id="ref-10"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)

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
- [`components/M02/listened-speech-text-decoder-speech-derived-training-target.csv`](../../components/M02/listened-speech-text-decoder-speech-derived-training-target.csv): M02 topic "listened-speech-text-decoder-speech-derived-training-target", every candidate paper with its decision (7345 slot-filled, 95 pattern match, usual design in 2, 8 read in full)
- [`components/M12/listened-speech-text-generation-test-controls.csv`](../../components/M12/listened-speech-text-generation-test-controls.csv): M12 topic "listened-speech-text-generation-test-controls", every candidate paper with its decision (7345 slot-filled, 95 pattern match, usual design in 2, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
