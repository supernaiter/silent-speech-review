# Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer

Maxime Burchi, Krishna C. Puvvada, Jagadeesh Balam, Boris Ginsburg, Radu Timofte. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891) [arXiv:2405.12983](https://arxiv.org/abs/2405.12983)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech in TED and YouTube video | Voiced speech |  | ● Standard (LRS3, MuAViC, VoxCeleb2, AVSpeech.) |
| M02 Teacher signal | Whisper and Fast Conformer XXL transcripts of 3,910 h video, 6 languages | Human transcripts only; of 16 prior cross-language studies | 15 of 16 | ▲ Ahead (Ahead by result; same labelling in concurrent lip reading.) |
| M03 Train / calibrate | English-initialised encoders; 30% modality dropout; EMA | Fine-tuning from pretrained encoders |  | ● Standard (Modality dropout as AV-HuBERT.) |
| M04 Use-time act | Voiced speech; noise added at test | Voiced speech |  | ● Standard (Babble and white noise.) |
| M05 Sensing | Grayscale 88x88 lip crops; mel-spectrogram audio | Lip crops plus microphone |  | ● Standard (RetinaFace and FAN landmarks.) |
| M06 Decoding | Fast Conformer, early fusion, hybrid CTC/RNN-T | No joint CTC/transducer; of 7 prior transducer systems | 7 of 7 | ● Standard (Added CTC: 0.2 points AV, 1.8 V; one run.) |
| M07 Runtime aids | No external language model | Neural LM or none |  | ● Standard (Aggregated tokenizer, language token range.) |
| M08 Output | Text in 6 languages; 256 subwords per language | Subword text |  | ● Standard (One multilingual model or one per language.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 and MuAViC test splits | Public splits |  | ● Standard (Original splits.) |
| M12 Evaluation | WER clean, babble and white noise; one run each | Noise at stated SNRs, no spread |  | ● Standard (No seeds or spread; normaliser unstated.) |
| M13 Hardware & limits | 119M to 197M parameters; NeMo release announced | Cost often reported |  | ● Standard (Compute not stated.) |

</details>

## Verdict

On clean LRS3 the paper's [[1]](#ref-1) 0.8% audio-visual word error rate (WER) was level with the best earlier result, Auto-AVSR's 0.9% [[2]](#ref-2) (Table 2), a 0.1-point gap from one run each, and is now behind the [concurrent] Whisper-Flamingo's 0.76% [[3]](#ref-3) and DoubleHelix's 0.68% [[4]](#ref-4); on clean MuAViC its multilingual audio-visual model cut the average over Spanish, French, Portuguese, Italian and German from 24.4% to 12.5% (Table 4), which the [later] mWhisper-Flamingo matches at 12.5% [[5]](#ref-5) <!--calc-->. The component that carries the multilingual result is the training labels (M02), ahead by result: with the model fixed, generated transcriptions move the multilingual average from 18.1% to 12.5% and German from 46.8% to 23.6% (Table 4). The hybrid CTC/RNN-T objective (M06) is new to lip reading but gains 0.2 points audio-visual from one run per setting (Table 5): standard. The strongest overreach is noise robustness: under babble, the training noise, it trails Auto-AVSR at every SNR (6.7% against 5.6% at -7.5 dB, Table 3).

## Against the field, component by component

### M02 Training-only supervision: generated multilingual transcripts

**Usual approach:** Of 16 earlier lip-reading and audio-visual recognizers that share or transfer a model across languages, 15 train on human transcripts only, such as the MuAViC AV-HuBERT baselines [[6]](#ref-6); one, Ma et al. [[7]](#ref-7), labels language-identified English AVSpeech with English ASR models and uses it only to pretrain the other languages; none trains on automatic transcripts in the target language (Appendix). For English, Afouras et al. distilled lip readers from ASR outputs [[8]](#ref-8) and Auto-AVSR added ASR-transcribed VoxCeleb2 and AVSpeech [[2]](#ref-2). The paper applies this per language with Whisper Large: 3,910 generated hours, 1,228 non-English (Table 1) <!--calc-->.

**State of the art:** The [later] mWhisper-Flamingo (2025) averages 12.5% on these five languages, fine-tuned on MuAViC alone [[5]](#ref-5) <!--calc-->, against 12.2% monolingual here (Table 4); the best earlier result was 24.4% [[6]](#ref-6).

The 11.9-point lead over that baseline, 49% relative <!--calc-->, is not label-matched: 2,467 against 4,957 hours (Table 4). The matched comparison is inside the paper: the same multilingual model goes from 18.1% to 12.5%, 31% relative <!--calc-->, and German, with 10 human-labelled hours, from 46.8% to 23.6% (Table 4). The 5.6-point average gain is about nine times the 0.6-point ten-run spread Ma et al. report for a Spanish lip reader [[7]](#ref-7), a different task, so this only indicates that it exceeds run variation <!--calc-->. The [concurrent] Yeo et al., public on 15 Sep 2023, one day inside the window, applied the same Whisper labelling to French, Italian, Spanish and Portuguese lip reading [[9]](#ref-9); the paper extends it to audio-visual recognition and German. Ahead by result, not by design.

The labels transfer Whisper: it scores 11.5% clean against the student's 12.5% and 20.4% against 23.6% on German; the student wins only in noise, 35.7% against 63.7% (Table 4).

### M06 Processing: hybrid CTC/RNN-T objective

**Usual approach:** Sentence-level lip reading trains one sequence loss or hybrid CTC/attention; none of the seven earlier systems that train a neural transducer also trains it jointly with CTC (Appendix). SimulLR pre-trains with CTC, then trains the transducer [[10]](#ref-10); Makino et al. train a transducer alone [[11]](#ref-11).

**State of the art:** The lowest LRS3 audio-visual WER, 0.68% (2026), comes from a language-model decoder, not a transducer [[4]](#ref-4).

With LRS3-only training, the added CTC loss moves the transducer from 1.9% to 1.7% audio-visual, 1.8% to 1.6% audio-only and 47.7% to 45.9% visual-only (Table 5), one run each; the authors call the help slight (Sec. 3.5). All three move the same way, by 0.2 points (audio-visual, audio-only) and 1.8 points (visual-only), with no spread reported. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TED and YouTube video | Voiced speech | – | standard |
| M02 Training-only supervision | Whisper and Fast Conformer XXL transcripts of 3,910 h video, 6 languages | Human transcripts only; of 16 prior cross-language studies (15) | [[5]](#ref-5) 12.5% on the same five languages; 24.4% before [[6]](#ref-6) | ahead |
| M03 Training and adaptation | English-initialised encoders; 30% modality dropout; EMA | Fine-tuning from pretrained encoders | – | standard |
| M04 Use-time action | Voiced speech; noise added at test | Voiced speech | – | standard |
| M05 Sensors | Grayscale 88x88 lip crops; mel-spectrogram audio | Lip crops plus microphone | – | standard |
| M06 Processing and decoding | Fast Conformer, early fusion, hybrid CTC/RNN-T | No joint CTC/transducer; of 7 prior transducer systems (7) | – | standard |
| M07 Lexicon and LM | No external language model | Neural LM or none | – | standard |
| M08 Output | Text in 6 languages; 256 subwords per language | Subword text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 and MuAViC test splits | Public splits | – | standard |
| M12 Evaluation | WER clean, babble and white noise; one run each | Noise at stated SNRs, no spread | [[4]](#ref-4) 0.68% LRS3 AV | standard |
| M13 Device and cost | 119M to 197M parameters; NeMo release announced | Cost often reported | – | standard |

## Where the claims outrun the evidence

- **"New state-of-the-art" on LRS3.** The lead is 0.1 point, one run per model, no seeds or spread (Tables 2-6); audio-only reaches 0.7% (Table 2).
- **Noise robustness.** "Similar audio robustness" (Sec. 3.3) holds for white noise (21.4% against 24.2% at -7.5 dB), not babble, worse at all five SNRs (Table 3).
- **"28%" over Whisper.** The figure is 28 points absolute, 63.7% to 35.7%, 44% relative <!--calc--> (Table 4); on clean audio Whisper is better.
- **"Trained solely on human-labeled transcriptions"** (Sec. 3.4). These 3,735-hour models start from English encoders trained on 2,681 generated hours (Tables 1 and 4).
- **Different scorers.** The authors' Whisper scores French at 9.4% (Table 4), MuAViC's Whisper Large V2 12.7% [[6]](#ref-6); with version, decoding and normaliser unstated, margins over copied baselines may carry these differences.

## What the field needs next

- M02: equal hours of human and Whisper transcripts per language, with the labeller's error beside the student's.
- M06: hybrid against transducer alone at the full 3,116 hours, three or more seeds.
- M12: a shared noisy MuAViC protocol with babble at test and one released scorer.

## Questions for the authors

- Which text normaliser scores Tables 2 and 4, and which Whisper decoding produced the Whisper rows?
- How many runs stand behind each table, and with which seeds?
- Were generated transcripts filtered, and how many segments were dropped?
- Were checkpoints and the CTC weight of 0.3 chosen on validation data?

## Appendix: literature search

- Setting and dates: first public 2024-03 (arXiv v1, 14 Mar 2024); prior before 2023-09-14, [concurrent] 2023-09-14 to 2024-09-14, [later] after 2024-09-14. Whisper-Flamingo's 0.76% is from its arXiv revision of November 2024.
- M02, romanized-and-automatic-label-supervision-multilingual-avsr (topic table, appended). Inclusion rule: multilingual lip-reading, VSR and AVSR decoders with text output that share or transfer a model across languages, merged by real title and re-dated against 2024-03; each prior labelled by the source of its non-English training transcripts. Counts: 31 unique studies slot filled; 95 unique studies with keyword matches (pattern match). Population: prior 16, [concurrent] 10, [later] 7; the prior set keeps every study of the topic's setting, including four word-level, command or lip-to-speech systems whose cross-language step uses human labels. Prior designs (confirmed): human transcripts only 15; automatic English transcripts for cross-language pretraining 1 [[7]](#ref-7); automatic target-language transcripts 0. [Concurrent] with that design: [[9]](#ref-9) and ViSpeR. English-only priors with automatic labels, outside the setting: [[8]](#ref-8), [[2]](#ref-2). Read at the source: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2), [[9]](#ref-9), [[5]](#ref-5).
- M06, sentence-lipreading-sequence-objective (topic table, appended). Inclusion rule: sentence-level lip reading, VSR and AVSR, dated against 2024-03; each prior whose main text names a neural transducer labelled by joint CTC/transducer training, sequential training, transducer alone or mention. Counts: 7,345 unique studies slot filled; 633 unique studies with keyword matches (pattern match); 287 prior unique studies, 213 with source text, 26 with keyword matches for a neural transducer, read at the matching passage. Seven train one (confirmed): [[11]](#ref-11), [[10]](#ref-10), two Serdyuk et al. systems, two Rose et al. systems and LP Conformer; joint CTC/transducer training 0, CTC pre-training then transducer 1 [[10]](#ref-10); the other 19 mention transducers or cite them in tables.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Target. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best earlier public-data LRS3 audio-visual result; same labelling design for English. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
3. <a id="ref-3"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Concurrent; 0.76% LRS3 audio-visual WER in its November 2024 arXiv revision. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
4. <a id="ref-4"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Later; lowest LRS3 audio-visual WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/doublehelix-structured-cross-modal-fusion-for-audio-visual-speech-recognition-with-llms) [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
5. <a id="ref-5"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Later; clean MuAViC results. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mwhisper-flamingo-for-multilingual-audio-visual-noise-robust-speech-recognition) [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
6. <a id="ref-6"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; MuAViC baseline. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; automatic English labels for cross-language pretraining; ten-run spread. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
8. <a id="ref-8"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is All You Need: Cross-Modal Distillation for Lip Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 2143-2147. doi:[10.1109/ICASSP40776.2020.9054253](https://doi.org/10.1109/ICASSP40776.2020.9054253). arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). Prior; English lip readers trained from ASR outputs on unlabelled video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
9. <a id="ref-9"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Concurrent; same labelling design for visual-only recognition. [concurrent] [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
10. <a id="ref-10"></a>Lin, Z., Zhao, Z., Li, H., Liu, J., Zhang, M., Zeng, X., et al. “SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory.” *Proceedings of the 29th ACM International Conference on Multimedia*, 2021, 1359-1367. doi:[10.1145/3474085.3475220](https://doi.org/10.1145/3474085.3475220). arXiv:[2108.13630](https://arxiv.org/abs/2108.13630). Prior; CTC pre-training followed by transducer training. [wiki: arxiv-2108.13630](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.13630/article.md)
11. <a id="ref-11"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; transducer for audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)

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
- [`components/M02/romanized-and-automatic-label-supervision-multilingual-avsr.csv`](../../components/M02/romanized-and-automatic-label-supervision-multilingual-avsr.csv): M02 topic "romanized-and-automatic-label-supervision-multilingual-avsr", every candidate paper with its decision (31 slot-filled, 95 pattern match, usual design in 23, 2 read in full)
- [`components/M06/sentence-lipreading-sequence-objective.csv`](../../components/M06/sentence-lipreading-sequence-objective.csv): M06 topic "sentence-lipreading-sequence-objective", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).
