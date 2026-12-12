# BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0

Kim, Piao, Lee, Kang · IEEE EMBS International Conference on Biomedical and Health Informatics (BHI) · 2023 · [doi:10.1109/BHI58575.2023.10313388](https://doi.org/10.1109/BHI58575.2023.10313388) · [arXiv:2312.13600](https://arxiv.org/abs/2312.13600)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One patient, 12 Korean words x 12 repetitions, about 1 min of training data | Few clinical participants, several minutes or more each |  | ● Standard (About 1 min against 8.5-12.7 min per participant in [@angrick2019speech].) |
| M02 Teacher signal | Mel regression plus L2 loss to wav2vec 2.0 features of the speech | Paired-audio regression of acoustic or vocoder targets | 8 of 12 | ● Standard (Gain inside the 95% intervals; speech-encoder target existed [@wang2023distributed].) |
| M03 Train / calibrate | Frozen wav2vec 2.0 feature extractor on each upsampled ECoG channel | No speech-pretrained network on the neural path | 9 of 15 | ▲ Ahead (First frozen speech-pretrained front end on raw ECoG (Appendix); ablation intervals overlap.) |
| M04 Use-time act | Overt speech | Overt speech |  | ● Standard (–) |
| M05 Sensing | 8-contact strip, left parietal cortex | ECoG grids or strips |  | ● Standard (–) |
| M06 Decoding | 13-bin mel via GRU encoder and pre-LN transformers | 40- or 80-bin log-mel regression |  | ● Standard (–) |
| M07 Runtime aids | None | None in acoustic synthesis |  | – Not applicable (–) |
| M08 Output | Pretrained HiFi-GAN | Neural vocoder or unit concatenation |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Recorded speech of the same trials | Recorded speech of the same trials |  | ● Standard (–) |
| M12 Evaluation | RMSE, MCD, correlation, naturalness MOS; 95% intervals | Correlation or MCD with cross-validation |  | ● Standard (No intelligibility test; correlation depends on mel resolution.) |
| M13 Hardware & limits | Epilepsy-monitoring patient | Epilepsy-monitoring patients |  | ● Standard (–) |

</details>

## Verdict

No earlier result shares BrainTalker's measure: its correlation of 0.90 [[1]](#ref-1) is on 13 mel bins for 12 Korean words from one participant with about one minute of training data, while the earlier figures it contrasts with reach r = 0.69 only for the best of six participants, on 40 log-mel bins and 8.5 to 12.7 minutes per participant [[2]](#ref-2); on its own recording it beats a re-implemented [concurrent] transformer decoder [[3]](#ref-3) (0.86; naturalness MOS 1.84 against 2.31), and no later work reports on this recording. The transfer itself (M03) is ahead in a narrow sense: none of the 10 classifiable earlier decoders applies a frozen speech-pretrained extractor to the raw neural signal as its input front end (Appendix), although Brain2Char had already trained an ECoG encoder through a frozen pretrained recognizer [[4]](#ref-4). The latent feature loss (M02) is standard: a pretrained speech encoder already supplied ECoG training targets [[5]](#ref-5), and removing the loss moves the correlation from 0.90 to 0.88, inside the 95% intervals [[1]](#ref-1). The strongest overreach is the contrast with earlier correlations of 0.69 and 0.75: in the paper's own results, 80 instead of 13 mel bins lowers the correlation by 0.18 to 0.20, four to five times its lead over the baseline<!--calc-->. "Intelligible" speech (Sec. IV) rests on no intelligibility test, only naturalness MOS of 2.31 against 3.04 for vocoded ground truth [[1]](#ref-1).

## Against the field, component by component

### M03 Training: transfer from a speech-pretrained network

**Usual approach:** Earlier intracranial speech-synthesis decoders, and earlier neural decoders naming a speech-pretrained model, train the neural encoder on the participant's own recordings and keep any speech-pretrained network off the neural path, 9 of 10 classifiable ones (Appendix) [[2]](#ref-2). BrainTalker upsamples each ECoG channel from 2 kHz to 16 kHz and passes it through the frozen feature extractor of wav2vec 2.0 [[1]](#ref-1).

**State of the art:** No later ECoG synthesis result uses this design; the [concurrent] systems of 2023 apply speech self-supervised models to the audio [[6]](#ref-6), [[7]](#ref-7). In intracortical brain-to-text, a [later] 2025 study puts a pretrained wav2vec 2.0 behind a trained brain feature extractor and finds pretrained weights best (18.54% character error rate) [[8]](#ref-8).

The "first attempt" claim (Sec. I) holds only for the input front end (Appendix): the closest prior, Brain2Char, learned an ECoG encoder whose output fed a frozen pretrained DeepSpeech recognizer [[4]](#ref-4), and other earlier decoders put speech-pretrained networks on the audio side, as a wav2vec 2.0 target [[9]](#ref-9) or as a frozen HuBERT recognizer giving a CTC loss on synthesized speech [[10]](#ref-10). Verdict: ahead by design, for a frozen speech-pretrained extractor on raw ECoG. It is not shown that speech pretraining is what helps: the ablation swaps in a smaller transformer trained from scratch, does not say whether the latent loss stays, and its correlation of 0.86 ± 0.06 overlaps 0.90 ± 0.04, as do the RMSE and MCD intervals [[1]](#ref-1).

### M02 Training-only supervision: latent feature loss

**Usual approach:** 8 of 12 earlier intracranial speech-synthesis decoders regress acoustic, vocoder, formant or articulatory-then-acoustic targets from paired audio, 3 use unit selection, and 1 trains against a pretrained speech encoder's parameters [[5]](#ref-5) (Appendix); in EEG synthesis a frozen HuBERT recognizer already supplied a CTC training loss [[10]](#ref-10). BrainTalker adds to mel regression an L2 loss towards wav2vec 2.0 features of the paired speech [[1]](#ref-1).

**State of the art:** Heard-speech MEG and EEG decoders were trained against wav2vec 2.0 representations in 2022 [[9]](#ref-9); [concurrent] ECoG synthesis maps into wav2vec 2.0 space [[6]](#ref-6) or onto HuBERT units [[7]](#ref-7).

Without the loss, MCD is 5.77 ± 0.64 against 5.64 ± 0.88 and correlation 0.88 ± 0.04 against 0.90 ± 0.04 [[1]](#ref-1). The authors read this as "a performance decrease across all of the objective metrics" (Sec. III-D); every difference sits inside their intervals. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One patient, 12 Korean words x 12 repetitions, about 1 min of training data | Few clinical participants, several minutes or more each | – | standard |
| M02 Training-only supervision | Mel regression plus L2 loss to wav2vec 2.0 features of the speech | Paired-audio regression of acoustic or vocoder targets (8) | – | standard |
| M03 Training and adaptation | Frozen wav2vec 2.0 feature extractor on each upsampled ECoG channel | No speech-pretrained network on the neural path (9) | – | ahead |
| M04 Use-time action | Overt speech | Overt speech | – | standard |
| M05 Sensors | 8-contact strip, left parietal cortex | ECoG grids or strips | – | standard |
| M06 Processing and decoding | 13-bin mel via GRU encoder and pre-LN transformers | 40- or 80-bin log-mel regression | – | standard |
| M07 Lexicon and LM | None | None in acoustic synthesis | – | not applicable |
| M08 Output | Pretrained HiFi-GAN | Neural vocoder or unit concatenation | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Recorded speech of the same trials | Recorded speech of the same trials | – | standard |
| M12 Evaluation | RMSE, MCD, correlation, naturalness MOS; 95% intervals | Correlation or MCD with cross-validation | – | standard |
| M13 Device and cost | Epilepsy-monitoring patient | Epilepsy-monitoring patients | – | standard |

## Where the claims outrun the evidence

- The 0.9 is set against earlier maxima of 0.69 and 0.75 (Sec. I), yet resolution moves this metric more than the method: BrainTalker falls from 0.90 to 0.72 and the baseline from 0.86 to 0.66 at 80 bins [[1]](#ref-1). The authors chose 13 bins because of the small data; the comparison ignores it.
- "Intelligible" has no identification test behind it; the only listener test rates naturalness [[1]](#ref-1), though a 12-word closed set makes a forced-choice test easy.
- Unseen-word generalisation rests on one word, and the paper's own example shows it synthesized as another word of the set [[1]](#ref-1).
- The lead over the baseline is clear for MOS (1.84 ± 0.08 against 2.31 ± 0.09) but not for correlation (0.86 ± 0.04 against 0.90 ± 0.04), on about 23 test trials (11 seen, up to 12 unseen)<!--calc--> with one model per condition [[1]](#ref-1).

## What the field needs next

- M03: the same extractor with random frozen weights.
- M12: closed-set word identification by listeners or a recognizer, and correlations at 40 or 80 mel bins.
- M01: more participants, and more than one unseen word.

## Questions for the authors

- Does the ablation without wav2vec 2.0 keep the latent loss, and from which wav2vec 2.0 layer are the speech targets taken?
- How many training runs stand behind each row of Table II, and which data fixed the number of epochs?

## Appendix: literature search

- Window: prior before 2023-04-15; [concurrent] 2023-04-15 to 2024-04-15; [later] after 2024-04-15 (target first public 2023-10, conference version).
- M03 speech-pretrained-network-on-neural-input. Inclusion rule: speech decoders from neural recordings first public before 2023-04-15, labelled by where a network pretrained on speech audio sits: on the raw neural signal as input front end, after a neural encoder trained on the participant data, on the audio or output side only, or nowhere; image-pretrained networks are outside the boundary; encoding studies, reviews and name-only matches excluded; versions merged. Keyword matches over the main text of the whole collection (wav2vec, HuBERT, WavLM, data2vec or XLSR, or a pretrained recognizer such as DeepSpeech, Whisper or a pre-trained ASR, with at least 3 neural-recording mentions), pattern match: 186 unique studies, slot-filled 0; 44 first public before 2023-04-15, all read at the matching passage: 3 decoders [[4]](#ref-4), [[9]](#ref-9), [[10]](#ref-10), the rest author names, whispered speech, reference entries, reviews or encoding studies. Population: those 3 plus the 12 intracranial speech-synthesis decoders of the M02 population, 15 unique studies; 10 classifiable (confirmed): 6 use no speech-pretrained network, 3 use one only on the audio or output side, 1 trains an ECoG encoder through a frozen pretrained recognizer [[4]](#ref-4), 0 apply a speech-pretrained extractor to the raw neural signal; 5 without source text unclassified. [later] same family on brain-to-text: [[8]](#ref-8). [concurrent]: [[6]](#ref-6), [[7]](#ref-7) (speech models on the audio side). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10). Known-item recall 1.0 (6 of 6 seeds).
- M02 speech-latent-target (topic table). Inclusion rule: non-acoustic-to-speech synthesis supervised with paired speech, by direct spectral regression or by matching the latent of a speech encoder or autoencoder not used at test time; setting for this review: intracranial speech-synthesis decoders first public before 2023-04-15 (the 10-study decoder population of the topic table, plus the 2021 speech-encoder study and a 2022-08 ECoG study, both first public on bioRxiv), 12 unique studies. Topic table: 31 unique studies slot-filled, 40 unique studies pattern match (all signals). Labels in the 12-study population (confirmed for the 7 with source text): paired-audio regression 8, unit selection 3, pretrained speech-encoder target 1 [[5]](#ref-5). Counted apart (non-invasive): wav2vec 2.0 target for heard speech [[9]](#ref-9); CTC loss from a frozen HuBERT recognizer on synthesized speech [[10]](#ref-10). [concurrent]: [[6]](#ref-6), [[7]](#ref-7). Read in full: [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6). Known-item recall of the topic table: 1.0 on its earlier seeds; 0.0 (0 of 4) on this review's seeds, which enter from the M03 search and the decoder population.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Piao, Z., Lee, J., Kang, H. “BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0.” *2023 IEEE EMBS International Conference on Biomedical and Health Informatics (BHI)*, 2023, 1–5. doi:[10.1109/BHI58575.2023.10313388](https://doi.org/10.1109/BHI58575.2023.10313388). arXiv:[2312.13600](https://arxiv.org/abs/2312.13600). Target. [wiki: arxiv-2312.13600](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.13600/article.md)
2. <a id="ref-2"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior; bioRxiv 10.1101/478644; six participants, 40 log-mel bins, network trained on each participant's data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
3. <a id="ref-3"></a>Shigemi, K., Komeiji, S., Mitsuhashi, T., Iimura, Y., Suzuki, H., Sugano, H., et al. “Synthesizing Speech from ECoG with a Combination of Transformer-Based Encoder and Neural Vocoder.” *ICASSP 2023 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2023, 1–5. doi:[10.1109/ICASSP49357.2023.10097004](https://doi.org/10.1109/ICASSP49357.2023.10097004). Concurrent; the target's baseline, re-implemented by the target. [concurrent]
4. <a id="ref-4"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior; ECoG encoder trained through a frozen pretrained DeepSpeech recognizer (baseline DS_1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
5. <a id="ref-5"></a>Wang, R., Chen, X., Khalilian-Gourtani, A., Yu, L., Dugan, P., Friedman, D., et al. “Distributed feedforward and feedback cortical processing supports human speech production.” *Proceedings of the National Academy of Sciences*, 2023, 120(42), e2300255120. doi:[10.1073/pnas.2300255120](https://doi.org/10.1073/pnas.2300255120). Prior; first public as bioRxiv 10.1101/2021.12.06.471521 (2021-12); pretrained speech encoder supplies ECoG training targets. [wiki: pmc-10589651-ffwd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10589651-ffwd/article.md)
6. <a id="ref-6"></a>Li, J., Guo, C., Fu, L., Fan, L., Chang, E. F., Li, Y. “Neural2Speech: A Transfer Learning Framework for Neural-Driven Speech Reconstruction.” *arXiv*, 2023. arXiv:[2310.04644](https://arxiv.org/abs/2310.04644). Concurrent; ECoG during listening aligned to wav2vec 2.0 features of the audio. [concurrent] [wiki: arxiv-2310.04644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.04644/article.md)
7. <a id="ref-7"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037–1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). Concurrent; HuBERT units of a speech waveform as decoding targets. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
8. <a id="ref-8"></a>Fiedler, T., Hermann, L., Müller, F., Cohen, S., Chin, P., Friedrich, T., et al. “Teaching Wav2Vec2 the Language of the Brain.” *arXiv*, 2025. arXiv:[2501.09459](https://arxiv.org/abs/2501.09459). Later; pretrained wav2vec 2.0 behind a trained brain feature extractor, intracortical brain-to-text. [later] [wiki: arxiv-2501.09459](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.09459/article.md)
9. <a id="ref-9"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; MEG/EEG during listening; wav2vec 2.0 applied to the audio as contrastive target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
10. <a id="ref-10"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030–6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior; EEG; a frozen pretrained HuBERT recognizer supplies a CTC training loss on the synthesized voice. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)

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
- [`components/M02/speech-latent-target.csv`](../../components/M02/speech-latent-target.csv): M02 topic "speech-latent-target", every candidate paper with its decision (31 slot-filled, 40 pattern match, usual design in 10, 4 read in full)
- [`components/M03/speech-pretrained-network-on-neural-input.csv`](../../components/M03/speech-pretrained-network-on-neural-input.csv): M03 topic "speech-pretrained-network-on-neural-input", every candidate paper with its decision (0 slot-filled, 186 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.
- [Decoding of the speech envelope from EEG using the VLAAI deep neural network](../decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network/) (2023). Deep decoder, pooled training with fine-tuning, and unseen-subject and second-corpus tests are all standard; nonlinearity helps at equal span, but the block gain mixes depth with a longer EEG span.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
