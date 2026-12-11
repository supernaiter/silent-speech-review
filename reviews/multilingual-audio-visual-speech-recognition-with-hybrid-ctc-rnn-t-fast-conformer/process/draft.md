# Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer

Maxime Burchi, Krishna C. Puvvada, Jagadeesh Balam, Boris Ginsburg, Radu Timofte. ICASSP 2024. [doi:10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891) [arXiv:2405.12983](https://arxiv.org/abs/2405.12983)

## Verdict

On clean LRS3 the paper's [[1]](#ref-1) 0.8% audio-visual word error rate (WER) was a new best by 0.1 point over the 0.9% of Auto-AVSR [[2]](#ref-2) (Table 2) and is now behind the [later] DoubleHelix at 0.68% [[3]](#ref-3); on clean MuAViC its multilingual audio-visual model cut the average over Spanish, French, Portuguese, Italian and German from 24.4% to 12.5% (Table 4), which the [later] mWhisper-Flamingo matches at 12.5% [[4]](#ref-4) <!--calc-->. The component that carries the multilingual result is the training labels (M02), ahead: with the model fixed, generated transcriptions move the multilingual average from 18.1% to 12.5% and German from 46.8% to 23.6% (Table 4), and none of 16 earlier multilingual lip-reading and audio-visual recognizers trains on automatic transcripts in the target language (Appendix). The hybrid CTC/RNN-T objective (M06) is new to lip reading but gains 0.2 points from one run per setting (Table 5): standard. The strongest overreach is noise robustness: under babble, the training noise, it trails Auto-AVSR at every SNR (6.7% against 5.6% at -7.5 dB, Table 3). On clean MuAViC the Whisper labeller itself scores 11.5%, below every Fast Conformer row (Table 4).

## Against the field, component by component

### M02 Training-only supervision: generated multilingual transcripts

**Usual approach:** Of 16 earlier multilingual lip-reading and audio-visual recognizers, 15 train on human transcripts only, such as the MuAViC AV-HuBERT baselines [[5]](#ref-5); one, Ma et al. [[6]](#ref-6), labels language-identified English AVSpeech with English ASR models and uses it only to pretrain the other languages; none trains on automatic transcripts in the target language (Appendix). For English, Auto-AVSR had already added ASR-transcribed VoxCeleb2 and AVSpeech [[2]](#ref-2). The paper applies it per language with Whisper Large: 3,910 generated hours, 1,229 non-English (Table 1) <!--calc-->.

**State of the art:** The [later] mWhisper-Flamingo (2025) averages 12.5% on the same five languages after fine-tuning on MuAViC alone (its Table I) [[4]](#ref-4) <!--calc-->, against 12.5% multilingual and 12.2% monolingual here (Table 4). At publication the best earlier result was the MuAViC baseline at 24.4% [[5]](#ref-5).

The 11.9-point lead over that baseline, 49% relative <!--calc-->, is not label-matched: the baseline is listed at 2,467 hours and the paper's model at 4,957 (Table 4). The matched comparison is inside the paper: the same multilingual model goes from 18.1% to 12.5%, 31% relative <!--calc-->, and German, with 10 human-labelled hours, from 46.8% to 23.6% (Table 4). That gain is about nine times the ten-run standard deviation Ma et al. report for their best Spanish lip reader, 0.6 points [[6]](#ref-6) <!--calc-->. The [concurrent] Yeo et al. built the same pipeline for lip reading alone [[7]](#ref-7). Ahead by result.

The labels transfer Whisper: it scores 11.5% clean against the student's 12.5%, and 20.4% against 23.6% on German; the student wins only in noise, 35.7% against 63.7% (white, -5 dB; Table 4).

### M06 Processing: hybrid CTC/RNN-T objective

**Usual approach:** Sentence-level lip reading trains one sequence loss or hybrid CTC/attention; none of 26 earlier studies that name a neural transducer trains it jointly with CTC (Appendix). SimulLR pre-trains with CTC, then trains the transducer [[8]](#ref-8); Makino et al. train a transducer alone [[9]](#ref-9).

**State of the art:** The lowest LRS3 audio-visual WER, 0.68% (2026), comes from a language-model decoder, not a transducer [[3]](#ref-3).

With LRS3-only training, the added CTC loss moves the transducer from 1.9% to 1.7% audio-visual, 1.8% to 1.6% audio-only and 47.7% to 45.9% visual-only (Table 5), one run each; the authors call the help slight (Sec. 3.5). All three move the same way, but by 0.2 points where a spread is unknown. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech in TED and YouTube video | Voiced speech | – | standard |
| M02 Training-only supervision | Whisper and Fast Conformer XXL transcripts of 3,910 h video, 6 languages | Human transcripts only; of 16 prior multilingual studies (15) | [[4]](#ref-4) 12.5% on the same five languages; 24.4% before [[5]](#ref-5) | ahead |
| M03 Training and adaptation | English-initialised encoders; 30% modality dropout; EMA | Fine-tuning from pretrained encoders | – | standard |
| M04 Use-time action | Voiced speech; noise added at test | Voiced speech | – | standard |
| M05 Sensors | Grayscale 88x88 lip crops; mel-spectrogram audio | Lip crops plus microphone | – | standard |
| M06 Processing and decoding | Fast Conformer, early fusion, hybrid CTC/RNN-T | No joint CTC/transducer; of 26 prior transducer studies (26) | – | standard |
| M07 Lexicon and LM | No external language model | Neural LM or none | – | standard |
| M08 Output | Text in 6 languages; 256 subwords per language | Subword text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | LRS3 and MuAViC test splits | Public splits | – | standard |
| M12 Evaluation | WER clean, babble and white noise; one run each | Noise at stated SNRs, no spread | [[3]](#ref-3) 0.68% LRS3 AV | standard |
| M13 Device and cost | 119M to 197M parameters; NeMo release announced | Cost often reported | – | standard |

## Where the claims outrun the evidence

- **"New state-of-the-art" on LRS3.** The lead over Auto-AVSR is 0.1 point, from one run per model, with no seeds or spread in any table (Tables 2-6). Audio-only reaches 0.7% (Table 2).
- **Noise robustness.** "Similar audio robustness" (Sec. 3.3) holds for white noise, where the model is better (21.4% against 24.2% at -7.5 dB), not for babble, where it is worse at all five SNRs, 1.2% against 1.0% at 12.5 dB (Table 3).
- **"28%" over Whisper.** The figure is 28 points absolute, 63.7% to 35.7%, 44% relative <!--calc--> (Table 4); on clean audio Whisper is better.
- **"Trained solely on human-labeled transcriptions"** (Sec. 3.4). These 3,735-hour models start from English encoders trained on 2,681 generated hours (Tables 1 and 4).
- **Different scorers.** The authors' Whisper scores French at 9.4% (Table 4), MuAViC's 12.7% [[5]](#ref-5); with no normaliser stated, margins over copied baselines carry scoring differences.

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

- Setting and dates: first public 2024-03 (arXiv v1, 14 Mar 2024); prior before 2023-09, [concurrent] 2023-09 to 2024-09, [later] after 2024-09.
- M02, romanized-and-automatic-label-supervision-multilingual-avsr (topic table, appended). Inclusion rule: multilingual lip-reading, VSR and AVSR decoders with text output that share or transfer a model across languages, merged by real title and re-dated against 2024-03; each prior labelled by the source of its non-English training transcripts. Counts: 31 unique studies slot filled; 95 unique studies with keyword matches (pattern match). Population: prior 16, [concurrent] 10, [later] 7. Prior designs (confirmed): human transcripts only 15; automatic English transcripts for cross-language pretraining 1 [[6]](#ref-6); automatic target-language transcripts 0. [Concurrent] with that design: [[7]](#ref-7) and ViSpeR. English-only prior with the same design, outside the setting: [[2]](#ref-2). Read at the source: [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7), [[4]](#ref-4).
- M06, sentence-lipreading-sequence-objective (topic table, appended). Inclusion rule: sentence-level lip reading, VSR and AVSR, dated against 2024-03; each prior whose main text names a neural transducer labelled by joint CTC/transducer training, sequential training, transducer alone or mention. Counts: 7,345 unique studies slot filled; 633 unique studies with keyword matches (pattern match); 287 prior unique studies, 213 with source text, 26 naming a neural transducer, 10 with CTC in the same sentence, read at the matching passage: joint training 0, CTC pre-training then transducer 1 [[8]](#ref-8), others mentions or finite-state transducers. Transducer prior read: [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [multilingual-audio-visual-speech-recognition-with-hybrid-ctc-rnn-t-fast-conformer.bib](multilingual-audio-visual-speech-recognition-with-hybrid-ctc-rnn-t-fast-conformer.bib).

1. <a id="ref-1"></a>Burchi, M., Puvvada, K. C., Balam, J., Ginsburg, B., Timofte, R. “Multilingual Audio-Visual Speech Recognition with Hybrid CTC/RNN-T Fast Conformer.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10211-10215. doi:[10.1109/ICASSP48485.2024.10445891](https://doi.org/10.1109/ICASSP48485.2024.10445891). arXiv:[2405.12983](https://arxiv.org/abs/2405.12983). Target. [wiki: arxiv-2405.12983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.12983/article.md)
2. <a id="ref-2"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best earlier public-data LRS3 audio-visual result; same labelling design for English. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
3. <a id="ref-3"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Later; lowest LRS3 audio-visual WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/doublehelix-structured-cross-modal-fusion-for-audio-visual-speech-recognition-with-llms) [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607-29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-29112-doublehelix/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
4. <a id="ref-4"></a>Rouditchenko, A., Thomas, S., Kuehne, H., Feris, R., Glass, J. “mWhisper-Flamingo for Multilingual Audio-Visual Noise-Robust Speech Recognition.” *IEEE Signal Processing Letters*, 2025, 32, 2144-2148. doi:[10.1109/LSP.2025.3569210](https://doi.org/10.1109/LSP.2025.3569210). arXiv:[2502.01547](https://arxiv.org/abs/2502.01547). Later; clean MuAViC results. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mwhisper-flamingo-for-multilingual-audio-visual-noise-robust-speech-recognition) [wiki: arxiv-2502.01547](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01547/article.md)
5. <a id="ref-5"></a>Anwar, M., Shi, B., Goswami, V., Hsu, W., Pino, J., Wang, C. “MuAViC: A Multilingual Audio-Visual Corpus for Robust Speech Recognition and Robust Speech-to-Text Translation.” *Interspeech 2023*, 2023, 4064-4068. doi:[10.21437/Interspeech.2023-2279](https://doi.org/10.21437/Interspeech.2023-2279). arXiv:[2303.00628](https://arxiv.org/abs/2303.00628). Prior; MuAViC baseline. [wiki: arxiv-2303.00628](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.00628/article.md) [wiki: isca-anwar23-muavic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23-muavic/article.md) [wiki: isca-anwar23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anwar23_interspeech/article.md)
6. <a id="ref-6"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; automatic English labels for cross-language pretraining; ten-run spread. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Kim, M., Watanabe, S., Ro, Y. M. “Visual Speech Recognition for Languages with Limited Labeled Data Using Automatic Labels from Whisper.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10471-10475. doi:[10.1109/ICASSP48485.2024.10446720](https://doi.org/10.1109/ICASSP48485.2024.10446720). arXiv:[2309.08535](https://arxiv.org/abs/2309.08535). Concurrent; same labelling design for visual-only recognition. [concurrent] [wiki: arxiv-2309.08535](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.08535/article.md)
8. <a id="ref-8"></a>Lin, Z., Zhao, Z., Li, H., Liu, J., Zhang, M., Zeng, X., et al. “SimulLR: Simultaneous Lip Reading Transducer with Attention-Guided Adaptive Memory.” *Proceedings of the 29th ACM International Conference on Multimedia*, 2021, 1359-1367. doi:[10.1145/3474085.3475220](https://doi.org/10.1145/3474085.3475220). arXiv:[2108.13630](https://arxiv.org/abs/2108.13630). Prior; CTC pre-training followed by transducer training. [wiki: arxiv-2108.13630](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.13630/article.md)
9. <a id="ref-9"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; transducer for audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)
